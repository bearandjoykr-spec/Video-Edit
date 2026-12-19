"""Rude English Phrases reel (Mark, 19 Dec): cut + beats.
- drops the repeat "they might come across a bit rude without you realising"
- squeezes pauses in the talk to <= 0.3 s
- before each of the 10 polite lines leaves a 0.6-0.8 s beat (his real pause; where he ran lines together, no freeze: the board reveals the polite line ~0.7 s after the rude one)
  so the board can show the rude phrase first. Writes segments.json with the out-times the Remotion comp uses.
Run from this folder: ../../tools/fx-venv/bin/python -I cut.py"""
import json, subprocess
import librosa, numpy as np
SRC = '../../raw-footage/2026-12-rude-phrases/main.mov'
# polite line starts in the source, and where the previous line ends (start of the gap)
PHR = [(25.61, 26.18), (29.29, 29.89), (32.13, 32.55), (35.13, 36.10), (38.00, 39.21), (41.45, 42.24), (45.46, 45.50), (47.92, 47.95), (50.63, 51.11), (52.61, 52.90)]
y, sr = librosa.load('voice16.wav', sr=16000)
db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=640, hop_length=160)[0] + 1e-6); th = db.max() - 38
quiet = []; s = None
for i, q in enumerate(db < th):
    if q and s is None: s = i / 100
    if not q and s is not None:
        if i / 100 - s > .3: quiet.append((s, i / 100))
        s = None
def talk(a, b):   # play a..b with pauses squeezed to 0.3 s
    out, cur = [], a
    for qa, qb in quiet:
        if qa > a + .05 and qb < b - .05 and not any(abs(qb - p) < .05 for _, p in PHR):
            out.append(('v', cur, qa + .15)); cur = qb - .15
    out.append(('v', cur, b)); return out
parts = talk(0.26, 4.40) + talk(4.40, 15.52) + talk(19.32, 25.61)
marks = {}
for k, (g, p) in enumerate(PHR):
    gap = p - g
    if gap >= .6:
        a = p - min(gap, .8); parts.append(('beat', k, None)); parts.append(('v', a, p))
    else:
        parts.append(('beat', k, None)); parts.append(('v', g, p))   # no frozen frame (Joy: it looked jerky); Rude.tsx delays the reveal
    end = PHR[k + 1][0] if k + 1 < len(PHR) else 54.72
    parts.append(('say', k, None)); parts += talk(p, end)
parts.append(('outro', 0, None)); parts += talk(54.72, 69.45)
fc, vi, t, n = [], 0, 0.0, 0
for kind, a, b in parts:
    if kind in ('beat', 'say', 'outro'):
        marks.setdefault(kind, {})[a] = round(t, 3); continue
    if kind == 'v':
        d = b - a
        fc.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{n}]")
        fc.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={d - .01:.3f}:d=0.01[a{n}]")
    else:   # hold one frame for b seconds, silent
        d = b
        fc.append(f"[0:v]trim={a:.3f}:{a + 1/30:.3f},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={d:.3f},trim=0:{d:.3f}[v{n}]")
        fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{d:.3f}[a{n}]")
    t += d; n += 1
fc.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a]')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-c:v', 'h264_videotoolbox', '-b:v', '20M',
                '-r', '30', '-c:a', 'aac', '-ar', '48000', '-b:a', '256k', '../../remotion/public/rude/main.mp4'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '../../remotion/public/rude/main.mp4', '-vn', '-ar', '48000', 'audio_voice.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'audio_voice.wav', '-ar', '16000', '-ac', '1', 'cut16.wav'], check=True)
json.dump({'end': round(t, 3), **marks}, open('segments.json', 'w'), indent=1)
print(round(t, 2), marks)
