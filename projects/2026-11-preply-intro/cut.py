# Mark's Preply tutor intro (owner, 30 Nov 2026): tighten the single take.
# - drops "Let me share you a bit about myself" (grammar slip; nothing is lost)
# - every pause longer than 0.3 s becomes 0.25 s (silencedetect -35 dB)
# Writes work/segments.json (source in/out times) and work/cut.mp4 + work/voice.wav (cut picture and audio).
# usage (repo root): python3 projects/2026-11-preply-intro/cut.py [matte]
#   "matte" also cuts renders/preply/mark_matte.webm the same way -> remotion/public/preply/matte.webm
import json, subprocess, sys, re, os

P = 'projects/2026-11-preply-intro'
SRC = 'raw-footage/preply/clean.mov'
W = P + '/work'
os.makedirs(W, exist_ok=True)

START, END = 0.85, 119.50          # first word "Hey" / end of "Until then."
DROP = [(5.60, 8.90)]               # "Let me share you a bit about myself."
KEEP_GAP = 0.25

out = subprocess.run(['ffmpeg', '-i', SRC, '-af', 'silencedetect=noise=-35dB:d=0.30', '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
cuts = list(DROP)
for a, b in zip(st, en):
    if b - a > KEEP_GAP + 0.05 and a > START and b < END:
        pad = KEEP_GAP / 2
        cuts.append((a + pad, b - pad))
cuts.sort()
# merge overlapping
merged = []
for a, b in cuts:
    if merged and a <= merged[-1][1]:
        merged[-1] = (merged[-1][0], max(b, merged[-1][1]))
    else:
        merged.append((a, b))
segs, t = [], START
for a, b in merged:
    if a > t:
        segs.append([round(t, 3), round(a, 3)])
    t = max(t, b)
segs.append([round(t, 3), END])
# snap to frames (30 fps) so picture and audio stay locked
segs = [[round(a * 30) / 30, round(b * 30) / 30] for a, b in segs]
total = sum(b - a for a, b in segs)
json.dump({'segments': segs, 'duration': total}, open(W + '/segments.json', 'w'), indent=1)
print(f'{len(segs)} segments, {total:.2f} s (from {END - START:.2f} s)')


def cut(src, dst, video_args, audio=True, in_args=()):
    if not audio:   # one decode pass, keep only the frames inside the segments (42 parallel trims of RGBA ran out of memory)
        expr = '+'.join(f'between(t,{a - 0.001:.4f},{b - 0.017:.4f})' for a, b in segs)
        cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-y', *in_args, '-i', src, '-vf', f"select='{expr}',setpts=N/30/TB", '-an']
        subprocess.run(cmd + video_args + [dst], check=True)
        return
    parts, labels = [], ''
    for i, (a, b) in enumerate(segs):
        parts.append(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]')
        labels += f'[v{i}]'
        if audio:
            parts.append(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b - a - 0.012:.3f}:d=0.012[a{i}]')
            labels += f'[a{i}]'
    n = len(segs)
    parts.append(f'{labels}concat=n={n}:v=1:a={1 if audio else 0}[v]' + ('[a]' if audio else ''))
    cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-y', *in_args, '-i', src, '-filter_complex', ';'.join(parts), '-map', '[v]']
    if audio:
        cmd += ['-map', '[a]', '-c:a', 'pcm_s16le', '-ar', '48000']
    subprocess.run(cmd + video_args + [dst], check=True)


if 'matte-only' not in sys.argv:
    cut(SRC, W + '/cut.mov', ['-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-r', '30'])
    os.makedirs('remotion/public/preply', exist_ok=True)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', W + '/cut.mov', '-c:v', 'copy', '-an', 'remotion/public/preply/cut.mp4'], check=True)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', W + '/cut.mov', '-vn', '-c:a', 'pcm_s16le', W + '/voice.wav'], check=True)
if 'matte' in sys.argv:
    MATTE = next((a for a in sys.argv if a.endswith('.webm')), 'renders/preply/mark_matte.webm')
    cut(MATTE, 'remotion/public/preply/matte.webm',
        ['-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-b:v', '6M', '-r', '30', '-row-mt', '1', '-auto-alt-ref', '0'], audio=False, in_args=('-c:v', 'libvpx-vp9'))
print('done')
