"""부모 버전 표현 reel (Joy, 18 Dec): the 'we made a parents' version' line first as the hook, then her talk with every pause squeezed
(no gap longer than ~0.12 s), '그게 말하기의 시작이에요' dropped, and the old '그래서…만들었어요' line removed from the end (it is the hook now).
Run: tools/fx-venv/bin/python -I projects/2026-12-parent-phrases/cut.py  (from the project folder)"""
import json, subprocess
import librosa, numpy as np
SRC = '../../raw-footage/2026-12-parent-phrases/main.mp4'
BLOCKS = [(55.06, 60.18), (60.57, 62.12),        # hook: 영국인 원어민 선생님과 함께 … 만들었어요 / 한글 발음까지 넣었어요
          (0.38, 29.12), (31.10, 53.99),         # talk (without 그게 말하기의 시작이에요)
          (62.44, 66.95)]                        # 댓글에 이모지 … 안녕
y, sr = librosa.load('voice16.wav', sr=16000)
db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=640, hop_length=160)[0] + 1e-6); th = db.max() - 38
quiet = []; s = None
for i, q in enumerate(db < th):
    if q and s is None: s = i / 100
    if not q and s is not None:
        if i / 100 - s > .2: quiet.append((s, i / 100))
        s = None
keep = []
for a, b in BLOCKS:
    cur = a
    for qa, qb in quiet:
        if qa > a + .05 and qb < b - .05:
            keep.append((cur, qa + .06)); cur = qb - .06
    keep.append((cur, b))
fc, segs, out_t = [], [], 0.0
for i, (a, b) in enumerate(keep):
    d = b - a
    fc.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}]")
    fc.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={d - .01:.3f}:d=0.01[a{i}]")
    segs.append({'src': [round(a, 3), round(b, 3)], 'out': [round(out_t, 3), round(out_t + d, 3)]}); out_t += d
n = len(keep); fc.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a]')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-c:v', 'h264_videotoolbox', '-b:v', '20M',
                '-r', '30', '-c:a', 'aac', '-b:a', '256k', '../../remotion/public/parent/main.mp4'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '../../remotion/public/parent/main.mp4', '-vn', '-ar', '48000', 'audio_voice.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'audio_voice.wav', '-ar', '16000', '-ac', '1', 'cut16.wav'], check=True)
json.dump({'segments': segs, 'end': round(out_t, 3)}, open('segments.json', 'w'), indent=1)
print(n, 'pieces', round(out_t, 2), 's; block starts:', [s['out'][0] for s in segs if any(abs(s['src'][0] - a) < .01 for a, _ in BLOCKS)])
