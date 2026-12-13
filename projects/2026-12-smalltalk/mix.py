# Audio for the small-talk reel: Mark's voice placed by the plan (every phrase starts on the music's beat grid), CC0 effects on
# the same beats, the owner's lofi track (kulakovka "lofi upbeat") loud whenever Mark isn't speaking and ducked under him,
# up on the end card; -14 LUFS with a peak limiter.   usage: python3 mix.py out.wav [music_db]
import json, os, subprocess, sys
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.ndimage import minimum_filter1d
from scipy.signal import lfilter

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = f'{HERE}/../../raw-footage/smalltalk'
P = json.load(open(f'{HERE}/work/plan.json')); FPS = P['fps']; EV = P['ev']
OUT = sys.argv[1]; MDB = float(sys.argv[2]) if len(sys.argv) > 2 else -6
D = P['frames'] / FPS; N = int(D * SR) + SR
def load(path, af=None):
    tmp = f'{HERE}/work/_a.wav'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', path] + (['-af', af] if af else []) + ['-ac', '2', '-ar', str(SR), tmp], check=True)
    return sf.read(tmp)[0]
voice, fx = np.zeros((N, 2)), np.zeros((N, 2)); speech = np.zeros(N)
def put(bus, at, sig, g=1.0):
    sig = np.asarray(sig); i = int(at * SR)
    if i < 0: sig = sig[-i:]; i = 0
    n = min(len(sig), N - i)
    if n > 0: bus[i:i + n] += sig[:n] * g

# voice: a light clarity EQ, each chunk with short fades
src = load(f'{RAW}/mark.mov', 'highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2')
for v in P['voice']:
    a = int(v['src'] * SR); n = int(v['dur'] * SR); x = src[a:a + n].copy(); k = int(0.015 * SR)
    x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]
    put(voice, v['at'], x); speech[int(v['at'] * SR):int(v['at'] * SR) + n] = 1

# CC0 effects (sources: fetch_sfx.sh)
_c = {}
def sx(name):
    if name not in _c: _c[name] = load(f'{RAW}/sfx/{name}')
    return _c[name]
def crowd_ooh():   # the CC0 "oooh" voice stacked at five pitches → a small crowd "ooooh"
    v = sx('ooh.ogg'); o = np.zeros((len(v) + int(0.2 * SR), 2))
    for st, dl, g in [(0, 0, 1), (3, .03, .7), (-3, .05, .7), (5, .08, .5), (-5, .11, .5)]:
        idx = np.clip((np.arange(len(v)) * 2 ** (st / 12)).astype(int), 0, len(v) - 1); i = int(dl * SR); o[i:i + len(v)] += v[idx] * g
    return o / 2.4
def beep():   # "빵빵": the car horn's blast, twice
    h = sx('horn.wav'); b = h[int(0.56 * SR):int(0.80 * SR)].copy(); k = int(0.01 * SR); b[:k] *= np.linspace(0, 1, k)[:, None]; b[-k:] *= np.linspace(1, 0, k)[:, None]
    o = np.zeros((int(0.62 * SR), 2)); o[:len(b)] += b; o[int(0.32 * SR):int(0.32 * SR) + len(b)] += b; return o
H = EV['hook']
put(fx, H['s'] - 0.30, sx('swish-9.wav'), 0.9); put(fx, H['s'], sx('pop1.ogg'), 1.0); put(fx, H['s'], sx('bubble.ogg'), 0.9); put(fx, H['s'] + 0.05, crowd_ooh(), 0.8)
put(fx, H['sub'], sx('pop3.ogg'), 0.7); put(fx, H['go'] - 0.12, sx('swish-5.wav'), 0.8); put(fx, H['go'], sx('pop1.ogg'), 0.9)
for s in P['sections']:
    put(fx, s['s'] - 0.14, sx('swish-1.wav'), 0.9); put(fx, s['s'], sx('pop1.ogg'), 1.0); put(fx, s['s'] + 0.2, sx('bubble.ogg'), 0.7)
    put(fx, s['say'], sx('switch7.wav'), 0.6); put(fx, s['sayEnd'] + 0.05, sx('pop4.ogg'), 0.6)
put(fx, EV['clock']['s'], sx('click1.wav'), 0.7)
put(fx, EV['rain']['s'], sx('pop2.ogg'), 0.8); put(fx, EV['rain']['s'] + 0.45, sx('pop4.ogg'), 0.8)
put(fx, EV['swap']['s'], sx('pop3.ogg'), 0.7); put(fx, EV['swap']['strike'], sx('bung.mp3'), 0.6)
put(fx, EV['smile']['s'], sx('pop2.ogg'), 0.8); put(fx, EV['smile']['s'] + 1.2, sx('pop4.ogg'), 0.8)
R = EV['recap']; put(fx, R['s'] - 0.12, sx('swish-3.wav'), 0.8)
for a in R['at']: put(fx, a, sx('pop1.ogg'), 0.8)
ap = sx('applause.wav')[int(3 * SR):int(5 * SR)] * np.linspace(1, 0, int(2 * SR))[:, None]
put(fx, R['done'], sx('switch2.wav'), 0.9); put(fx, R['done'] + 0.05, ap, 0.8); put(fx, R['done'] + 0.05, crowd_ooh(), 0.5)
put(fx, EV['live']['s'], sx('pop3.ogg'), 0.8)
B = EV['bus']; put(fx, B['s'] - 0.1, sx('swish-9.wav'), 0.9); put(fx, B['beep'], beep(), 0.75); put(fx, B['seat'], sx('pop1.ogg'), 0.9); put(fx, B['gone'], sx('bung.mp3'), 0.6)
put(fx, EV['cta']['s'], sx('pop1.ogg'), 1.0); put(fx, EV['cta']['bio'], sx('pop3.ogg'), 0.9)
se = P['speechEnd'] + 0.15
put(fx, se - 0.1, sx('swish-5.wav'), 0.8); put(fx, se + 0.35, sx('pop1.ogg'), 0.8); put(fx, se + 1.9, sx('click1.wav'), 1.0); put(fx, B['leave'], beep()[:int(0.3 * SR)], 0.5)

# music: the owner's track from M0 so its beat grid matches the plan; loud between lines, ducked under the voice
m = load(f'{HERE}/music/lofi-upbeat-611601.mp3')[int(P['m0'] * SR):]
while len(m) < N: m = np.concatenate([m, m])
mus = m[:N] * 10 ** (MDB / 20)
k = int(0.12 * SR); cs = np.concatenate([[0], np.cumsum(speech)]); ii = np.arange(N)
env = (cs[np.clip(ii + k // 2, 0, N)] - cs[np.clip(ii - k // 2, 0, N)]) / k
mus *= (10 ** (-(11 * env) / 20))[:, None]
e0 = int(se * SR); mus[e0:] *= 10 ** (2 / 20)
f = int(0.9 * SR); end = int(D * SR); mus[end - f:end] *= np.linspace(1, 0, f)[:, None]
mix = (voice + fx * 0.55 + mus)[:end]
def limit(x, ceil=0.84):
    g = np.minimum(1.0, ceil / (np.max(np.abs(x), 1) + 1e-9)); need = minimum_filter1d(g, int(0.006 * SR))
    a = np.exp(-1 / (0.06 * SR)); sm = 1 - lfilter([1 - a], [1, -a], 1 - need); return x * np.minimum(need, sm)[:, None]
meter = pyln.Meter(SR); L0 = meter.integrated_loudness(mix)
for _ in range(4): mix = limit(pyln.normalize.loudness(mix, meter.integrated_loudness(mix), -14.0))
sf.write(OUT, np.clip(mix, -0.97, 0.97), SR, subtype='PCM_16')
print(f'{OUT}: {D:.2f} s, {L0:.1f} -> {meter.integrated_loudness(mix):.1f} LUFS, peak {20 * np.log10(np.abs(mix).max()):.1f} dB')
