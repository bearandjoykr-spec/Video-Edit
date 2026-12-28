"""Cut out every used range in parallel. python3 matte.py workdir nproc"""
import subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
from edl import ranges, MARK_SHIFT
W, N = sys.argv[1], int(sys.argv[2]); os.makedirs(f'{W}/rg', exist_ok=True); src = {'M': f'{W}/n.mp4', 'J': f'{W}/joy/j.mp4'}
jobs = []
for w, rs in ranges().items():
    for a, b in rs:
        f0, f1 = max(0, round(a * 30)), round(b * 30)
        while f0 < f1: jobs.append((w, f0, min(f1, f0 + 600))); f0 += 600
def run(j):
    w, a, b = j; n = f'{W}/rg/{w}_{a}_{b}'
    if os.path.exists(n + '.webm'): return
    vf = f"{'hflip,' if w == 'M' else ''}fps=30,trim=end_frame={b - a}"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f"{max(0, a / 30 - (MARK_SHIFT if w == 'M' else 0) - .012):.4f}", '-i', src[w], '-an', '-vf', vf, '-c:v', 'h264_videotoolbox', '-b:v', '35M', n + '.mp4'], check=True)
    r = subprocess.run(['npx', 'hyperframes', 'remove-background', n + '.mp4', '--device', 'coreml', '-o', n + '.tmp.webm'], cwd='/Users/gimminju/Video-Edit/remotion', capture_output=True, text=True)
    if r.returncode: print('FAIL', j, r.stderr[-300:], flush=True); return
    os.rename(n + '.tmp.webm', n + '.webm'); print('ok', j, flush=True)
jobs.sort(key=lambda j: j[1] - j[2])
print(len(jobs), 'jobs', sum(b - a for _, a, b in jobs), 'frames', flush=True)
with ThreadPoolExecutor(N) as ex: list(ex.map(run, jobs))
print('ALL DONE', flush=True)
