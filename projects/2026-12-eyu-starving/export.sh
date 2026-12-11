#!/bin/bash
# 성인 영유 'I'm starving!' Instagram package: MP4 (libx264 9M, bt709 tv range), cover (frame 0 = thumbnail), Korean srt, caption. Run from the repo root
# after rendering EyuStarve to renders/eyu_pic.mp4 and mixing: .venv/bin/python projects/2026-12-eyu-starving/mix.py renders/eyu_pic.mp4 renders/eyu_mixed.mp4
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2026-12-eyu-starving; D=exports/instagram/eyu-starving; B=BearJoy_EyuStarving; mkdir -p $D
ffmpeg -nostdin -v error -y -i renders/eyu_mixed.mp4 -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$D/$B.mp4"
(cd remotion && npx remotion still src/index.ts EyuStarve ../$D/cover.png --frame=0 --log=error </dev/null) && ffmpeg -nostdin -v error -y -i $D/cover.png -q:v 2 "$D/${B}_Cover.jpg" && rm $D/cover.png
python3 - "$D/${B}_ko.srt" <<'PY'
import sys
AT, D = 49.35, 8.5; sh = lambda x: x + D if x >= AT else x
ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(round(x%1*1000)):03}"
L = [(0, 1.7, "아 배고파~ I'm hungry 말고 영어로는?"), (1.7, 5.4, 'Today\'s sound: "ah". Open wide. Ahh.\n오늘의 소리 "아". 입을 크게 벌려요.'), (6.8, 9.5, "Star, star."),
     (9.9, 11.3, "Starving.\n스타~빙"), (11.6, 15.3, "I'm starving. I'm starving.\n배고파 죽겠어요!"), (16.5, 19.3, "Your turn!\n따라 말해 보세요"),
     (19.5, 23.3, '"배고파"보다 훨씬 배고픈 느낌이에요'), (23.4, 28.7, '"아~"는 입을 크게 벌리고 길게. Starving.'), (29.1, 31.8, "우리 함께 한 번만 더 해 볼까요?"),
     (31.9, 35.0, '"아~"만 조금 더 길게 해 볼까요?'), (35.1, 36.1, "Starving!"), (36.7, 40.6, "너무 쉬웠다면? 좋아요, 도전 문장 갑니다!"),
     (40.8, 45.1, "I'm so hungry, I could eat a horse!\n말 한 마리도 먹을 수 있을 만큼 배고파요!"), (45.8, 49.3, "Your turn!\n따라 말해 보세요")]
EX = ["I'm starving. Can we get something to eat?\n나 너무 배고파. 뭐 좀 먹을 수 있을까?", "I'm starving. Let's have a snack.\n나 너무 배고파. 간식 먹자.",
      "I'm starving. What's for dinner?\n나 너무 배고파. 저녁은 뭐야?", "I'm starving! I could eat a horse!\n나 엄청 배고파! 말 한 마리도 먹을 수 있겠어!"]
items = [(s, e, x) for s, e, x in L] + [(AT + .5 + i * 1.6, AT + .5 + (i + 1) * 1.6 if i < 3 else AT + D, x) for i, x in enumerate(EX)]
items += [(sh(s), sh(e), x) for s, e, x in [(49.5, 51.0, "See you in class!\n수업에서 만나요!"), (51.7, 55.1, "1기 왕초보반, 딱 세 자리 남았어요!"), (55.3, 58.1, "매일 한 문장, 성인 영유에서 만나요"), (58.2, 61.0, "안녕! 👋")]]
open(sys.argv[1], "w").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, ts(s), ts(e), x) for i, (s, e, x) in enumerate(items)))
PY
cp $P/caption.txt "$D/caption.txt"; ls -la $D
