#!/bin/bash
# 내 하루 영어 Instagram package: MP4 (libx264 9M, bt709 tv range), cover (frame 30 = big title), Korean srt (from MomEnglish.tsx CAPS), caption.
# Run from the repo root after rendering MomEnglish to renders/me_pic.mp4 and mixing to projects/2026-12-mom-english/me_preview.mp4 (mix.py).
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2026-12-mom-english; D=exports/instagram/mom-english; B=BearJoy_MyDayEnglish; mkdir -p $D
ffmpeg -nostdin -v error -y -i $P/me_preview.mp4 -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$D/$B.mp4"
(cd remotion && npx remotion still src/index.ts MomEnglish ../$D/cover.png --frame=30 --log=error </dev/null) && ffmpeg -nostdin -v error -y -i $D/cover.png -q:v 2 "$D/${B}_Cover.jpg" && rm $D/cover.png
python3 - "$D/${B}_ko.srt" <<'PY'
import re, sys
src = open("remotion/src/MomEnglish.tsx").read()
ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(round(x%1*1000)):03}"
items = [(float(s), float(e), t.replace("\\n", "\n").replace("[", "").replace("]", "").replace("\\'", "'"))
         for s, e, t in re.findall(r"^\s*\[([\d.]+), ([\d.]+), '((?:[^'\\]|\\.)*)'", src, re.M)]
items = [(s, e, t) for s, e, t in items if t] + [(0, 2.5, "영어로 말하고 싶은데\n막상 말이 안 나오나요?"),
         (60.2, 61.1, "엄마, 영어 해 보니까 어때?"), (61.12, 62.5, "하니까 정말 늘어 👍"), (62.58, 65.0, "이해가 되니까 재밌어서\n계속 말하게 돼 ㅎㅎ")]
items.sort()
open(sys.argv[1], "w").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, ts(s), ts(e), x) for i, (s, e, x) in enumerate(items)))
PY
cp $P/caption.txt "$D/caption.txt"; ls -la $D
