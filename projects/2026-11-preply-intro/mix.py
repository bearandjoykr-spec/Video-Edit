# Audio for Mark's Preply intro: his voice (cut by cut.py) + very soft, premium sound design (airy whooshes as panels
# arrive, a soft bell per checklist tick, a light shimmer on the globe and the CTA) + optional licensed music bed.
# Loudness -14 LUFS, true peak under -1 dBTP (peak limiter from projects/2026-11-hp-british/mix.py).
# usage (repo root): python3 projects/2026-11-preply-intro/mix.py work/mix.wav [music.mp3] [music_db] [offset_s] [--nofx]
import json, os, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.ndimage import minimum_filter1d
from scipy.signal import lfilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../2026-11-paper-explainer/anim/audio'))
from audiolib import SR, tt, lp, hp, bp, noise, whoosh, shimmer, bell, mf

args = [a for a in sys.argv[1:] if not a.startswith('--')]
OUT = os.path.join(HERE, args[0]) if not os.path.isabs(args[0]) else args[0]
MUSIC = args[1] if len(args) > 1 else None
MDB = float(args[2]) if len(args) > 2 else -24
MOFF = float(args[3]) if len(args) > 3 else 0.0
FX = '--nofx' not in sys.argv
plan = json.load(open(os.path.join(HERE, '../../remotion/src/preplyintro.json')))
D = plan['frames'] / plan['fps']; N = int(D * SR)

def load(path):
    tmp = f'{HERE}/work/_a.wav'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', path, '-ac', '2', '-ar', str(SR), tmp], check=True)
    x, _ = sf.read(tmp); return x

# voice: rumble cut, a touch of presence, gentle 2:1 levelling so quiet words carry
v = load(f'{HERE}/work/voice.wav')[:N]
v = np.stack([hp(v[:, c], 75, 2) for c in range(2)], 1)
v = v + 0.18 * np.stack([bp(v[:, c], 2500, 6000) for c in range(2)], 1)
lvl = np.sqrt(lfilter([1 - np.exp(-1 / (0.05 * SR))], [1, -np.exp(-1 / (0.05 * SR))], np.mean(v ** 2, 1))) + 1e-6
db = 20 * np.log10(lvl); thr = -26; gr = np.where(db > thr, (db - thr) * (1 - 1 / 2), 0)
v = v * (10 ** (-gr / 20))[:, None]
voice = np.zeros((N, 2)); voice[:len(v)] = v
fx = np.zeros((N, 2))

def put(at, sig, g=1.0, pan=0.0):
    sig = np.asarray(sig) * g; i = int(at * SR)
    if sig.ndim == 1: sig = np.stack([sig * (1 - max(pan, 0)), sig * (1 + min(pan, 0))], 1)
    n = min(len(sig), N - i)
    if n > 0 and i >= 0: fx[i:i + n] += sig[:n]
def air(g=1.0, d=0.7):  # soft, airy whoosh: band-limited, no low end
    return lp(hp(whoosh(d, True, 1.0), 500), 6000) * g
def soft_bell(note=84, g=1.0):
    a = bell(mf(note), 1.6); b = bell(mf(note + 7), 1.6); n = min(len(a), len(b))
    return lp(a[:n] + 0.4 * b[:n], 5000) * g

if FX:
    for s in plan['scenes']:
        k, a = s['kind'], s['a']
        if k in ('place', 'years', 'creds', 'approach', 'levels', 'method', 'life', 'checklist', 'steps'):
            put(a + 0.05, air(0.30), pan=0.4)
        if k == 'globe': put(a, shimmer(2.4, 0.18)); put(a, air(0.35, 1.0))
        if k == 'country': put(a - 0.05, air(0.32, 0.5), pan=0.3)
        if k == 'creds': put(s['cue'], soft_bell(88, 0.10)); put(s['cue2'], soft_bell(91, 0.10))
        if k == 'checklist':
            for i, c in enumerate(s['cues']): put(c + 0.1, soft_bell([84, 86, 88][i], 0.12))
        if k == 'years': put(s['cue'] + 0.05, soft_bell(93, 0.10))
        if k == 'cta': put(s['cue'] - 0.2, shimmer(1.6, 0.18)); put(s['cue2'], soft_bell(96, 0.12))
        if k == 'outro': put(s['cue'] - 0.4, shimmer(1.8, 0.15))
        if k == 'title': put(0.3, shimmer(1.6, 0.14))

mus = np.zeros((N, 2))
if MUSIC:
    m = load(MUSIC)[int(MOFF * SR):]
    while len(m) < N: m = np.concatenate([m, m])
    m = m[:N] * 10 ** (MDB / 20)
    sp = (np.mean(voice ** 2, 1) > 1e-5).astype(float); k = int(0.3 * SR)
    cs = np.concatenate([[0], np.cumsum(sp)]); ii = np.arange(N)
    env = (cs[np.clip(ii + k // 2, 0, N)] - cs[np.clip(ii - k // 2, 0, N)]) / k
    m *= (10 ** (-(4 * env) / 20))[:, None]
    f0 = int(1.0 * SR); m[:f0] *= np.linspace(0, 1, f0)[:, None]
    f1 = int(2.0 * SR); m[-f1:] *= np.linspace(1, 0, f1)[:, None]
    mus = m

mix = voice + fx + mus

def limit(x, ceil=0.84):
    g = np.minimum(1.0, ceil / (np.max(np.abs(x), 1) + 1e-9))
    need = minimum_filter1d(g, int(0.006 * SR))
    a = np.exp(-1 / (0.06 * SR)); sm = 1 - lfilter([1 - a], [1, -a], 1 - need)
    return x * np.minimum(need, sm)[:, None]
meter = pyln.Meter(SR); L0 = meter.integrated_loudness(mix)
for _ in range(4):
    mix = limit(pyln.normalize.loudness(mix, meter.integrated_loudness(mix), -14.0))
mix = np.clip(mix, -0.88, 0.88)
sf.write(OUT, mix, SR, subtype='PCM_16')
print(f'{OUT}: {D:.2f} s, {L0:.1f} -> {meter.integrated_loudness(mix):.1f} LUFS, peak {20*np.log10(np.max(np.abs(mix))):.1f} dBFS')
