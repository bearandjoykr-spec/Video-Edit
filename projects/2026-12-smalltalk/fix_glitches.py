# Find frames the parallel capture glitched (a tiled screenshot differs hugely from every nearby frame, alone or in pairs) and
# re-render those stretches with one tab, repeating until a scan finds none.   usage (repo root): python3 projects/2026-12-smalltalk/fix_glitches.py
import glob, os, shutil, subprocess, sys
import numpy as np
from PIL import Image
F = 'projects/2026-12-smalltalk/work/frames'
def scan():
    fs = sorted(glob.glob(F + '/element-[0-9][0-9][0-9][0-9].jpeg')); sm = [np.asarray(Image.open(f).convert('L').resize((54, 96)), dtype=float) for f in fs]
    d = lambda a, b: np.abs(sm[a] - sm[b]).mean()
    bad = []
    for i in range(len(fs)):
        nb = [j for j in (i - 3, i - 2, i - 1, i + 1, i + 2, i + 3) if 0 <= j < len(fs)]
        near = sorted(d(i, j) for j in nb)
        if near[1] > 45: bad.append(i)       # unlike all but at most one neighbour (a glitch pair partner) → glitched
    return bad
for rnd in range(4):
    bad = scan(); print(f'round {rnd}: {len(bad)} glitched frames', bad[:40], flush=True)
    if not bad: break
    ranges = []
    for i in bad:
        if ranges and i - ranges[-1][1] <= 3: ranges[-1][1] = i
        else: ranges.append([i, i])
    for a, b in ranges:
        tmp = f'projects/2026-12-smalltalk/work/fix_{a}'; shutil.rmtree(tmp, ignore_errors=True)
        subprocess.run(['npx', 'remotion', 'render', 'src/index.ts', 'SmallTalk', f'../{tmp}', '--sequence', f'--frames={a}-{b}', '--image-format=jpeg', '--jpeg-quality=95',
                        '--browser-executable=/opt/pw-browsers/chromium', '--concurrency=1', '--log=error'], cwd='remotion', check=True)
        for f in glob.glob(tmp + '/*.jpeg'):   # a partial sequence is numbered without zero padding
            n = int(os.path.basename(f).split('-')[1].split('.')[0]); shutil.copy(f, f'{F}/element-{n:04d}.jpeg')
        shutil.rmtree(tmp)
print('clean' if not scan() else 'still glitched')
