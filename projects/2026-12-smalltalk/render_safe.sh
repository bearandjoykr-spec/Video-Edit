#!/bin/bash
# Render SmallTalk as a frame sequence with 4 tabs, find frames the parallel capture glitched (tiled screenshots: the frame
# differs hugely from both neighbours while the neighbours match each other), re-render just those with 1 tab, encode.
# usage (repo root): bash projects/2026-12-smalltalk/render_safe.sh
set -e
P=projects/2026-12-smalltalk; F=$P/work/frames; rm -rf "${F:?}"; mkdir -p $F
cd remotion
npx remotion render src/index.ts SmallTalk ../$F --sequence --image-format=jpeg --jpeg-quality=95 --browser-executable=/opt/pw-browsers/chromium --concurrency=4 --log=error
cd ..
python3 - "$F" > $P/work/glitches.txt <<'P'
import sys, glob, numpy as np
from PIL import Image
fs = sorted(glob.glob(sys.argv[1] + '/*.jpeg')); sm = [np.asarray(Image.open(f).convert('L').resize((54, 96)), dtype=float) for f in fs]
d = lambda a, b: np.abs(sm[a] - sm[b]).mean()
bad = [i for i in range(1, len(fs) - 1) if d(i, i - 1) > 18 and d(i, i + 1) > 18 and d(i - 1, i + 1) < 0.5 * min(d(i, i - 1), d(i, i + 1))]
for i in bad: print(i, fs[i])
P
echo "glitched frames: $(wc -l < $P/work/glitches.txt)"
cd remotion
while read n f; do npx remotion still src/index.ts SmallTalk "../$f" --frame=$n --image-format=jpeg --jpeg-quality=95 --browser-executable=/opt/pw-browsers/chromium --log=error; done < ../$P/work/glitches.txt
cd ..
ffmpeg -nostdin -v error -y -framerate 30 -i "$F/element-%04d.jpeg" -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p $P/work/picture.mp4
echo done
