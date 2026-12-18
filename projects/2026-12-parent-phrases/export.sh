#!/bin/bash
# 부모 영어 Instagram package: MP4 (libx264 9M, bt709 tv range), cover (frame 30 = title), Korean srt (from ParentReel.tsx CAPS), caption.
# Run from the repo root after rendering Bothered to renders/pa_pic.mp4 and mixing to projects/2026-12-parent-phrases/pa_preview.mp4 (mix.py).
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2026-12-parent-phrases; D=exports/instagram/parent-phrases; B=BearJoy_ParentEnglish; mkdir -p $D
ffmpeg -nostdin -v error -y -i $P/pa_preview.mp4 -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$D/$B.mp4"
(cd remotion && npx remotion still src/index.ts ParentReel ../$D/cover.png --frame=30 --log=error </dev/null) && ffmpeg -nostdin -v error -y -i $D/cover.png -q:v 2 "$D/${B}_Cover.jpg" && rm $D/cover.png
python3 - "$D/${B}_ko.srt" <<'PY'
import re, sys
src = open("remotion/src/ParentReel.tsx").read()
ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(round(x%1*1000)):03}"
cl = lambda t: t.replace("\\n", "\n").replace("[", "").replace("]", "").replace("\\'", "'")
items = [(float(s), float(e), cl(k)) for s, e, k in re.findall(r"^\s*\[([\d.]+), ([\d.]+), '((?:[^'\\]|\\.)*)'", src, re.M) if not k.startswith('parent/')]
items = [(s, e, t) for s, e, t in items if t and not t.startswith(('4549', '36046', '5940', '8833'))]
items += [(0, 2.5, "집에서 바로 쓰는\n부모 영어"), (15.6, 17.05, "Teacher, I go bathroom!")]
items.sort()
open(sys.argv[1], "w").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, ts(s), ts(e), x) for i, (s, e, x) in enumerate(items)))
print(len(items), "srt entries")
PY
cp $P/caption.txt "$D/caption.txt"; ls -la $D
