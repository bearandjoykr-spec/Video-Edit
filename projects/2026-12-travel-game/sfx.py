# 8-bit game SFX for TravelGame1, synthesised here (no sounds copied from games). Frames match remotion/src/TravelGame.tsx (30 fps).
# With the EP1 soundtrack (music/EP1_full_40s.mp3, delayed 0.7 s) the start jingle and clear fanfare come from the music, so they are not cued here.
# Usage (repo root): .venv/bin/python projects/2026-12-travel-game/sfx.py OUT.wav
import sys
import numpy as np
import wave

SR = 48000
FPS = 30
import json
HOLDS = json.load(open('remotion/src/travel_holds.json'))['holds']   # Joy, 22 Dec: holds so the English can be read
REMAP = lambda fr: fr + sum(n for at, n in HOLDS if at < fr)
DUR = (1230 + sum(n for _, n in HOLDS)) / FPS
out = np.zeros(int(SR * DUR) + SR)

def sq(f0, f1, dur, duty=0.5, vol=0.25, decay=6.0):
    t = np.arange(int(SR * dur)) / SR
    f = np.geomspace(max(f0, 1), max(f1, 1), len(t))
    ph = np.cumsum(f) / SR
    w = np.where((ph % 1) < duty, 1.0, -1.0)
    env = np.exp(-decay * t / dur) * np.minimum(1, t / 0.004)
    return w * env * vol

def tri(f0, f1, dur, vol=0.3, decay=4.0):
    t = np.arange(int(SR * dur)) / SR
    f = np.geomspace(max(f0, 1), max(f1, 1), len(t))
    ph = np.cumsum(f) / SR
    w = 2 * np.abs(2 * (ph % 1) - 1) - 1
    return w * np.exp(-decay * t / dur) * np.minimum(1, t / 0.004) * vol

def noise(dur, vol=0.3, decay=8.0, step=8):
    n = int(SR * dur)
    w = np.repeat(np.random.default_rng(3).uniform(-1, 1, n // step + 1), step)[:n]
    t = np.arange(n) / SR
    return w * np.exp(-decay * t / dur) * vol

def seq(notes, dur, **kw):
    return np.concatenate([sq(n, n, dur, **kw) for n in notes])

def N(name):  # note name -> Hz
    names = {'C': -9, 'D': -7, 'E': -5, 'F': -4, 'G': -2, 'A': 0, 'B': 2}
    s = names[name[0]] + (1 if '#' in name else 0)
    o = int(name[-1])
    return 440 * 2 ** ((s + (o - 4) * 12) / 12)

S = {
    'start': seq([N('C5'), N('E5'), N('G5'), N('C6')], 0.07, duty=0.25, decay=1.5),
    'pop': sq(300, 1200, 0.12, duty=0.5, vol=0.22),              # 뿅
    'step': sq(220, 180, 0.04, duty=0.125, vol=0.12, decay=4),    # 삑
    'thud': np.concatenate([noise(0.12, 0.35)]) + np.pad(sq(120, 60, 0.12, vol=0.25), (0, 0)),  # 쿵 / 탁
    'item': seq([N('A5'), N('C#6'), N('E6'), N('A6')], 0.05, duty=0.25, decay=1.2),  # 띠리링
    'whoosh': noise(0.25, 0.18, decay=3, step=3),                # 슈웅
    'cursor': sq(N('E6'), N('E6'), 0.04, duty=0.25, vol=0.15),   # 띡
    'select': seq([N('E6'), N('B6')], 0.06, duty=0.25, decay=1.5),  # 띠링!
    'coin': np.concatenate([sq(N('B5'), N('B5'), 0.06, duty=0.5, vol=0.2, decay=0.5), sq(N('E6'), N('E6'), 0.22, duty=0.5, vol=0.2, decay=4)]),  # 띵
    'up': seq([N('C5'), N('E5'), N('G5'), N('C6'), N('E6')], 0.045, duty=0.5, decay=1.5),  # 또로롱
    'lvup': seq([N('G5'), N('C6'), N('E6'), N('G6'), N('C7')], 0.06, duty=0.25, decay=1.0),
    'loading': np.concatenate([sq(N('A5'), N('A5'), 0.05, duty=0.5, vol=0.1) if i % 2 == 0 else np.zeros(int(SR * 0.09)) for i in range(10)]),  # 삐빅 로딩
    'alarm': np.concatenate([sq(900, 600, 0.18, duty=0.5, vol=0.2, decay=0.5) for _ in range(4)]),  # 삐용삐용
    'down': seq([N('G4'), N('E4'), N('C4'), N('G3')], 0.08, duty=0.5, decay=1.5),  # 뿌우
    'hit': noise(0.18, 0.35, decay=6) + np.pad(tri(150, 50, 0.18, vol=0.4), (0, 0)),
    'stamp': noise(0.2, 0.5, decay=9, step=12) + tri(110, 40, 0.2, vol=0.5),  # 쾅
    'fanfare': np.concatenate([seq([N('C5'), N('C5'), N('C5')], 0.09, duty=0.5, decay=2), sq(N('C5'), N('C5'), 0.2, vol=0.25, decay=2),
                               sq(N('G#4'), N('G#4'), 0.2, vol=0.25, decay=2), sq(N('A#4'), N('A#4'), 0.2, vol=0.25, decay=2),
                               seq([N('C5'), N('A#4')], 0.1, decay=2), sq(N('C5'), N('C5'), 0.6, vol=0.28, decay=2.5)]),
    'type': sq(N('C6'), N('C6'), 0.025, duty=0.25, vol=0.08, decay=3),
    'tap': sq(600, 900, 0.05, duty=0.25, vol=0.18),
}

CUES = [
    (6, 'pop'), (14, 'pop'), (20, 'thud'), (28, 'step'), (36, 'step'), (44, 'step'), (52, 'step'),   # S1 hook (bob steps)
    (79, 'thud'), *[(75 + i, 'step') for i in range(0, 24, 4)], (115, 'thud'), (121, 'pop'),                        # S2 mission, walk in, 탁
    (184, 'pop'), (194, 'whoosh'), (204, 'item'), (224, 'whoosh'), (234, 'item'), (239, 'select'), (269, 'select'),  # S3 items -> slots
    (302, 'pop'), (320, 'cursor'), (330, 'cursor'), (340, 'cursor'), (352, 'select'), (395, 'pop'),                  # S4 stage select
    (375, 'whoosh'), *[(375 + i, 'step') for i in range(0, 30, 4)], (409, 'pop'), (427, 'loading'), (470, 'coin'), (476, 'up'), (487, 'pop'),  # S5 Q1
    (529, 'pop'), (559, 'pop'), (563, 'coin'), (570, 'up'), (577, 'lvup'), (593, 'pop'),                              # S6 Q2
    (649, 'alarm'), (659, 'pop'), *[(661 + i, 'type') for i in range(0, 16, 2)], (663, 'hit'), (679, 'down'),        # S7 boss, fast question, panic
    (715, 'whoosh'), (722, 'item'), (745, 'pop'), (775, 'coin'), (778, 'hit'), (790, 'hit'), (800, 'up'), (805, 'pop'),  # cheat used, answer, boss hp to 0
    (844, 'stamp'), (854, 'pop'), (874, 'lvup'), (892, 'pop'),                                       # S8 clear
    (962, 'pop'), *[(972 + i * 6, 'cursor') for i in range(5)], (1010, 'select'),                                     # S9 result rows
    (1097, 'pop'), (1109, 'pop'), (1117, 'pop'), (1125, 'pop'), (1163, 'tap'), (1165, 'select'),        # S10 end card, follow tap (Kakao button removed, Joy 22 Dec)
]
for fr, name in CUES:
    s = S[name]; i = int(REMAP(fr) / FPS * SR)
    out[i:i + len(s)] += s[:max(0, len(out) - i)]
out = out[:int(SR * DUR)]
out = np.tanh(out * 1.2) * 0.7
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([out, out], 1) * 32767).astype('<i2').tobytes()); w.close()
print('ok', len(CUES), 'cues')
