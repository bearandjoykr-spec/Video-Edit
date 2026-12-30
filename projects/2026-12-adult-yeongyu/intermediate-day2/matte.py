"""Every used range as short files; Joy is also cut out here (hyperframes), Mark by cutout.sh. python3 matte.py workdir nproc   (workdir/a.mp4 = Joy, b.mp4 = Mark)"""
import subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
from edl import ranges
W, N = sys.argv[1], int(sys.argv[2]); os.makedirs(f'{W}/rg', exist_ok=True); src = {'M': f'{W}/b.mp4', 'J': f'{W}/a.mp4'}; jobs = []
for w, rs in ranges().items():
    for a, b in rs:
        f0, f1 = round(a * 30), round(b * 30)
        while f0 < f1: jobs.append((w, f0, min(f1, f0 + 450))); f0 += 450
WARP = ',scale=1956:1100:flags=lanczos,pad=2000:1110:0:4,crop=1920:1080:70:0,fillborders=right=38:top=5:mode=smear'   # this take was framed a little further left: line his room up with Beginner Day 1, which the zones in plate.py were measured on
def run(j):
    w, a, b = j; n = f'{W}/rg/{w}_{a}_{b}'
    if os.path.exists(n + ('.mp4' if w == 'M' else '.webm')): return
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{max(0, a / 30 - .012):.4f}', '-i', src[w], '-an', '-vf', f'fps=30,trim=end_frame={b - a}' + (WARP if w == 'M' else ''), '-c:v', 'h264_videotoolbox', '-b:v', '35M', n + '.part.mp4'], check=True); os.rename(n + '.part.mp4', n + '.mp4')
    if w == 'M': print('ok', j, flush=True); return   # Mark is cut out by cutout.sh
    r = subprocess.run(['npx', 'hyperframes', 'remove-background', n + '.mp4', '--device', 'coreml', '-o', n + '.tmp.webm'], cwd='/Users/gimminju/Video-Edit/remotion', capture_output=True, text=True)
    if r.returncode: print('FAIL', j, r.stderr[-300:], flush=True); return
    os.rename(n + '.tmp.webm', n + '.webm'); print('ok', j, flush=True)
jobs.sort(key=lambda j: j[1] - j[2]); print(len(jobs), 'jobs', sum(b - a for _, a, b in jobs), 'frames', flush=True)
with ThreadPoolExecutor(N) as ex: list(ex.map(run, jobs))
print('ALL DONE', flush=True)
