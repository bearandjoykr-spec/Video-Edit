#!/bin/bash
# Brand-intro Instagram package: MP4 (libx264, standard range, -14 LUFS), cover (hook frame), Korean srt, caption. Run from the repo root
# after build.py and: (cd remotion && npx remotion render src/brandintro-index.ts BrandIntro out/brandintro-final.mp4 --concurrency=8)
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2026-12-brand-intro; D=exports/instagram/brand-intro; B=BearJoy_BrandIntro; mkdir -p $D
ffmpeg -nostdin -v error -y -i remotion/out/brandintro-final.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=9 -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$D/$B.mp4"
(cd remotion && npx remotion still src/brandintro-index.ts BrandIntro ../$D/cover.png --frame=45 --log=error </dev/null) && ffmpeg -nostdin -v error -y -i $D/cover.png -q:v 2 "$D/${B}_Cover.jpg" && rm $D/cover.png
tools/fx-venv/bin/python -I - "$D/${B}_ko.srt" <<'PY'
import json, re, sys
p = json.load(open("remotion/src/brandintro.json")); ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(round(x%1*1000)):03}"
clean = lambda s: re.sub(r"[\[\]]", "", s)
open(sys.argv[1], "w").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, ts(c["s"]), ts(c["e"]), clean(c["text"])) for i, c in enumerate(p["caps"])))
PY
cp $P/caption.txt "$D/caption.txt"; ls -la $D
