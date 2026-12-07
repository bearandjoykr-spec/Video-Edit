"""성인 영유 모집 3 — "새해 목표 1번, 영어" (Joy, 7 Dec 2026). Mark's hook ("Welcome to 영유!", raw-footage/adult-recruit3/hook.mov)
then Joy's talking head (main.mov, 36 s) with pauses over 0.4 s shortened and the goodbye wave kept.
Her words "매주 토요일에는" are cut out of the "발표" line: by Joy's rules the 발표회 is on Friday and only the voice feedback is on
Saturday, so the edit says "한 주 동안 배운 문장으로 발표하고" with a 금요일 발표회 chip, then 토요일 on the feedback line.
Captions are timed on the FINAL cut (Whisper DTW tokens snapped to voice onsets), as in the first two 성인 영유 reels.
Writes remotion/public/adult3/main.mp4 and remotion/src/adult3.json. Run (repo root): .venv/bin/python projects/2026-12-adult-recruit3/build.py"""
import json, os, subprocess, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../.."; A = f"{H}/audio"; os.makedirs(A, exist_ok=True)
RAW = f"{R}/raw-footage/adult-recruit3"; OUTD = f"{R}/remotion/public/adult3"; os.makedirs(OUTD, exist_ok=True); OUT = f"{OUTD}/main.mp4"
WH, MD = f"{R}/tools/whisper.cpp/build/bin/whisper-cli", f"{R}/tools/whisper.cpp/models/ggml-large-v3-turbo.bin"
ENC = ["-c:v", "h264_videotoolbox", "-b:v", "20M", "-r", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2"]

def voice(path, step=.02, bridge=0):
    with wave.open(path) as f:
        sr = f.getframerate(); a = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
    w = int(sr * step); r = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + w] ** 2)) + 1e-9) for i in range(0, len(a) - w, w)])
    sp = r > np.percentile(r, 10) + 14; runs, i = [], 0
    while i < len(sp):
        if sp[i]:
            j = i
            while j < len(sp) and (sp[j] or (bridge and sp[j:j + bridge].any())): j += 1
            if j - i > 2: runs.append([i * step, j * step])
            i = j
        else: i += 1
    return runs

# 1. Mark's hook, as is (2.67 s)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{RAW}/hook.mov", "-vf", "scale=1080:1920,fps=30", *ENC, f"{A}/hook.mp4"], check=True)
HK = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{A}/hook.mp4"], capture_output=True, text=True).stdout)

# 2. Joy: jump cuts, minus "매주 토요일에는"
SRC = f"{RAW}/main.mov"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-ac", "1", "-ar", "16000", f"{A}/src.wav"], check=True)
runs = voice(f"{A}/src.wav")
merged = [runs[0][:]]
for s, e in runs[1:]:
    if s - merged[-1][1] < .4: merged[-1][1] = e
    else: merged.append([s, e])
END = 35.6                                                            # the wave after "안녕" plays out
CUT = (19.54, 20.37)                                                  # "매주 토요일에는" (raw word times 19.66–20.32, next word 한 at ~20.40)
segs = [[max(0, s - .12), min(END, e + .2)] for s, e in merged if s < END]
for k in range(1, len(segs)):
    if segs[k][0] < segs[k - 1][1]: segs[k][0] = segs[k - 1][1]
out = []
for s, e in segs:                                                     # split around the cut
    if e <= CUT[0] or s >= CUT[1]: out.append([s, e])
    else:
        if s < CUT[0]: out.append([s, CUT[0]])
        if e > CUT[1]: out.append([CUT[1], e])
segs = [s for s in out if s[1] - s[0] > .15]; segs[-1][1] = END
fc, cat = [], ""
for k, (s0, e0) in enumerate(segs):
    fc.append(f"[0:v]trim={s0:.3f}:{e0:.3f},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={s0:.3f}:{e0:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={e0 - s0 - .02:.3f}:d=0.02[a{k}]")
    cat += f"[v{k}][a{k}]"
fc.append(cat + f"concat=n={len(segs)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", *ENC, f"{A}/joy.mp4"], check=True)

# 3. hook + Joy
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/hook.mp4", "-i", f"{A}/joy.mp4", "-filter_complex", "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]",
                "-map", "[v]", "-map", "[a]", *ENC, OUT], check=True)
total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUT], capture_output=True, text=True).stdout)
print("hook", round(HK, 3), "+ joy", len(segs), "segments ->", round(total, 3), "s")

# 4. word times on the final cut (Joy's part; Korean)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT, "-ac", "1", "-ar", "16000", f"{A}/fin.wav"], check=True)
toks = []
for s in range(int(HK), int(total) + 1, 10):
    off = max(0, s - 1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(off), "-t", "12", "-i", f"{A}/fin.wav", f"{A}/c{s}.wav"], check=True)
    subprocess.run([WH, "-m", MD, "-l", "ko", "-nfa", "-dtw", "large.v3.turbo", "-ojf", "-of", f"{A}/c{s}", "-f", f"{A}/c{s}.wav"], check=True, capture_output=True)
    for seg in json.load(open(f"{A}/c{s}.json"))["transcription"]:
        for tk in seg.get("tokens", []):
            tx = tk["text"].strip(); t = off + tk["t_dtw"] / 100
            if tx and not tx.startswith("[_") and (s <= t < s + 10) and t >= HK - .1: toks.append((t, tx))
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

# (caption, first word(s) heard, line-2 first word). [..] yellow, {..} sky blue, <..> wiggles
L = [("새해 목표 1번,\n[영어]", "새해", "영어"),
     ("2027년엔 꼭\n{함께} 이뤄 봐요", "2027|이천|년엔", "함께"),
     ("새해 첫 월요일에 등원하는\n[성인 영유 1기]에서", "새해첫|첫월|월요일", "성인"),
     ("4주 동안 함께 달려갈\n<어른이>들을 찾고 있어요", "4주|사주|주동안", "어른"),
     ("평일 [하루 30분]", "평일", None),
     ("영국인 {마크 티처}의 발음을 듣고\n[따라 말한 뒤]", "영국", "따라"),
     ("그날 배운 문장을\n[직접] 말해 봐요", "그날", "직접"),
     ("한 주 동안 배운 문장으로\n[발표]하고", "한주|주동안|동안", "발표"),
     ("마크 티처의\n{음성 피드백}도 받아요", "마크", "음성"),
     ("댓글에 [\"저요\"]라고 남겨 주시면\n{입학 지원서}를 보내 드릴게요", "댓글|글에저요", "입학"),
     ("[노란 버스] 자리가\n얼마 남지 않았어요", "노란", "얼마"),
     ("함께 버스 탈 [친구]에게도\n{공유}해 주세요", "함께버스|버스탈|버스", "공유"),
     ("안녕! 👋", "안녕", None)]
caps = [{"s": 0, "text": "Welcome to [영유]!", "hook": True}]
for txt, k1, k2 in L:
    t = find(k1)
    assert t is not None, ("not heard", k1, text)
    c = {"s": round(max(HK, t - .04), 3), "text": txt}
    if k2:
        save = pos; t2 = find(k2, move=False); pos = save
        if t2 and t2 > t + .3: c["l2"] = round(t2 - .04, 3)
    caps.append(c)
caps[1]["s"] = round(HK, 3)
for k in range(len(caps)): caps[k]["e"] = round(caps[k + 1]["s"] - .02, 3) if k + 1 < len(caps) else round(total, 3)
plan = {"fps": 30, "duration": round(total, 3), "frames": int(np.ceil(total * 30)), "hook": round(HK, 3), "caps": caps}
json.dump(plan, open(f"{R}/remotion/src/adult3.json", "w"), ensure_ascii=False, indent=1)
print(text)
for k, c in enumerate(caps): print(k, c["s"], c.get("l2", ""), c["text"].replace("\n", " / "))
