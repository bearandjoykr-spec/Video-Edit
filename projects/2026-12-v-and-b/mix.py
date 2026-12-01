# Audio for the V vs B reel: Mark's voice on the plan's cuts (2-frame fades on every cut), light pops/ticks (owner: no bell or tinkle sounds),
# the owner-approved lofi track ducked under speech and up on the end card; -14 LUFS with a peak limiter.
# usage: python3 mix.py out.wav [music.mp3] [music_db] [offset_s]
import json, os, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.ndimage import minimum_filter1d
from scipy.signal import lfilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../2026-11-paper-explainer/anim/audio'))
from audiolib import SR, tt, bp, hp, noise, whoosh, shimmer, pop, click, bell, mf

HERE = os.path.dirname(os.path.abspath(__file__)); RAW = f'{HERE}/../../raw-footage/vb'
P = json.load(open(f'{HERE}/work/plan.json')); FPS = P['fps']
OUT = sys.argv[1]; MUSIC = sys.argv[2] if len(sys.argv) > 2 else None
MDB = float(sys.argv[3]) if len(sys.argv) > 3 else -12; MOFF = float(sys.argv[4]) if len(sys.argv) > 4 else 0
D = P['frames'] / FPS; N = int(D * SR) + SR
def load(path, af=None):
    tmp = f'{HERE}/work/_a.wav'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', path] + (['-af', af] if af else []) + ['-ac', '2', '-ar', str(SR), tmp], check=True)
    return sf.read(tmp)[0]
src = load(f'{RAW}/mark.mov')
voice, fx = np.zeros((N, 2)), np.zeros((N, 2)); speech = np.zeros(N)
def put(bus, at, sig, g=1.0):
    sig = np.asarray(sig); sig = np.stack([sig, sig], 1) if sig.ndim == 1 else sig; i = int(at * SR); n = min(len(sig), N - i)
    if n > 0: bus[i:i + n] += sig[:n] * g
for c in P['cuts']:
    a = int(c['src'] * SR); n = int(c['frames'] / FPS * SR); x = src[a:a + n].copy(); k = int(0.012 * SR)
    x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]
    put(voice, c['start'] / FPS, x); speech[int(c['start'] / FPS * SR):int(c['start'] / FPS * SR) + n] = 1
def ding(g):
    a, b = bell(mf(88), 1.2), bell(mf(95), 1.2); n = min(len(a), len(b)); return (a[:n] + 0.6 * b[:n]) * g
def tick(g): return (np.sin(2 * np.pi * 1600 * tt(0.06)) * np.exp(-tt(0.06) * 70)) * g
E = {e['kind']: e for e in P['events']}
put(fx, E['hook']['s'] + 0.02, pop(0.7)); put(fx, E['hook']['s'] + 0.37, pop(0.7)); put(fx, E['hook']['s'] + 1.4, click(0.6))
for k in ('nov', 'mouthB', 'mouthV', 'pairs', 'challenge', 'close'): put(fx, E[k]['s'], whoosh(0.35, True, 0.35)); put(fx, E[k]['s'] + 0.08, pop(0.5))
put(fx, E['nov']['s'] + 1.4, hp(noise(0.12), 900) * np.exp(-tt(0.12) * 30) * 0.5)          # the ✕
put(fx, E['mouthB']['pop'], pop(0.9))
put(fx, E['mouthV']['check'], pop(0.6))
for at, w, k in E['pairs']['items']: put(fx, at, pop(0.45 if k == 'b' else 0.35))
for i in range(3): put(fx, E['challenge']['three'][0] + i * 0.75, tick(0.5))
put(fx, E['close']['follow'], pop(0.7)); put(fx, E['close']['save'], pop(0.7))
se = P['speechEnd']; put(fx, se, whoosh(0.4, True, 0.4)); put(fx, se + 1.2, click(0.8)); put(fx, se + 1.9, click(0.8)); put(fx, se + 2.6, pop(0.7))
mus = np.zeros((N, 2))
if MUSIC:
    m = load(MUSIC, 'bass=g=5:f=90,treble=g=3:f=6000,acompressor=threshold=-18dB:ratio=3:attack=10:release=120:makeup=3')[int(MOFF * SR):]   # owner: louder, more pop
    while len(m) < N: m = np.concatenate([m, m])
    mus = m[:N] * 10 ** (MDB / 20)
    k = int(0.25 * SR); cs = np.concatenate([[0], np.cumsum(speech)]); ii = np.arange(N)
    env = (cs[np.clip(ii + k // 2, 0, N)] - cs[np.clip(ii - k // 2, 0, N)]) / k
    mus *= (10 ** (-(4 * env) / 20))[:, None]; e0 = int(se * SR); mus[e0:] *= 10 ** (5 / 20)
    f = int(1.0 * SR); mus[int(D * SR) - f:int(D * SR)] *= np.linspace(1, 0, f)[:, None]
mix = (voice + fx * 0.55 + mus)[:int(D * SR)]
def limit(x, ceil=0.84):
    g = np.minimum(1.0, ceil / (np.max(np.abs(x), 1) + 1e-9)); need = minimum_filter1d(g, int(0.006 * SR))
    a = np.exp(-1 / (0.06 * SR)); sm = 1 - lfilter([1 - a], [1, -a], 1 - need); return x * np.minimum(need, sm)[:, None]
meter = pyln.Meter(SR); L0 = meter.integrated_loudness(mix)
for _ in range(4): mix = limit(pyln.normalize.loudness(mix, meter.integrated_loudness(mix), -14.0))
sf.write(OUT, np.clip(mix, -0.97, 0.97), SR, subtype='PCM_16')
print(f'{OUT}: {D:.2f} s, {L0:.1f} -> {meter.integrated_loudness(mix):.1f} LUFS, peak {20 * np.log10(np.abs(mix).max()):.1f} dB')
