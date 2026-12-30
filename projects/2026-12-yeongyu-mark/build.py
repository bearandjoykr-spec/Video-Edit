"""Mark's 성인 영유 reel (Joy, 30 Dec 2026): jump-cut raw-footage/yeongyu-mark.mp4 -> remotion/public/ym/main.mp4, captions -> remotion/src/data/yeongyuMark.json
`shots` = stills captured from the finished Beginner / Intermediate Day 1 class videos (Joy: real class scenes, not the promo cards)
Run from the repo root: python3 projects/2026-12-yeongyu-mark/build.py [data]"""
import json, subprocess, sys
# kept pieces of the original (seconds); 30.2-39.9 is a false start, 64.2-67.1 a stumble
K = [(.86, 4.92), (5.12, 7.95), (8.15, 10.03), (10.60, 15.72), (16.02, 18.18), (18.52, 20.13), (20.34, 21.32), (21.62, 26.45), (26.45, 27.98), (28.12, 28.85), (29.0, 30.22),
     (39.86, 45.69), (45.94, 47.40), (47.84, 50.72), (51.08, 53.32), (53.88, 54.80), (54.93, 59.20), (59.32, 64.22), (67.03, 70.58), (70.92, 72.38), (72.58, 75.08), (75.40, 77.86), (78.10, 79.17), (79.25, 79.90)]
K = [(round(a * 30) / 30, round(b * 30) / 30) for a, b in K]
def m(t):
    o = 0
    for a, b in K:
        if t < a: return o
        if t <= b: return o + t - a
        o += b - a
    return o
total = sum(b - a for a, b in K)
# start in the original | second line start | text ([..] mint and bigger) | options
C = [(.86, 0, "[2027 성인 영유]\n개강 5일 전!", dict(chip=["1기 모집", "p"], big=1, cam="in", tag=1)),
     (2.66, 3.3, "1월 4일 월요일,\n[드디어 시작해요]", dict(chip=["D-5", "p"])),
     (5.12, 0, "어른이들을 위한 [영유]!", dict(blocks=1)),
     (10.60, 13.5, "새해 목표 1번이\n[3년째 영어]인가요?", dict(chip=["체크 1", "m"])),
     (16.02, 18.52, "누가 \"How are you?\" 하면\n[\"I'm fine\"]만 나오나요?", dict(chip=["체크 2", "m"])),
     (21.62, 23.5, "알아듣긴 하는데\n[말하려면] 막히나요?", dict(chip=["체크 3", "m"], cam="out")),
     (26.60, 28.12, "반은 [두 개]예요\n[초급] 그리고 [중급]", dict(chip=["나는 어느 반?", "p"], shots=["b_8", "i_171"], two=1)),
     (39.86, 0, "이제 [막 시작]하는 분도", dict(chip=["초급", "m"], shots=["b_8"])),
     (41.95, 43.35, "조금은 알지만\n[자신 있게] 말하고 싶은 분도", dict(chip=["중급", "p"], shots=["i_171", "i_246"])),
     (45.94, 0, "[딱 맞는 반]이 있어요", dict(cam="in")),
     (47.84, 51.08, "영어가 [내 하루]로 들어와요\n[영유 아이들]처럼요", dict(shots=["i_221", "i_141", "i_246"])),
     (53.88, 0, "저는 [마크]예요", dict(chip=["Mark 🇬🇧", "m"])),
     (54.93, 56.5, "영국에서 온 선생님,\n교육 경력 [20년]이에요", dict(chip=["Mark 🇬🇧", "m"])),
     (59.32, 0, "[영유 강사] 출신\n조이쌤과 함께 가르쳐요", dict(chip=["Joy 🇰🇷", "p"], shots=["i_56", "i_80"])),
     (67.03, 67.7, "1기는 한 반에\n[딱 12명]만 받아요", dict(cam="in")),
     (70.92, 72.58, "댓글에 [\"영유\"] 남겨 주시면\n[입학 안내서] 보내 드려요", dict(chip=["댓글", "p"])),
     (75.40, 0, "[1월 4일 월요일]에 시작해요", dict(chip=["D-5", "p"])),
     (78.10, 0, "그날 [만나요!]", dict())]
total = 1815 / 30   # ends on 'See you there!': the blurred goodbye wave cannot be cut out cleanly
s = [m(c[0]) for c in C]; caps = []
for i, (a, l2, t, o) in enumerate(C): caps.append(dict(s=round(s[i], 3), e=round(s[i + 1] if i + 1 < len(C) else total, 3), l2=round(m(l2), 3) if l2 else 0, t=t, **o))
# Joy: open on the class scene ("영어가 내 하루로 들어와요") as the hook, then the introduction. main.mp4 / mark.webm stay in filming order; `src` = [new start, file start, length] in frames
P, Q = 1027, 1182; src = [[0, P, Q - P], [Q - P, 0, P], [Q, Q, round(total * 30) - Q]]
mv = lambda x: x - P / 30 if P - 1 <= x * 30 < Q - 1 else x + (Q - P) / 30 if x * 30 < P - 1 else x
for c in caps: d = c["e"] - c["s"]; c["s"] = max(0, round(mv(c["s"]), 3)); c["e"] = round(c["s"] + d, 3); c["l2"] = c["l2"] and round(mv(c["l2"]), 3)
caps.sort(key=lambda c: c["s"]); caps[0].update(s=0, l2=0, chip=["2027 성인 영유", "p"], shots=["i_141", "i_221", "i_246"])
for a, b in zip(caps, caps[1:]): a["e"] = b["s"]
json.dump(dict(frames=round(total * 30), src=src, caps=caps, blocks=round(mv(m(8.15)), 3)), open("remotion/src/data/yeongyuMark.json", "w"), ensure_ascii=False, indent=1)
print(round(total, 2), "s"); [print(c["s"], c["l2"], c["t"].replace("\n", " / ")) for c in caps]
if sys.argv[1:] == ["data"]: sys.exit()
f = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-a-.02}:d=0.02[a{i}];" for i, (a, b) in enumerate(K))
f += "".join(f"[v{i}][a{i}]" for i in range(len(K))) + f"concat=n={len(K)}:v=1:a=1[v][a];[v]fps=30,colorbalance=rm=-.05:bm=.05:rh=-.02:bh=.04,eq=brightness=.012[o]"
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "raw-footage/yeongyu-mark.mp4", "-filter_complex", f, "-map", "[o]", "-map", "[a]", "-c:v", "h264_videotoolbox", "-b:v", "25M", "-g", "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "remotion/public/ym/main.mp4"], check=True)
