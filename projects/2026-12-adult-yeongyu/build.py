""""2027 성인 영유 모집" (Joy, 4 Dec 2026, no DAY number). Joy talking-head (raw-footage/adult-eng/main.mov) with pauses over 0.4 s
shortened (jump cuts, soft endings kept). Joy (4 Dec): the "2027년 1월 개강… 이번 달에 바로 시작해요" part is cut out; the pause before
"맞아요" is kept whole (the picture spins there); captions start when she actually speaks (Whisper stamps snapped to the voice onset),
and a caption's second line appears when she reaches it. Cues for her curriculum pages (curriculum/, rendered to remotion/public/adult/pages).
Word stamps: Whisper per 10 s chunk (words_raw.txt). Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/build.py,
THEN sync.py (Joy, 4 Dec: the caption times are re-measured on the final cut itself; the ones written here are only a first guess)."""
import json, os, subprocess, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../.."
W = [(float(x.split(":")[0]), x.split(":", 1)[1]) for x in open(f"{H}/words_raw.txt").read().split()]
with wave.open(f"{H}/audio/a16.wav") as f:
    sr = f.getframerate(); a = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
w = int(sr * .02); r = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + w] ** 2)) + 1e-9) for i in range(0, len(a) - w, w)])
sp = r > np.percentile(r, 10) + 14
runs, i = [], 0
while i < len(sp):
    if sp[i]:
        j = i
        while j < len(sp) and sp[j]: j += 1
        runs.append([i * .02, j * .02]); i = j
    else: i += 1
merged = [runs[0]]
for s, e in runs[1:]:
    if s - merged[-1][1] < .4: merged[-1][1] = e
    else: merged.append([s, e])
END = 66.9                                                          # after "그럼 안녕" and the wave
CUT = (53.92, 59.18)                                                # Joy: no "2027년 1월 개강이 목표지만, 12명이 모이면 이번 달에 바로 시작해요"
KEEP = (13.7, 14.62)                                                # the pause before "맞아요" stays (the spin)
merged = [[s0, e0] for s0, e0 in merged if not (s0 >= CUT[0] and e0 <= CUT[1])]
mm = []
for s0, e0 in merged:                                               # a run that spans the cut is split around it
    if e0 <= CUT[0] or s0 >= CUT[1]: mm.append([s0, e0]); continue
    if s0 < CUT[0]: mm.append([s0, CUT[0]])
    if e0 > CUT[1]: mm.append([CUT[1], e0])
merged = mm
mm = []
for s0, e0 in merged:
    if mm and mm[-1][1] >= KEEP[0] - .3 and s0 <= KEEP[1]: mm[-1][1] = e0
    else: mm.append([s0, e0])
merged = mm
segs = [[max(0, s - .12), min(END, e + .2)] for s, e in merged if s < END]
segs = [[max(a0, CUT[1]) if a0 < CUT[1] <= b0 and a0 >= CUT[0] - .3 else a0, min(b0, CUT[0]) if a0 < CUT[0] < b0 else b0] for a0, b0 in segs]
for k in range(1, len(segs)):
    if segs[k][0] < segs[k - 1][1]: segs[k][0] = segs[k - 1][1]
segs = [s for s in segs if s[1] - s[0] > .15]
segs[-1][1] = END
HOLD = (2.47, .75)                                                  # Joy: a beat after "모집합니다!" before the checklist starts (freeze + silence)
sp2 = []
for s0, e0 in segs:
    if s0 < HOLD[0] < e0: sp2 += [[s0, HOLD[0], HOLD[1]], [HOLD[0], e0, 0]]
    else: sp2.append([s0, e0, 0])
tl, t = [], 0.0
for s0, e0, hold in sp2: tl.append((s0, e0, t, hold)); t += e0 - s0 + hold
total = round(t, 3)
def m(x):
    for s0, e0, o, hold in tl:
        if x <= e0: return round(o + max(0, x - s0), 3)
    return total
fc, cat = [], ""
for k, (s0, e0, _, hold) in enumerate(tl):
    vh = f",tpad=stop_mode=clone:stop_duration={hold}" if hold else ""; ah = f",apad=pad_dur={hold}" if hold else ""
    fc.append(f"[0:v]trim={s0:.3f}:{e0:.3f},setpts=PTS-STARTPTS{vh}[v{k}];[0:a]atrim={s0:.3f}:{e0:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={e0 - s0 - .02:.3f}:d=0.02{ah}[a{k}]")
    cat += f"[v{k}][a{k}]"
fc.append(cat + f"concat=n={len(tl)}:v=1:a=1[v][a]")
os.makedirs(f"{R}/remotion/public/adult", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{R}/raw-footage/adult-eng/main.mov", "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "h264_videotoolbox", "-b:v", "20M", "-c:a", "aac", "-b:a", "256k", f"{R}/remotion/public/adult/main.mp4"], check=True)
starts_v = [x[0] for x in runs]
def snap(x):   # Whisper's stamp -> the onset of her voice nearest to it (stamps run up to ~0.5 s early or late)
    c = [v for v in starts_v if x - .45 <= v <= x + .6]
    return min(c, key=lambda v: abs(v - x)) if c else x
first = lambda word, after=0: next(m(snap(s0)) for s0, x in W if x.startswith(word) and s0 >= after)
# (first word, caption, first word of line 2)
L = [("성인", "2027 성인 영유 모집합니다", None), ("새해", "새해 목표 1번이\n3년째 영어다", "3년째"), ("How", "\"How are you?\"에 할 수 있는 말이\n\"I'm fine\"뿐이다", "I'm"),
     ("여행", "여행 가면 주문은\n번역기가 한다", "번역기가"), ("혹시", "혹시… 나라고 생각하는 분\n계신가요?", "계신가요"), ("맞아요", "맞아요.", None),
     ("그래서", "그래서 만들었습니다", None), ("어른이들을", "어른이들을 위한 영유!", None), ("영유", "영유 다니는 일곱 살은\n왜 영어를 잘할까요?", "왜"),
     ("그야", "아침 9시부터 3시까지\n영어만 듣거든요", "영어만"), ("사실", "사실 우리는 그게 어렵잖아요", None), ("그래서", "그래서 영유의 하루를 통째로\n어른이들의 일과에 넣었어요", "어른이들의"),
     ("필요한", "필요한 건 딱 하나예요", None), ("틀려도", "틀려도 부끄러워하지 않고", None), ("열정을", "열정을 갖고 킵고잉 하는 사람!", None),
     ("교육경력", "교육 경력 20년의 영국인 마크쌤", None), ("그리고", "그리고 영유 강사 출신인 제가\n여러분의 담임이 될 거예요", "여러분들의"),
     ("하루", "하루 커피 한 잔 값으로 다니는 영유", None), ("한", "한 명 한 명 챙기기 위해\n1기는 딱 12명만 받아요", "1기는"),
     ("위에", "위에서 하나라도 해당되면\n댓글에 \"저요\" 남겨 주세요", "댓글에"), ("입학", "입학 안내서 보내 드릴게요!", None), ("안녕", "안녕! 👋", None)]
starts, l2, after = [], [], 0
for wd, _, w2 in L:
    s0 = next(x for x in W if x[1].startswith(wd) and x[0] >= after); starts.append(m(snap(s0[0]))); after = s0[0] + .01
    l2.append(m(snap(next(x for x in W if x[1].startswith(w2) and x[0] >= s0[0])[0])) if w2 else None)
starts[5] = m(14.5)                                                  # "맞아요": her voice starts at 14.5 s (Whisper said 14.0)
caps = [{"s": max(0, starts[k] - .03), "e": (starts[k + 1] - .03) if k + 1 < len(L) else total, "text": L[k][1], **({"l2": round(l2[k] - .03, 3)} if l2[k] else {})} for k in range(len(L))]
cue = lambda w, a=0: first(w, a)
plan = {"fps": 30, "duration": total, "frames": int(np.ceil(total * 30)), "caps": caps,
        "c": {"check": [caps[1]["s"], caps[2]["s"], caps[3]["s"]], "me": caps[4]["s"], "spin": [m(13.92), m(14.48)], "made": caps[7]["s"], "seven": caps[8]["s"],
              "clock": caps[9]["s"], "day": caps[11]["s"], "one": caps[12]["s"], "keep": cue("킵고잉"), "mark": caps[15]["s"], "joy": caps[16]["s"],
              "coffee": caps[17]["s"], "seats": caps[18]["s"], "cta": caps[19]["s"], "guide": caps[20]["s"], "bye": caps[21]["s"]}}
json.dump(plan, open(f"{R}/remotion/src/adult.json", "w"), ensure_ascii=False, indent=1)
print(f"total {total}s", plan["c"])
