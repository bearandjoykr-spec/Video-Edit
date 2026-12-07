#!/bin/bash
# 성인 영유 모집 3 Instagram package: MP4 (same settings as the first 성인 영유 reel), cover (hook frame), Korean srt, caption. Run from the repo root.
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2026-12-adult-recruit3; D=exports/instagram/adult-yeongyu-3; B=BearJoy_AdultYeongyu_3; mkdir -p $D
ffmpeg -nostdin -v error -y -i "renders/성인영유3_mixed.mp4" -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$D/$B.mp4"
(cd remotion && npx remotion still src/index.ts AdultRecruit3 ../$D/cover.png --frame=45 --log=error </dev/null) && ffmpeg -nostdin -v error -y -i $D/cover.png -q:v 2 "$D/${B}_Cover.jpg" && rm $D/cover.png
.venv/bin/python - "$D/${B}_ko.srt" <<'PY'
import json, re, sys
p = json.load(open("remotion/src/adult3.json")); ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(round(x%1*1000)):03}"
clean = lambda s: re.sub(r"[\[\]{}<>]", "", s)
open(sys.argv[1], "w").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, ts(c["s"]), ts(c["e"]), clean(c["text"])) for i, c in enumerate(p["caps"])))
PY
cp $P/caption.txt "$D/caption.txt"; ls -la $D
