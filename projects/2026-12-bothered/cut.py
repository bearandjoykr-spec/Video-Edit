"""Cut Mark's take: drop the first 'Sorry, not right now' take, tighten long pauses."""
import json, subprocess
SRC = '../../raw-footage/2026-12-bothered/main.mov'
KEEP = [(0.30, 23.92), (24.40, 26.44), (26.88, 33.50), (37.30, 51.87), (52.14, 65.21), (65.50, 75.10)]
fc, out_t, segmap = [], 0.0, []
for i, (a, b) in enumerate(KEEP):
    d = b - a
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.012:.3f}:d=0.012[a{i}]")
    segmap.append({'src': [a, b], 'out': [round(out_t, 3), round(out_t + d, 3)]})
    out_t += d
n = len(KEEP)
fc.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a]')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
                '-c:v', 'h264_videotoolbox', '-b:v', '20M', '-r', '30', '-c:a', 'aac', '-b:a', '256k',
                '../../remotion/public/bothered/main.mp4'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '../../remotion/public/bothered/main.mp4', '-vn', '-ar', '48000', 'audio_voice.wav'], check=True)
json.dump({'segments': segmap, 'end': round(out_t, 3)}, open('segments.json', 'w'), indent=1)
print(round(out_t, 3), [s['out'][0] for s in segmap])
