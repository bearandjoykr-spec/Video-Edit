"""성인 영유 모집 2 — "어른이 영유의 하루" (Joy, 6 Dec 2026). Joy talking-head (raw-footage/adult-recruit2/main.mov, 48 s), pauses over
0.4 s shortened, the goodbye wave kept. Hook: her comment screen recording (IDs blurred) behind a counter. Captions are timed on the
FINAL cut (Whisper DTW tokens snapped to her voice onsets, as in the first 성인 영유 reel). Writes remotion/public/adult2/main.mp4 and
remotion/src/adult2.json. Run (repo root): .venv/bin/python projects/2026-12-adult-recruit2/build.py"""
import json, os, subprocess, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../.."; A = f"{H}/audio"; os.makedirs(A, exist_ok=True)
SRC = f"{R}/raw-footage/adult-recruit2/main.mov"; OUT = f"{R}/remotion/public/adult2/main.mp4"
WH, MD = f"{R}/tools/whisper.cpp/build/bin/whisper-cli", f"{R}/tools/whisper.cpp/models/ggml-large-v3-turbo.bin"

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

# 1. jump cuts on the source
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-ac", "1", "-ar", "16000", f"{A}/src.wav"], check=True)
runs = voice(f"{A}/src.wav")
merged = [runs[0][:]]
for s, e in runs[1:]:
    if s - merged[-1][1] < .4: merged[-1][1] = e
    else: merged.append([s, e])
END = 48.2                                                           # the wave after "안녕" plays out
segs = [[max(0, s - .12), min(END, e + .2)] for s, e in merged if s < END]
for k in range(1, len(segs)):
    if segs[k][0] < segs[k - 1][1]: segs[k][0] = segs[k - 1][1]
segs = [s for s in segs if s[1] - s[0] > .15]; segs[-1][1] = END
total = round(sum(e - s for s, e in segs), 3)
fc, cat = [], ""
for k, (s0, e0) in enumerate(segs):
    fc.append(f"[0:v]trim={s0:.3f}:{e0:.3f},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={s0:.3f}:{e0:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={e0 - s0 - .02:.3f}:d=0.02[a{k}]")
    cat += f"[v{k}][a{k}]"
fc.append(cat + f"concat=n={len(segs)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "h264_videotoolbox", "-b:v", "20M", "-r", "30", "-c:a", "aac", "-b:a", "256k", OUT], check=True)
print("cut", len(segs), "segments ->", total, "s (from 48.27)")

# 2. word times on the final cut
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT, "-ac", "1", "-ar", "16000", f"{A}/fin.wav"], check=True)
toks = []
for s in range(0, int(total) + 1, 10):
    off = max(0, s - 1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(off), "-t", "12", "-i", f"{A}/fin.wav", f"{A}/c{s}.wav"], check=True)
    subprocess.run([WH, "-m", MD, "-l", "ko", "-nfa", "-dtw", "large.v3.turbo", "-ojf", "-of", f"{A}/c{s}", "-f", f"{A}/c{s}.wav"], check=True, capture_output=True)
    for seg in json.load(open(f"{A}/c{s}.json"))["transcription"]:
        for tk in seg.get("tokens", []):
            tx = tk["text"].strip(); t = off + tk["t_dtw"] / 100
            if tx and not tx.startswith("[_") and (s <= t < s + 10 or (s == 0 and t < 10)): toks.append((t, tx))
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

# (caption with [keyword] marks, first word(s) heard, line-2 first word)
L = [("[2027 성인 영유]\n모집합니다", "성인", None),
     ("지난 영상에 댓글이\n[300개] 가까이 달렸어요", "지난", "가까이"),
     ("그래서 오늘은 [어른이 영유]의\n하루를 보여 드릴게요", "그래서", "하루"),
     ("아침에 {마크쌤 음성}이랑\n[오늘의 문장] 카드가 카톡으로 와요", "아침", "오늘의"),
     ("출근길에\n짧은 [수업 영상]을 보고", "출근", "짧은"),
     ("저녁엔 오늘 배운 문장으로\n{내 이야기}를 녹음해요", "저녁", "내이야기|이야기"),
     ("금요일엔 그 주에 배운 문장으로\n짧게 [발표]해요", "금요일", "짧게"),
     ("[영상] 혹은 {녹음}으로 보내 주세요", "영상", None),
     ("그리고 [토요일]에 영국인 마크쌤이\n직접 듣고 {음성 피드백}을 보내 드려요", "그리고", "직접"),
     ("첫 등원은\n[1월 4일]이에요", "첫등원|첫", "1월|일월"),
     ("등원 2주 전부터 {예습 자료}를 보내 드리고\n반 배정도 시작해요", "등원", "배정|정도"),
     ("예습부터 함께하고 싶으시면\n미리 [입학 신청] 해 주세요", "예습부터", "미리"),
     ("댓글에 [\"저요\"]라고 남겨 주시면\n{입학 안내서} 보내 드릴게요", "댓글|글에저요", "입학"),
     ("그럼 [어른이 영유]에서 만나요\n안녕! 👋", "그럼", "안녕")]
caps = []
for txt, k1, k2 in L:
    t = find(k1)
    assert t is not None, ("not heard", k1, text)
    c = {"s": round(max(0, t - .04), 3), "text": txt}
    if k2:
        save = pos; t2 = find(k2, move=False); pos = save
        if t2 and t2 > t + .3: c["l2"] = round(t2 - .04, 3)
    caps.append(c)
caps[0]["s"] = 0
for k in range(len(caps)): caps[k]["e"] = round(caps[k + 1]["s"] - .02, 3) if k + 1 < len(caps) else total
plan = {"fps": 30, "duration": total, "frames": int(np.ceil(total * 30)), "caps": caps}
json.dump(plan, open(f"{R}/remotion/src/adult2.json", "w"), ensure_ascii=False, indent=1)
print(text)
for k, c in enumerate(caps): print(k, c["s"], c.get("l2", ""), c["text"].replace("\n", " / "))
