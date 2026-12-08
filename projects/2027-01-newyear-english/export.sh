#!/bin/bash
# 2027 새해영어 Instagram package: MP4 (libx264 9M, bt709 tv range), cover (hook frame with the title), Korean srt, caption. Run from the repo root.
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2027-01-newyear-english; D=exports/instagram/newyear-2027; B=BearJoy_NewYear2027; mkdir -p $D
ffmpeg -nostdin -v error -y -i "renders/새해영어2027_mixed.mp4" -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$D/$B.mp4"
(cd remotion && npx remotion still src/index.ts NewYear27 ../$D/cover.png --frame=75 --log=error </dev/null) && ffmpeg -nostdin -v error -y -i $D/cover.png -q:v 2 "$D/${B}_Cover.jpg" && rm $D/cover.png
.venv/bin/python - "$D/${B}_ko.srt" <<'PY'
import json, re, sys
p = json.load(open("remotion/src/newyear27.json")); ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(round(x%1*1000)):03}"
clean = lambda s: re.sub(r"[\[\]{}<>]", "", s)
items = [(c["s"], c["e"], clean(c["text"])) for c in p["caps"]]
for l in p["levels"]:
    ss = l["sents"]
    for i, x in enumerate(ss): items.append((x["s"] if i else l["s"], (ss[i + 1]["s"] if i + 1 < len(ss) else l["e"]) - .02, x["ko"]))
items.sort()
open(sys.argv[1], "w").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, ts(s), ts(e), x) for i, (s, e, x) in enumerate(items)))
PY
cp $P/caption.txt "$D/caption.txt"; ls -la $D
