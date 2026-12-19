#!/bin/bash
# 따라 말하기 Part 1 Instagram package: MP4 (libx264 9M, bt709 tv range), cover (frame 15), Korean srt (from rude_rep.json), caption.
# Run from the repo root after rendering RudeRepeat to renders/rr_pic.mp4 and mixing to projects/2026-12-rude-phrases/rr_preview.mp4 (mix_rep.py).
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2026-12-rude-phrases; D=exports/instagram/rude-phrases-repeat; B=BearJoy_RudeEnglish_Repeat_Part1; mkdir -p $D
ffmpeg -nostdin -v error -y -i $P/rr_preview.mp4 -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$D/$B.mp4"
(cd remotion && npx remotion still src/index.ts RudeRepeat ../$D/cover.png --frame=15 --log=error </dev/null) && ffmpeg -nostdin -v error -y -i $D/cover.png -q:v 2 "$D/${B}_Cover.jpg" && rm $D/cover.png
python3 - "$D/${B}_ko.srt" <<'PY'
import json, sys
rep = json.load(open("remotion/src/rude_rep.json"))
PH = [("I want coffee.", "Could I have a coffee, please?", "커피 한 잔 주시겠어요?", "쿠다이 해버 커피, 플리즈?"),
      ("What?", "Could you say that again, please?", "다시 한번 말씀해 주시겠어요?", "쿠쥬 세이 댓 어겐, 플리즈?"),
      ("Move.", "Excuse me, could I get past?", "실례합니다, 좀 지나가도 될까요?", "익스큐즈 미, 쿠다이 겟 파-스트?"),
      ("Give me that.", "Could you pass that to me, please?", "그것 좀 건네주시겠어요?", "쿠쥬 파-스 댓 투 미, 플리즈?"),
      ("You're wrong.", "I see it a little differently.", "저는 조금 다르게 생각해요", "아이 씨 잇 어 리틀 디퍼런틀리")]
ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(round(x%1*1000)):03}"
items = []
for x in rep["items"]:
    a, b, k = x["start"], x["start"] + x["dur"], x.get("k")
    if x["kind"] == "hook": items.append((a, b, "I want coffee. / What? / Give me that.\n이렇게 말하면 무례해요"))
    if x["kind"] == "title": items.append((a, b, "이렇게 말하지 말고 따라 말해 보세요 🎤"))
    if x["kind"] == "rude": items.append((a, b, f"❌ {PH[k][0]}"))
    if x["kind"] == "say": items.append((a, b, f"⭕ {PH[k][1]}\n{PH[k][2]}"))
    if x["kind"] == "again": items.append((a, b, f"👂 한 번 더: {PH[k][1]}\n{PH[k][3]}"))
    if x["kind"] == "turn": items.append((a, b, f"🎤 따라 말해 보세요: {PH[k][1]}"))
    if x["kind"] == "outro": items.append((a, rep["end"], "따라 해 봤다면 댓글에 🎤\nPart 2: 나머지 5문장!"))
open(sys.argv[1], "w").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, ts(s), ts(e), t) for i, (s, e, t) in enumerate(items)))
print(len(items), "srt entries")
PY
cp $P/caption_rep.txt "$D/caption.txt"; ls -la $D
