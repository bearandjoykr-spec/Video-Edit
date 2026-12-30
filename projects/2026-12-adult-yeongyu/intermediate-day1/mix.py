"""Voices only, cut by edl.py: each scene levelled to the same loudness, silence in the pauses. fx-venv python mix.py workdir out.wav"""
import subprocess, sys, re, numpy as np, soundfile as sf
from edl import layout, TAIL
W, out = sys.argv[1:3]; SR = 48000; DELAY = {'M': .05, 'J': .033}   # both recordings have the sound 1-2 frames ahead of the lips (bookworm, bit, marketing)
L, n = layout()
def lufs(x):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
def load(f, filt): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '1', '-ar', str(SR), '-af', filt, '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
src = {'M': load(f'{W}/b.mp4', 'highpass=f=75,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=0.9:g=2.5'), 'J': load(f'{W}/a.mp4', 'highpass=f=90')}
src['V'] = src['M']; src['w'] = load(f'{W}/w.mp4', 'highpass=f=75,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=0.9:g=2.5')
y = np.zeros(int(n / 30 * SR) + SR, np.float32); fade = int(.03 * SR)
for sc in L:
    if not sc['who']: continue
    buf = np.zeros(int(sc['n'] / 30 * SR) + 10, np.float32)
    for q in sc['pieces']:
        if q['k'] not in 'sw': continue
        a = int(q['a'] * SR); m = int((q['n'] / 30 + TAIL.get((sc['id'], q['a']), 0)) * SR); x = src['w' if q['k'] == 'w' else sc['who']][a:a + m].copy(); e = np.ones(m); e[:fade] = np.linspace(0, 1, fade); e[-fade:] = np.linspace(1, 0, fade)
        o = int(q['at'] / 30 * SR); buf[o:o + m] += x * e
    v = lufs(buf); g = 10 ** ((-13.6 - v) / 20); print(sc['id'], round(v, 1), end=' | ')
    o = int((sc['at'] / 30 + DELAY.get(sc['who'], 0)) * SR); y[o:o + len(buf)] += buf * g
t = np.arange(int(.6 * SR)) / SR; f = 210 + 190 * np.exp(-3.2 * t) * np.sin(2 * np.pi * 11 * t) + 120 * t; ph = 2 * np.pi * np.cumsum(f) / SR   # a soft 'boing' as the mug sticker springs up (MUG_IN in IntermediateDay1.tsx)
o = int((next(s['at'] for s in L if s['id'] == 'm5') + 80) / 30 * SR); y[o:o + len(t)] += (.055 * (np.sin(ph) + .4 * np.sin(2 * ph) + .15 * np.sin(3 * ph)) * np.exp(-5 * t) * np.minimum(t / .008, 1)).astype(np.float32)
y = y[:int(n / 30 * SR)]; sf.write(out + '.raw.wav', y, SR, subtype='FLOAT')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.raw.wav', '-af', 'acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=1.6,volume=2.4dB,alimiter=limit=0.8:level=false:attack=3:release=60', '-ar', '48000', '-ac', '2', out], check=True)
z, _ = sf.read(out); print('\nLUFS', lufs(z[:, 0]) + 3, 'peak', 20 * np.log10(abs(z).max()))
