# Audio for the 100일 영어 Day 3 reel (adapted from the V vs B reel): Mark's voice on the plan's cuts (2-frame fades on every cut), light pops/ticks (owner: no bell or tinkle sounds),
# the owner-approved lofi track ducked under speech and up on the end card; -14 LUFS with a peak limiter.
# usage: python3 mix.py out.wav [music.mp3] [music_db] [offset_s]
import json, os, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.ndimage import minimum_filter1d
from scipy.signal import lfilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../2026-11-paper-explainer/anim/audio'))
from audiolib import SR, tt, bp, hp, noise, whoosh, shimmer, pop, click, bell, mf

HERE = os.path.dirname(os.path.abspath(__file__)); RAW = f'{HERE}/../../raw-footage/100days'
P = json.load(open(f'{HERE}/work/plan.json')); FPS = P['fps']
OUT = sys.argv[1]; MUSIC = sys.argv[2] if len(sys.argv) > 2 else None
MDB = float(sys.argv[3]) if len(sys.argv) > 3 else -7
MOFF = float(sys.argv[4]) if len(sys.argv) > 4 else 109.10 - next(e['s'] for e in P['events'] if e['kind'] == 'book') - 0.7   # the track's drop on the book reveal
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
# CC0 sound effects (owner, 1 Dec 2026: no synth bells/tinkles; free public-domain SFX). Sources: sfx/SOURCE.md
SFXD = f'{RAW}/sfx'; _c = {}
def sx(name):
    if name not in _c: _c[name] = load(f'{SFXD}/{name}')
    return _c[name]
SW = ['swish-1.wav', 'swish-3.wav', 'swish-5.wav', 'swish-9.wav']
E = {e['kind']: e for e in P['events']}
def wow():   # crowd "ooooh": the CC0 voice stacked at 5 pitches / small delays
    v = sx('oooooooooo.ogg'); out = np.zeros((len(v) + int(0.2 * SR), 2))
    for k, (st, dl, g) in enumerate([(0, 0, 1), (3, 0.03, .7), (-3, 0.05, .7), (5, 0.08, .5), (-5, 0.11, .5)]):
        idx = np.clip((np.arange(len(v)) * 2 ** (st / 12)).astype(int), 0, len(v) - 1); y = v[idx]; i = int(dl * SR); out[i:i + len(y)] += y * g
    return out / 2.2
C = E['clock']
put(fx, C['s'] - 0.25, sx('swish-9.wav'), 0.9); put(fx, C['s'], wow(), 1.0); put(fx, C['s'], sx('pop1.ogg'), 1.0)
put(fx, C['dock'], sx('swish-3.wav'), 0.8)
for k in range(30): put(fx, C['start'] + k, sx('click3.wav'), 0.22 if k < 25 else 0.45)          # the clock ticking, louder at the end
put(fx, C['start'] + 30, sx('switch2.wav'), 1.0)
for i, k in enumerate(('mistake', 'line', 'ladder', 'challenge', 'book', 'cta')):
    put(fx, E[k]['s'] - 0.05, sx(SW[i % 4]), 0.8); put(fx, E[k]['s'] + 0.1, sx('bubble.ogg'), 0.6)
put(fx, E['mistake']['stamp'], sx('bung.mp3'), 0.7); put(fx, E['mistake']['seat'], sx('pop3.ogg'), 0.8)
put(fx, E['line']['hl'], sx('swish-5.wav'), 0.5); put(fx, E['line']['free'], sx('pop1.ogg'), 0.8)
put(fx, E['ladder']['polite'], sx('switch7.wav'), 0.8); put(fx, E['ladder']['order'], sx('bung.mp3'), 0.6)
for i in range(5): put(fx, E['challenge']['say'] + i * 0.3, sx('pop2.ogg'), 0.6)
put(fx, E['challenge']['great'], sx('applause-clapping-church-crowd-immersive.wav')[int(3 * SR):int(5.2 * SR)] * np.linspace(1, 0, int(2.2 * SR))[:, None], 0.9)
for i in range(3): put(fx, E['book']['chips'] + i * 0.5, sx('pop4.ogg'), 0.8)
put(fx, E['book']['out'], sx('pop1.ogg'), 0.9)
put(fx, E['cta']['bio'], sx('pop3.ogg'), 0.8); put(fx, E['cta']['follow'], sx('pop1.ogg'), 0.8); put(fx, E['cta']['save'], sx('pop3.ogg'), 0.8)
se = P['speechEnd']; put(fx, se - 0.05, sx('swish-9.wav'), 0.8); put(fx, se + 0.3, wow(), 0.6); put(fx, se + 2.4, sx('click1.wav'), 1.0); put(fx, se + 3.1, sx('click1.wav'), 1.0)
mus = np.zeros((N, 2))
if MUSIC:
    m = load(MUSIC, 'bass=g=5:f=90,treble=g=3:f=6000,acompressor=threshold=-18dB:ratio=3:attack=10:release=120:makeup=3')[int(MOFF * SR):]   # owner: louder, more pop
    while len(m) < N: m = np.concatenate([m, m])
    mus = m[:N] * 10 ** (MDB / 20)
    k = int(0.15 * SR); cs = np.concatenate([[0], np.cumsum(speech)]); ii = np.arange(N)
    env = (cs[np.clip(ii + k // 2, 0, N)] - cs[np.clip(ii - k // 2, 0, N)]) / k
    mus *= (10 ** (-(10 * env) / 20))[:, None]; e0 = int(se * SR); mus[e0:] *= 10 ** (3 / 20)   # owner: music up whenever Mark isn't speaking
    f = int(1.0 * SR); mus[int(D * SR) - f:int(D * SR)] *= np.linspace(1, 0, f)[:, None]
mix = (voice + fx * 0.6 + mus)[:int(D * SR)]
def limit(x, ceil=0.84):
    g = np.minimum(1.0, ceil / (np.max(np.abs(x), 1) + 1e-9)); need = minimum_filter1d(g, int(0.006 * SR))
    a = np.exp(-1 / (0.06 * SR)); sm = 1 - lfilter([1 - a], [1, -a], 1 - need); return x * np.minimum(need, sm)[:, None]
meter = pyln.Meter(SR); L0 = meter.integrated_loudness(mix)
for _ in range(4): mix = limit(pyln.normalize.loudness(mix, meter.integrated_loudness(mix), -14.0))
sf.write(OUT, np.clip(mix, -0.97, 0.97), SR, subtype='PCM_16')
print(f'{OUT}: {D:.2f} s, {L0:.1f} -> {meter.integrated_loudness(mix):.1f} LUFS, peak {20 * np.log10(np.abs(mix).max()):.1f} dB')
