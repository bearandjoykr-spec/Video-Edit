#!/bin/bash
# 따라 말하기 Part 1 Instagram package: MP4 (libx264 9M, bt709 tv range), cover (frame 15), Korean srt (from rude_rep.json), caption.
# Usage (repo root): bash projects/2026-12-rude-phrases/export_rep.sh [PART]  (1, 2, or 3 = all ten): renders, mixes and packages that part.
set -e; export PATH=/opt/homebrew/bin:$PATH
N=${1:-1}; C=RudeRepeat; J=rude_rep.json; [ "$N" = 2 ] && C=RudeRepeat2 && J=rude_rep2.json; [ "$N" = 3 ] && C=RudeRepeatFull && J=rude_rep3.json
P=projects/2026-12-rude-phrases; D=exports/instagram/rude-phrases-repeat; [ "$N" = 2 ] && D=exports/instagram/rude-phrases-repeat-2; B=BearJoy_RudeEnglish_Repeat_Part$N; [ "$N" = 3 ] && D=exports/instagram/rude-phrases-repeat-full && B=BearJoy_RudeEnglish_Repeat_Full; mkdir -p $D
(cd remotion && npx remotion render src/index.ts $C ../renders/rr${N}_pic.mp4 --concurrency=8 --log=error </dev/null)
.venv/bin/python $P/mix_rep.py renders/rr${N}_pic.mp4 $P/rr${N}_preview.mp4 $N
ffmpeg -nostdin -v error -y -i $P/rr${N}_preview.mp4 -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$D/$B.mp4"
(cd remotion && npx remotion still src/index.ts $C ../$D/cover.png --frame=15 --log=error </dev/null) && ffmpeg -nostdin -v error -y -i $D/cover.png -q:v 2 "$D/${B}_Cover.jpg" && rm $D/cover.png
python3 - "$D/${B}_ko.srt" "$J" <<'PY'
import json, sys
rep = json.load(open("remotion/src/" + sys.argv[2]))
PH = [("I want coffee.", "Could I have a coffee, please?", "커피 한 잔 주시겠어요?", "쿠다이 해버 커피, 플리즈?"),
      ("What?", "Could you say that again, please?", "다시 한번 말씀해 주시겠어요?", "쿠쥬 세이 댓 어겐, 플리즈?"),
      ("Move.", "Excuse me, could I get past?", "실례합니다, 좀 지나가도 될까요?", "익스큐즈 미, 쿠다이 겟 파-스트?"),
      ("Give me that.", "Could you pass that to me, please?", "그것 좀 건네주시겠어요?", "쿠쥬 파-스 댓 투 미, 플리즈?"),
      ("You're wrong.", "I see it a little differently.", "저는 조금 다르게 생각해요", "아이 씨 잇 어 리틀 디퍼런틀리"),
      ("Calm down.", "I can see you're upset. Would you like to talk?", "속상해 보이네요. 얘기 좀 할까요?", "아이 캔 씨 유어 업셋. 우쥬 라익 투 톡?"),
      ("That's not my problem.", "I'm afraid I can't help with that.", "죄송하지만 그건 도와드리기 어려워요", "아임 어프레이드 아이 칸트 헬프 위드 댓"),
      ("Hurry up.", "We need to leave soon. Could you get ready, please?", "곧 나가야 해요. 준비해 줄래요?", "위 니드 투 리브 순. 쿠쥬 겟 레디, 플리즈?"),
      ("I don't care.", "Either is fine with me.", "저는 둘 다 좋아요", "아이더 이즈 파인 위드 미"),
      ("That's boring.", "It's not really my thing.", "제 취향은 아니에요", "잇츠 낫 리얼리 마이 띵")]
two = rep.get("part", 1) == 2
ts = lambda x: f"{int(x//3600):02}:{int(x%3600//60):02}:{int(x%60):02},{int(round(x%1*1000)):03}"
items = []
for x in rep["items"]:
    a, b, k = x["start"], x["start"] + x["dur"], x.get("k")
    if x["kind"] == "hook": items.append((a, b, ("Calm down. / Hurry up. / I don't care." if two else "I want coffee. / What? / Give me that.") + "\n이렇게 말하면 무례해요"))
    if x["kind"] == "title": items.append((a, b, "이렇게 말하지 말고 따라 말해 보세요 🎤"))
    if x["kind"] == "rude": items.append((a, b, f"❌ {PH[k][0]}"))
    if x["kind"] == "say": items.append((a, b, f"⭕ {PH[k][1]}\n{PH[k][2]}"))
    if x["kind"] == "again": items.append((a, b, f"👂 한 번 더: {PH[k][1]}\n{PH[k][3]}"))
    if x["kind"] == "turn": items.append((a, b, f"🎤 따라 말해 보세요: {PH[k][1]}"))
    if x["kind"] == "outro": items.append((a, rep["end"], "따라 해 봤다면 댓글에 🎤\n" + ("Part 1도 저장해 두세요!" if two else "저장해 두고 매일 따라 말해요!" if rep.get("part") == 3 else "Part 2: 나머지 5문장!")))
open(sys.argv[1], "w").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, ts(s), ts(e), t) for i, (s, e, t) in enumerate(items)))
print(len(items), "srt entries")
PY
cp $P/caption_rep$([ "$N" != 1 ] && echo $N).txt "$D/caption.txt"; ls -la $D
