""""2027 성인 영유 모집" (Joy, 4 Dec 2026, no DAY number). Joy talking-head (raw-footage/adult-eng/main.mov) with pauses
over 0.4 s shortened (jump cuts, soft endings kept), captions on her lines at chest height, and her screen recording of the free
'7-day roadmap' resource (raw-footage/day41/screen.mov) in a card while she talks about it (her reference: hailey_ourhabit reel).
Word stamps: Whisper per 10 s chunk (words_raw.txt). Run (repo root): .venv/bin/python projects/2026-11-day41-home-english/build.py"""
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
END = 66.0                                                          # after "그럼 안녕" and the wave
segs = [[max(0, s - .12), min(END, e + .2)] for s, e in merged if s < END]
for k in range(1, len(segs)):
    if segs[k][0] < segs[k - 1][1]: segs[k][0] = segs[k - 1][1]
segs = [s for s in segs if s[1] - s[0] > .15]
segs[-1][1] = END
tl, t = [], 0.0
for s, e in segs: tl.append((s, e, t)); t += e - s
total = round(t, 3)
def m(x):
    for s, e, o in tl:
        if x <= e: return round(o + max(0, x - s), 3)
    return total
fc, cat = [], ""
for k, (s, e, _) in enumerate(tl):
    fc.append(f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={e - s - .02:.3f}:d=0.02[a{k}]")
    cat += f"[v{k}][a{k}]"
fc.append(cat + f"concat=n={len(tl)}:v=1:a=1[v][a]")
os.makedirs(f"{R}/remotion/public/adult", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{R}/raw-footage/adult-eng/main.mov", "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "h264_videotoolbox", "-b:v", "20M", "-c:a", "aac", "-b:a", "256k", f"{R}/remotion/public/adult/main.mp4"], check=True)
first = lambda word, after=0: next(m(s) for s, x in W if x.startswith(word) and s >= after)
L = [("성인", "2027 성인 영유 모집합니다"), ("새해", "새해 목표 1번이\n3년째 영어다"), ("How", "\"How are you?\"에 할 수 있는 말이\n\"I'm fine\"뿐이다"),
     ("여행", "여행 가면 주문은\n번역기가 한다"), ("혹시", "혹시… 나라고 생각하는 분\n계신가요?"), ("맞아요", "맞아요."),
     ("그래서", "그래서 만들었습니다"), ("어른이들을", "어른이들을 위한 영유!"), ("영유", "영유 다니는 일곱 살은\n왜 영어를 잘할까요?"),
     ("그야", "아침 9시부터 3시까지\n영어만 듣거든요"), ("사실", "사실 우리는 그게 어렵잖아요"), ("그래서", "그래서 영유의 하루를 통째로\n어른이들의 일과에 넣었어요"),
     ("필요한", "필요한 건 딱 하나예요"), ("틀려도", "틀려도 부끄러워하지 않고"), ("열정을", "열정을 갖고 킵고잉 하는 사람!"),
     ("교육경력", "교육 경력 20년의 영국인 마크쌤"), ("그리고", "그리고 영유 강사 출신인 제가\n여러분의 담임이 될 거예요"),
     ("하루", "하루 커피 한 잔 값으로 다니는 영유"), ("한", "한 명 한 명 챙기기 위해\n1기는 딱 12명만 받아요"),
     ("2027년", "2027년 1월 개강이 목표지만"), ("12명이", "12명이 모이면\n이번 달에 바로 시작해요"),
     ("위에", "위에서 하나라도 해당되면\n댓글에 \"저요\" 남겨 주세요"), ("입학", "입학 안내서 보내 드릴게요!"), ("안녕", "안녕! 👋")]
starts, after = [], 0
for wd, _ in L:
    s0 = next(x for x in W if x[1].startswith(wd) and x[0] >= after); starts.append(m(s0[0])); after = s0[0] + .01
caps = [{"s": max(0, starts[k] - .05), "e": (starts[k + 1] - .05) if k + 1 < len(L) else total, "text": L[k][1]} for k in range(len(L))]
cue = lambda w, a=0: first(w, a)
plan = {"fps": 30, "duration": total, "frames": int(np.ceil(total * 30)), "caps": caps,
        "c": {"check": [cue("새해"), cue("How"), cue("여행")], "me": cue("혹시"), "made": cue("어른이들을"), "seven": cue("영유", 17.9), "clock": cue("아침"),
              "day": cue("그래서", 27), "one": cue("필요한"), "keep": cue("킵고잉"), "mark": cue("교육경력"), "joy": cue("영유강사"), "coffee": cue("커피"),
              "seats": cue("12명만"), "jan": cue("2027년"), "now": cue("12명이"), "cta": cue("댓글에"), "guide": cue("입학"), "bye": cue("안녕")}}
json.dump(plan, open(f"{R}/remotion/src/adult.json", "w"), ensure_ascii=False, indent=1)
print(f"total {total}s", plan["c"])
