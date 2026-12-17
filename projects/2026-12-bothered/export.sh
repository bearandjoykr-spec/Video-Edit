#!/bin/bash
# 귀찮아 Instagram package: MP4 (libx264 9M, bt709 tv range), cover (frame 15 = title), Korean srt (from Bothered.tsx CAPS), caption.
# Run from the repo root after rendering Bothered to renders/bo_pic.mp4 and mixing to projects/2026-12-bothered/bo_preview.mp4 (mix.py).
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2026-12-bothered; D=exports/instagram/bothered; B=BearJoy_Gwichana; mkdir -p $D
ffmpeg -nostdin -v error -y -i $P/bo_preview.mp4 -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$D/$B.mp4"
(cd remotion && npx remotion still src/index.ts Bothered ../$D/cover.png --frame=15 --log=error </dev/null) && ffmpeg -nostdin -v error -y -i $D/cover.png -q:v 2 "$D/${B}_Cover.jpg" && rm $D/cover.png
python3 - "$D/${B}_ko.srt" <<'PY'
import re, sys
src = open("remotion/src/Bothered.tsx").read()
ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(round(x%1*1000)):03}"
cl = lambda t: t.replace("\\n", "\n").replace("[", "").replace("]", "").replace("\\'", "'")
items = [(float(s), float(e), cl(k)) for s, e, k in re.findall(r"^\s*\[([\d.]+), ([\d.]+), (?:'(?:[^'\\]|\\.)*'|\"[^\"]*\"), '((?:[^'\\]|\\.)*)'", src, re.M)]
items += [(0, 2.3, "귀찮아 영어로?\nI'm lazy?"), (3.72, 4.66, "귀찮아"), (8.74, 9.85, "I'm lazy."),
          (22.55, 25.75, "LEVEL 1 (친구한테)\nI don't feel like it. 별로 안 내켜"), (25.78, 29.15, "LEVEL 2 (친구한테)\nI can't be bothered. 아~ 귀찮아서 못 하겠어"),
          (31.25, 35.5, "LEVEL 3 (아주 공손하게)\nSorry, not right now, if that's okay.\n죄송한데 지금은 좀… 괜찮을까요?")]
items.sort()
open(sys.argv[1], "w").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, ts(s), ts(e), x) for i, (s, e, x) in enumerate(items)))
print(len(items), "srt entries")
PY
cp $P/caption.txt "$D/caption.txt"; ls -la $D
