#!/bin/bash
# Rude English Phrases Instagram package: MP4 (libx264 9M, bt709 tv range), cover (frame 15 = title card), Korean srt (from Rude.tsx), caption.
# Run from the repo root after rendering Rude to renders/ru_pic.mp4 and mixing to projects/2026-12-rude-phrases/ru_preview.mp4 (mix.py).
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2026-12-rude-phrases; D=exports/instagram/rude-phrases; B=BearJoy_RudeEnglish; mkdir -p $D
ffmpeg -nostdin -v error -y -i $P/ru_preview.mp4 -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$D/$B.mp4"
(cd remotion && npx remotion still src/index.ts Rude ../$D/cover.png --frame=15 --log=error </dev/null) && ffmpeg -nostdin -v error -y -i $D/cover.png -q:v 2 "$D/${B}_Cover.jpg" && rm $D/cover.png
python3 - "$D/${B}_ko.srt" <<'PY'
import json, re, sys
src = open("remotion/src/Rude.tsx").read(); seg = json.load(open("remotion/src/rude_segments.json"))
ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(round(x%1*1000)):03}"
cl = lambda t: t.replace("\\n", "\n").replace("[", "").replace("]", "").replace("\\'", "'")
q = r"(?:'((?:[^'\\]|\\.)*)'|\"([^\"]*)\")"
ph = [[a or b for a, b in zip(m[0::2], m[1::2])] for m in re.findall(r"^\s*\[" + q + ", " + q + ", " + q + ", " + q + r"\],", src, re.M)]
B, S, OUT = seg["beat"], seg["say"], seg["outro"]["0"]
items = [(0, 3.9, "I want coffee. / What? / Give me that.\n이렇게 말하면 무례하게 들려요?!"),
         (4.03, 10.75, "이렇게 말하면 나도 모르게\n무례하게 들릴 수 있어요"), (10.95, 14.0, "항상 무례한 건 아니지만 상황에 따라"),
         (14.0, 16.35, "퉁명스럽게 들릴 수 있어요"), (16.45, B["0"], "더 공손하게 말하는 법 10가지!")]
for i, (r, rk, p, pk) in enumerate(ph):
    e = B[str(i + 1)] if i < 9 else OUT
    items += [(B[str(i)], max(S[str(i)], B[str(i)] + .7), f"❌ {r} ({cl(rk)})"), (max(S[str(i)], B[str(i)] + .7), e, f"⭕ {cl(p)}\n{cl(pk)}")]
O = OUT - 51.57
items += [(OUT, O + 55.2, "궁금한 영어 표현 있나요?"), (O + 55.2, O + 56.6, "댓글로 남겨 주세요!"),
          (O + 56.7, O + 65.4, "성인 영유, 자리가 빠르게 마감되고 있어요\n댓글 또는 프로필 링크를 확인해 주세요"), (O + 65.4, seg["end"], "Bye-bye!")]
open(sys.argv[1], "w").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, ts(s), ts(e), x) for i, (s, e, x) in enumerate(items)))
print(len(items), "srt entries")
PY
cp $P/caption.txt "$D/caption.txt"; ls -la $D
