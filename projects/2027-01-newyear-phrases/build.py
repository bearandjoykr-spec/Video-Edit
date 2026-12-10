"""새해릴스 2 — "늘 쓰던 영어 표현, 이렇게 바꿔보세요!" (Joy, 10 Dec 2026). Joy's intro to camera (0–6 s), an over-the-shoulder Q&A where
Joy asks and Mark answers five phrase swaps (It's okay → No worries! …), Mark's extra line, then Joy's 'Cheers!' comment CTA.
Real footage, one cut: the pause at the raw hard cut (6.17 s). Word times come from Whisper on the FINAL cut, snapped to voice onsets.
Writes remotion/public/phrases27/main.mp4 and remotion/src/phrases27.json. Run (repo root): .venv/bin/python projects/2027-01-newyear-phrases/build.py"""
import csv, json, os, re, subprocess, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../.."; A = f"{H}/audio"; os.makedirs(A, exist_ok=True)
SRC = f"{R}/raw-footage/2027-newyear2/main.mov"; OUTD = f"{R}/remotion/public/phrases27"; os.makedirs(OUTD, exist_ok=True); OUT = f"{OUTD}/main.mp4"
WH, MD = f"{R}/tools/whisper.cpp/build/bin/whisper-cli", f"{R}/tools/whisper.cpp/models/ggml-large-v3-turbo.bin"
ENC = ["-c:v", "h264_videotoolbox", "-b:v", "20M", "-r", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2"]
dur = lambda p: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

def onsets(path, step=.01):
    with wave.open(path) as f:
        sr = f.getframerate(); a = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
    w = int(sr * step); r = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + w] ** 2)) + 1e-9) for i in range(0, len(a) - w, w)])
    sp = r > np.percentile(r, 10) + 14
    return [i * step for i in range(1, len(sp)) if sp[i] and not sp[max(0, i - 8):i].any()]

# 1. cut: the pause around the raw hard cut (Joy to camera -> over-the-shoulder at 6.17)
SEGS = [(0, 5.95), (6.22, dur(SRC))]
fc, cat = [], ""
for k, (s, e) in enumerate(SEGS):
    fc.append(f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={e - s - .02:.3f}:d=0.02[a{k}]")
    cat += f"[v{k}][a{k}]"
fc.append(cat + f"concat=n={len(SEGS)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", *ENC, OUT], check=True)
total = dur(OUT); SHOT2 = SEGS[0][1]; SHOT3 = 39.4 - (SEGS[1][0] - SEGS[0][1])
print("cut ->", round(total, 3), "s; shots at", round(SHOT2, 2), round(SHOT3, 2))

# 2. word times on the final cut: an English pass (it also writes Joy's Korean well here) and a Korean pass as a fallback
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT, "-ac", "1", "-ar", "16000", f"{A}/fin.wav"], check=True)
norm = lambda s: re.sub(r"[^0-9a-z가-힣]", "", s.lower())
streams = []
for lang, secs in (("en", [(0, SHOT2), (SHOT2, SHOT3 - .7), (SHOT3 - 1.0, total)]), ("ko", [(0, SHOT2), (SHOT3 - 1.0, total)])):
    ws = []
    for i, (s0, e0) in enumerate(secs):
        f = f"{A}/sec_{lang}{i}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s0:.3f}", "-t", f"{e0 - s0:.3f}", "-i", f"{A}/fin.wav", f"{f}.wav"], check=True)
        subprocess.run([WH, "-m", MD, "-l", lang, "-ml", "1", "-sow", "-f", f"{f}.wav", "-ocsv", "-of", f], check=True, capture_output=True)
        ws += [(s0 + int(r[0]) / 1000, r[2].strip()) for r in list(csv.reader(open(f"{f}.csv")))[1:] if r[2].strip()]
    st = [(ch, t) for t, w in ws for ch in norm(w)]; streams.append(("".join(c for c, _ in st), st))
    open(f"{H}/words_final_{lang}.txt", "w").write(" ".join(f"{t:.2f}:{w}" for t, w in ws))
on = onsets(f"{A}/fin.wav")
def snap(t):
    c = [s for s in on if t - .3 <= s <= t + .08]
    return round(min(c, key=lambda s: abs(s - t)) if c else t - .05, 3)
def find(keys, after, ko=False):
    for text, st in (streams[::-1] if ko else streams):
        for key in keys.split("|"):
            k = 0
            while (k := text.find(norm(key), k)) >= 0:
                if st[k][1] >= after - .05: return snap(st[k][1])
                k += 1
    raise SystemExit(f"not heard after {after}: {keys}")

# 3. plan (Joy's script words; [..] mint keyword)
intro = [{"s": 0, "text": "원어민처럼 [자연스럽게]\n말하고 싶다면?"}, {"s": find("늘쓰던|늘", 1.5, True), "text": "늘 쓰던 영어 표현,\n[이렇게] 바꿔보세요!"}]
ITEMS = [("직원이 주문 실수로\n미안해한다면?", "잇츠 오케이", "It's okay.", "No worries!", "노 워리즈!", "직원이", "itsokay", "noworries"),
         ("오늘은 내가\n사고 싶다면?", "아일 페이", "I'll pay.", "It's on me!", "잇츠 온 미!", "오늘은", "illpay", "itsonme"),
         ("너무 배고플 땐?", "아임 베리 헝그리", "I'm very hungry.", "I'm starving!", "아임 스타빙!", "너무", "imveryhungry", "imstarving"),
         ("친구가 커피\n마시자고 한다면?", "예스", "Yes.", "Sounds good!", "사운즈 굿!", "친구가", "yes", "soundsgood"),
         ("음료를 더 권하는데\n거절하고 싶다면?", "노, 땡큐", "No, thank you.", "I'm alright, thanks!", "아임 올라잇, 땡크스!", "음료를", "nothankyou", "imalright")]
items, t = [], SHOT2
for q, ko_old, old, new, ko_new, kq, kl2, ka in ITEMS:
    s = find(kq, t); l2 = find(kl2, s)
    x = find("대신", l2 + .2)                                                            # Joy says 대신: the old phrase is struck through
    a = find(ka, x)
    items.append({"s": s, "l2": round(l2, 3), "x": round(x, 3), "a": round(a, 3), "q": q, "koOld": ko_old, "old": old, "new": new, "koNew": ko_new}); t = a + .3
extra = {"s": find("oh", t), "text": "Oh, and one more thing!", "l2": find("we", t + .5),
         "text2": "We have a new [intermediate bus],\nso check out the website.", "ko": "(중급 버스가 새로 생겼어요, 웹사이트에서 확인해 보세요!)"}
outro = [{"s": find("또한|오늘배운", extra["l2"] + 2, True), "text": "오늘 배운 표현,\n[이미지]로 받고 싶다면?"},
         {"s": find("댓글", extra["l2"] + 3, True), "text": "댓글에 [‘Cheers!’]\n남겨주세요!"}, {"s": find("안녕", extra["l2"] + 4, True), "text": "안녕! 👋"}]
for k, it in enumerate(items): it["e"] = round((items[k + 1]["s"] if k + 1 < 5 else extra["s"]) - .02, 3)
for cs, end in ((intro, items[0]["s"]), (outro, total)):
    for k, c in enumerate(cs): c["e"] = round((cs[k + 1]["s"] if k + 1 < len(cs) else end) - .02, 3)
extra["e"] = round(outro[0]["s"] - .02, 3)
plan = {"fps": 30, "duration": round(total, 3), "frames": int(np.ceil(total * 30)), "shot2": round(SHOT2, 3), "shot3": round(SHOT3, 3),
        "intro": intro, "items": items, "extra": extra, "outro": outro}
json.dump(plan, open(f"{R}/remotion/src/phrases27.json", "w"), ensure_ascii=False, indent=1)
for c in intro: print("intro", c["s"], c["e"])
for i in items: print("Q", i["s"], i["l2"], "A", i["a"], "e", i["e"], i["new"])
print("extra", extra["s"], extra["l2"], extra["e"])
for c in outro: print("outro", c["s"], c["e"], c["text"].replace("\n", " / "))
