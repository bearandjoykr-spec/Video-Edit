"""Rude English — 따라 말하기 Part 1 (phrases 1-5), Joy 19 Dec: let viewers repeat after Mark.
Per phrase: rude line on the board (1.0 s) -> Mark says the polite line -> "한 번 더" replay with Korean pronunciation -> next
(Joy: no 'listening' pause; viewers say it along with the two plays).
Opens with Mark's real hook ("I want coffee." "What?" "Give me that."), ends with his real "Comment below" outro.
Clip times are on the cut (remotion/public/rude/main.mp4). Writes remotion/src/rude_rep.json (used by RudeRepeat.tsx and mix_rep.py).
Run from this folder: python3 build_rep.py
Idle "listening" clip (Mark, mouth closed): raw 38.15-38.92 ping-ponged -> remotion/public/rude/idle.mp4 (49 frames)."""
import json
seg = json.load(open('segments.json')); OUT = seg['outro']['0']
CLIP = [(21.62, 24.86), (25.33, 27.70), (28.45, 30.66), (31.32, 33.38), (34.02, 36.42)]   # polite lines (whisper + RMS checked)
T = []; t = 0.0
def add(kind, dur, **kw):
    global t; T.append(dict(kind=kind, start=round(t, 3), dur=round(dur, 3), **kw)); t += dur
add('hook', 3.85, clip=[0.0, 3.85])
add('title', 1.7)
for k, (a, b) in enumerate(CLIP):
    add('rude', 1.0, k=k)
    add('say', b - a, k=k, clip=[a, b])
    add('again', b - a, k=k, clip=[a, b])
add('outro', OUT + 5.03 - OUT, clip=[OUT, OUT + 5.03])   # "Is there an English expression…? Comment below."
add('end', 1.4)
json.dump({'end': round(t, 3), 'items': T}, open('../../remotion/src/rude_rep.json', 'w'), indent=1)
print(round(t, 2), 'seconds')
