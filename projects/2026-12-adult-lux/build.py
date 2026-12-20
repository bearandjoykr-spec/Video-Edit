"""성인 영유 1기 모집 — clean & premium version (Joy, 20 Dec 2026). Joy's talking head (raw-footage/2026-12-20_today.mp4, 65.7 s),
pauses over 0.4 s shortened, the goodbye wave kept. Captions timed on the FINAL cut (Whisper DTW tokens snapped to voice onsets),
as in the proven 성인 영유 reels. Writes remotion/public/lux/main.mp4 and remotion/src/lux.json.
Run (repo root): .venv/bin/python projects/2026-12-adult-lux/build.py"""
import json, os, subprocess, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../.."; A = f"{H}/audio"; os.makedirs(A, exist_ok=True)
SRC = f"{R}/raw-footage/2026-12-20_today.mp4"; OUTD = f"{R}/remotion/public/lux"; os.makedirs(OUTD, exist_ok=True); OUT = f"{OUTD}/main.mp4"
WH, MD = f"{R}/tools/whisper.cpp/build/bin/whisper-cli", f"{R}/tools/whisper.cpp/models/ggml-large-v3-turbo.bin"
ENC = ["-c:v", "h264_videotoolbox", "-b:v", "20M", "-r", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2"]
dur = lambda p: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

def voice(path, step=.02, bridge=0, floor=-99):
    with wave.open(path) as f:
        sr = f.getframerate(); a = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
    w = int(sr * step); r = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + w] ** 2)) + 1e-9) for i in range(0, len(a) - w, w)])
    sp = r > max(np.percentile(r, 10) + 14, floor); runs, i = [], 0
    while i < len(sp):
        if sp[i]:
            j = i
            while j < len(sp) and (sp[j] or (bridge and sp[j:j + bridge].any())): j += 1
            if j - i > 2: runs.append([i * step, j * step])
            i = j
        else: i += 1
    return runs

# 1. jump cuts: keep speech, pauses over 0.4 s shortened
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-ac", "1", "-ar", "16000", f"{A}/src.wav"], check=True)
runs = voice(f"{A}/src.wav", floor=-43)                              # breaths (~-50 dB) are not speech
merged = [runs[0][:]]
for s, e in runs[1:]:
    if s - merged[-1][1] < .4: merged[-1][1] = e
    else: merged.append([s, e])
END = dur(SRC) - .05                                                  # the wave after "안녕" plays out
segs = [[max(0, s - .2), min(END, e + .22)] for s, e in merged if s < END]
for k in range(1, len(segs)):
    if segs[k][0] < segs[k - 1][1]: segs[k][0] = segs[k - 1][1]
segs = [s for s in segs if s[1] - s[0] > .15]; segs[0][0] = 0; segs[-1][1] = END
fc, cat = [], ""
for k, (s0, e0) in enumerate(segs):
    fc.append(f"[0:v]trim={s0:.3f}:{e0:.3f},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={s0:.3f}:{e0:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={e0 - s0 - .02:.3f}:d=0.02[a{k}]")
    cat += f"[v{k}][a{k}]"
fc.append(cat + f"concat=n={len(segs)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", *ENC, OUT], check=True)
total = dur(OUT)
cuts, acc = [], 0                                                     # jump-cut times on the final cut (for 5-frame crossfades / zoom steps)
for s0, e0 in segs[:-1]: acc += e0 - s0; cuts.append(round(acc, 3))
print(len(segs), "segments ->", round(total, 3), "s")

# 2. word times on the final cut (Korean)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT, "-ac", "1", "-ar", "16000", f"{A}/fin.wav"], check=True)
toks = []
for s in range(0, int(total) + 1, 10):
    off = max(0, s - 1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(off), "-t", "12", "-i", f"{A}/fin.wav", f"{A}/c{s}.wav"], check=True)
    subprocess.run([WH, "-m", MD, "-l", "ko", "-nfa", "-dtw", "large.v3.turbo", "-ojf", "-of", f"{A}/c{s}", "-f", f"{A}/c{s}.wav"], check=True, capture_output=True)
    for seg in json.load(open(f"{A}/c{s}.json"))["transcription"]:
        for tk in seg.get("tokens", []):
            tx = tk["text"].strip(); t = off + tk["t_dtw"] / 100
            if tx and not tx.startswith("[_") and (s <= t < s + 10): toks.append((t, tx))
toks.sort()
open(f"{H}/words_final.txt", "w").write(" ".join(f"{t:.2f}:{w}" for t, w in toks))
stream = [(ch, t) for t, tx in toks for ch in tx if ch not in " .,?!'\"…"]
text = "".join(c for c, _ in stream)
vr = voice(f"{A}/fin.wav", .01, 8)
def snap(t):
    c = [s for s, _ in vr if t - .35 <= s <= t + .05]
    return min(c, key=lambda s: abs(s - t)) if c else t - .08
pos = 0
def find(keys, move=True):
    global pos
    for key in keys.split("|"):
        k = text.find(key, pos)
        if k >= 0:
            if move: pos = k + len(key)
            return snap(stream[k][1])
    return None

# (id, caption, first word(s) heard, line-2 first word). [..] cream-gold keyword, {..} soft blue keyword
L = [("hook", "혹시 [어른도]\n영유에 다닐 수\n있다는 거 아세요?", "혹시", "영류|영유"),
     ("travel", "여행 가서 외국인과\n자연스럽게 [스몰톡] 하고 싶은 분", "여행", "자연"),
     ("busy", "영어는 배우고 싶은데\n학원 다닐 [시간]은 없는 분", "영어를배|영어를|배우고", "학원"),
     ("joy", "한국인 선생님의\n{설명}이 편하지만", "한국인", "설명"),
     ("mark", "[영국 원어민]의 발음과 표현도\n배우고 싶은 분", "영국", "배우"),
     ("one", "이 중 [하나라도]\n해당되시나요?", "이중|중하나", "해당"),
     ("title", "4주 동안 함께할\n[성인 영유 1기] 신입생 모집", "저희|베어", "성인"),
     ("30", "학원에 갈 필요 없이\n평일 [하루 30분]", "학원에직접|학원에|직접", "평일"),
     ("speak", "실생활에서 바로 쓰는 표현을 배우고\n[소리 내어] 말하는 연습까지", "실생활", "직접|소리"),
     ("fb", "영국인 선생님 {마크}의\n[음성 피드백]도 받아요", "그리고|영국인", "음성"),
     ("lv1", "영어가 아직 어렵다면\n[초급반]", "영어가아직|아직", "초급"),
     ("lv2", "더 자연스럽게 말하고 싶다면\n{중급반}", "조금더|조금", "중급|중국"),
     ("goal", "2027년 [새해 목표]도\n영어 공부인가요?", "2027|이천|년새해|새해", "영어"),
     ("together", "이번엔 [혼자 말고]\n저희와 함께 시작해요", "이번엔|이번", "저희"),
     ("date", "[1월 4일] 개강\n프로필 링크에서 입학 신청", "계약|개강|1월|일월", "프로필"),
     ("bus", "저희 [노란 버스]\n이제 곧 출발합니다", "노란|저희노", "이제"),
     ("hurry", "아직 안 타신 분들\n[얼른 탑승]하세요!", "아직", "얼른"),
     ("see", "그럼 우리\n[성인 영유]에서 만나요", "그럼", "성인"),
     ("bye", "안녕! 👋", "안녕", None)]
caps = []
for cid, txt, k1, k2 in L:
    t = find(k1)
    assert t is not None, ("not heard", k1, text[pos:pos + 60])
    c = {"id": cid, "s": round(max(0, t - .04), 3), "text": txt}
    if k2:
        save = pos; t2 = find(k2, move=False); pos = save
        if t2 and t2 > t + .3: c["l2"] = round(t2 - .04, 3)
    caps.append(c)
caps[0]["s"] = 0
for k in range(len(caps)): caps[k]["e"] = round(caps[k + 1]["s"] - .02, 3) if k + 1 < len(caps) else round(total, 3)
plan = {"fps": 30, "duration": round(total, 3), "frames": int(np.ceil(total * 30)), "cuts": cuts, "caps": caps}
json.dump(plan, open(f"{R}/remotion/src/lux.json", "w"), ensure_ascii=False, indent=1)
print(text)
for c in caps: print(c["id"], c["s"], c.get("l2", ""), c["text"].replace("\n", " / "))
