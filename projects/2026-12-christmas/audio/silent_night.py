"""Music box + soft piano "Silent Night" (Gruber, 1818, public domain), synthesised here. Usage: silent_night.py SECONDS OUT.wav"""
import sys, numpy as np, soundfile as sf
D, out = float(sys.argv[1]), sys.argv[2]; sr = 48000; bars = 16; q = D / (bars * 3 + 1.2); y = np.zeros((int((D + 4) * sr), 2)); rng = np.random.default_rng(1)
N = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}; hz = lambda s: 440 * 2 ** ((N[s[0]] + 12 * (int(s[1]) + 1) - 69) / 12)
def note(f, t, amp, pan, dec, part, wob=0):
    n = int(min(dec * 4, 6) * sr); x = np.arange(n) / sr; s = sum(a * np.sin(2 * np.pi * f * r * x + p) * np.exp(-x / (dec / d)) for r, a, d, p in part); s *= np.minimum(1, x / .004) * np.minimum(1, (n / sr - x) / .05)
    i = int(max(0, t + rng.normal() * .008) * sr); s = s[:len(y) - i]; y[i:i + len(s), 0] += s * amp * np.cos(pan); y[i:i + len(s), 1] += s * amp * np.sin(pan)
BOX = [(1, 1, 1, 0), (2, .22, 1.6, .5), (3, .10, 2.2, 1), (5.4, .06, 6, 0)]; PNO = [(1, 1, 1, 0), (2, .42, 1.4, .3), (3, .18, 2, .7), (4, .08, 3, 0)]
M = "G4:1.5 A4:.5 G4:1|E4:3|G4:1.5 A4:.5 G4:1|E4:3|D5:2 D5:1|B4:3|C5:2 C5:1|G4:3|A4:2 A4:1|C5:1.5 B4:.5 A4:1|G4:1.5 A4:.5 G4:1|E4:3|C5:1.5 G4:.5 E4:1|G4:1.5 F4:.5 D4:1|C4:3|C4:3".split("|")
C = "CCCCGGCCFFCCCGCC"; CH = {"C": ("C3", "G3", "E4"), "G": ("G2", "D3", "B3"), "F": ("F2", "C3", "A3")}
for b in range(bars):
    t = b * 3 * q
    if b < 15:
        for tok in M[b].split():
            k, d = tok.split(":"); note(hz(k) * 2, t, .20, .7, 1.3, BOX); t += float(d) * q
    for j, k in enumerate(CH[C[b]]): note(hz(k), (b * 3 + j) * q, [.17, .10, .085][j], .55 + .2 * j, 1.5, PNO)
    if b % 4 == 3 and b < 15: [note(hz(k) * 2, (b * 3 + 1.5 + .25 * j) * q, .05, .95, 1.0, BOX) for j, k in enumerate(("G5", "C6", "E6"))]
note(hz("C4") * 4, 47.2 * q, .07, .8, 1.6, BOX); note(hz("E4") * 4, 47 * q, .06, .9, 1.6, BOX)
ir = rng.normal(size=(int(2.4 * sr), 2)) * np.exp(-np.arange(int(2.4 * sr)) / sr / .55)[:, None]; F = np.fft.rfftfreq(len(ir), 1 / sr); ir = np.fft.irfft(np.fft.rfft(ir, axis=0) * (1 / (1 + (F / 3200) ** 2))[:, None], len(ir), axis=0); ir /= np.sqrt((ir ** 2).sum(0))
L = len(y) + len(ir); wet = np.fft.irfft(np.fft.rfft(y, L, axis=0) * np.fft.rfft(ir, L, axis=0), L, axis=0)[:len(y)]; y = (y + .38 * wet)[:int(D * sr)]
y *= .7 / np.abs(y).max(); sf.write(out, y, sr); print("music", D, "bpm", round(60 / q))
