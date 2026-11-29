# Audio for the HP British English reel: Mark's voice + trailer audio per segment, synthesised magic SFX,
# optional music bed (owner-supplied Harry Potter music) ducked under speech. Loudness -14 LUFS.
# usage: python3 mix.py out.wav [music.mp3] [music_db] [offset_s]
# HP reel: python3 mix.py work/mix.wav music/hp-music.mp3 -8 12.8  (the track's crescendo peak, 62.0 s, lands on the FOLLOW NOW card)
import json, os, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../2026-11-paper-explainer/anim/audio'))
from audiolib import SR, tt, lp, hp, bp, noise, whoosh, shimmer, pop, click, bell, mf, thud, rumble, sweep_noise

HERE = os.path.dirname(os.path.abspath(__file__)); RAW = f'{HERE}/../../raw-footage/hp'
P = json.load(open(f'{HERE}/work/segments.json')); FPS = P['fps']
OUT = sys.argv[1]; MUSIC = sys.argv[2] if len(sys.argv) > 2 else None; MDB = float(sys.argv[3]) if len(sys.argv) > 3 else -17
MOFF = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0   # seconds into the track at reel 0
D = P['frames'] / FPS; N = int(D * SR) + SR

def load(path):
    tmp = f'{HERE}/work/_a.wav'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', path, '-ac', '2', '-ar', str(SR), tmp], check=True)
    x, _ = sf.read(tmp); return x
SRC = {'mark': load(f'{RAW}/mark.mov'), 't1': load(f'{RAW}/t1.mp4'), 't3': load(f'{RAW}/t3.mp4')}
voice = np.zeros((N, 2)); film = np.zeros((N, 2)); fx = np.zeros((N, 2)); speech = np.zeros(N)

def put(bus, at, sig, g=1.0, pan=0.0):
    sig = np.asarray(sig); i = int(at * SR)
    if sig.ndim == 1: sig = np.stack([sig * (1 - max(pan, 0)), sig * (1 + min(pan, 0))], 1)
    n = min(len(sig), N - i)
    if n > 0 and i >= 0: bus[i:i + n] += sig[:n] * g
def clip(src, a, b, fade=0.012):
    x = SRC[src][int(a * SR):int(b * SR)].copy(); k = int(fade * SR)
    x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]; return x

# ── magic sound design ──
def crackle(d, g=1.0, dens=60):   # electric crackle: random gated bursts of bright noise
    s = np.zeros(int(SR * d)); r = np.random.default_rng(3)
    for _ in range(int(dens * d)):
        i = r.integers(0, len(s) - 800); L = r.integers(80, 700)
        b = bp(r.standard_normal(L), 1500, 9000); s[i:i + L] += b * np.exp(-np.linspace(0, 6, L)) * r.uniform(0.3, 1)
    return s * g
def zap(g=1.0):                    # the spell fires: sharp crack + falling whistle + thunder tail
    crack = hp(noise(0.12), 1200) * np.exp(-tt(0.12) * 30) * 1.2
    f = np.linspace(2600, 300, int(SR * 0.6)); whistle = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt(0.6) * 5) * 0.35
    tail = lp(noise(1.6), 300) * np.exp(-tt(1.6) * 2.5) * 1.4
    out = np.zeros(int(SR * 1.6)); out[:len(crack)] += crack; out[:len(whistle)] += whistle; out += tail
    return out * g
def tick(g=1.0): return (np.sin(2 * np.pi * 1800 * tt(0.05)) * np.exp(-tt(0.05) * 90) + bp(noise(0.05), 3000, 8000) * np.exp(-tt(0.05) * 120) * 0.5) * g
def ding(g=1.0):
    a, b = bell(mf(88), 1.4), bell(mf(95), 1.4); n = min(len(a), len(b)); return (a[:n] + 0.6 * b[:n]) * g

segs = P['segs']
for s in segs:
    t0 = s['start'] / FPS; d = s['frames'] / FPS
    if s['kind'] == 'mark':
        x = clip('mark', s['a'], s['a'] + d); put(voice, t0, x); speech[int(t0 * SR):int((t0 + d) * SR)] = 1
        if s.get('live'):   # the Great Hall chant quietly behind the intro
            lv = s['live']; put(film, t0, clip(lv[0], lv[1], lv[1] + d), 0.22)
    elif s['kind'] == 'film':
        x = clip('t1' if s['src'] == 't1' else 't3', s['a'], s['b']); put(film, t0, x, 1.0)
        speech[int(t0 * SR):int((t0 + d) * SR)] = 1.4   # trailers carry their own score: dip ours further
    elif s['kind'] == 'quiz':
        put(fx, t0, sweep_noise(0.35, 3000, 600, 0.5), 1.0)
        for k in range(3): put(fx, t0 + k * d / 3, tick(0.55))
    elif s['kind'] == 'end':
        lo = s['laugh']; x = clip('mark', lo[0], min(lo[1], lo[0] + d)); put(voice, t0 + 0.6, x[: int((d - 0.6) * SR)], 0.9)
        put(fx, t0, shimmer(2.2, 0.7), 1.0)
        put(fx, t0 + 48 / FPS, pop(0.9)); put(fx, t0 + 48 / FPS + 0.05, ding(0.35))
    if s is not segs[0] and s['kind'] in ('film', 'mark'): put(fx, t0 - 0.12, whoosh(0.35, True, 0.35))
    if s.get('card'): put(fx, t0 + 0.1, shimmer(1.0, 0.45)); put(fx, t0 + 0.1, pop(0.6))
    if s.get('score'): put(fx, t0 + 0.13, ding(0.3))
    if s.get('stamp'): put(fx, t0 + 0.6, thud(0.9, 70, 0.5)); put(fx, t0 + 0.6, shimmer(1.2, 0.5))
    if s.get('cold'): put(fx, t0, crackle(0.5, 0.5)); put(fx, t0, thud(0.8, 60, 0.6))
    if s.get('hook'): put(fx, t0, shimmer(1.6, 0.5))
    if s.get('zap'):   # charge (82.35 → 83.1 in source), fire 83.1, impact at the end of the segment
        st = lambda src_t: t0 + (src_t - s['a'])
        ch = crackle(0.8, 0.7, 90) * np.linspace(0.2, 1, int(SR * 0.8)); put(fx, st(82.35), ch)
        put(fx, st(82.35), sweep_noise(0.75, 400, 4000, 0.5))
        put(fx, st(83.1), zap(1.0)); put(fx, st(83.1), crackle(0.5, 1.0, 140))
        put(fx, t0 + d - 0.05, rumble(1.2, 0.9))

# music: owner's track under everything, ducked under speech, up on the end card
mus = np.zeros((N, 2))
if MUSIC:
    m = load(MUSIC)[int(MOFF * SR):]
    while len(m) < N: m = np.concatenate([m, m])
    m = m[:N]
    # auto-level: the track starts very quietly, so even it out (1.5 s windows, up to +20 dB) before ducking
    w = int(1.5 * SR); c = np.concatenate([[0], np.cumsum(np.mean(m ** 2, 1))]); idx = np.arange(len(m)); lo = np.clip(idx - w // 2, 0, len(m)); hi = np.clip(idx + w // 2, 0, len(m))
    e = np.sqrt((c[hi] - c[lo]) / np.maximum(hi - lo, 1)) + 1e-6
    g = np.clip(10 ** (-20 / 20) / e, 0.3, 10.0); m = m * g[:, None]
    mus = m * 10 ** (MDB / 20)
    k = int(0.25 * SR); cs = np.concatenate([[0], np.cumsum(speech)]); ii = np.arange(N); env = (cs[np.clip(ii + k // 2, 0, N)] - cs[np.clip(ii - k // 2, 0, N)]) / k
    duck = 10 ** (-(6 * env) / 20); mus *= duck[:, None]
    e0 = int(segs[-1]['start'] / FPS * SR); mus[e0:] *= 10 ** (5 / 20)
    k = int(1.2 * SR); mus[-k:] *= np.linspace(1, 0, k)[:, None]

mix = voice * 1.0 + film * 0.85 + fx * 0.6 + mus
mix = mix[:int(D * SR)]
# loudness to -14 LUFS with a peak limiter (a plain peak scale let one zap transient pull the whole mix to -23 LUFS)
from scipy.ndimage import minimum_filter1d
from scipy.signal import lfilter
def limit(x, ceil=0.84):
    g = np.minimum(1.0, ceil / (np.max(np.abs(x), 1) + 1e-9))
    need = minimum_filter1d(g, int(0.006 * SR))                    # look-ahead/hold so the gain is down before the peak
    a = np.exp(-1 / (0.06 * SR)); sm = 1 - lfilter([1 - a], [1, -a], 1 - need)   # smooth release
    g = np.minimum(need, sm)                                       # never less reduction than a peak needs
    return x * g[:, None]
meter = pyln.Meter(SR); L = meter.integrated_loudness(mix)
for _ in range(4):
    mix = limit(pyln.normalize.loudness(mix, meter.integrated_loudness(mix), -14.0))
mix = np.clip(mix, -0.97, 0.97)
sf.write(OUT, mix, SR, subtype='PCM_16'); print(f'{OUT}: {D:.2f} s, was {L:.1f} LUFS -> -14, peak {20*np.log10(np.max(np.abs(mix))):.1f} dB')
