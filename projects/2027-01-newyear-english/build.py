"""2027 새해영어 🐑 (Joy, 8 Dec 2026). Joy opens (0–9 s), Mark reads the beginner and intermediate 2027-goal scripts (9–37 s),
Joy closes with the comment CTA. Real footage, no background swap. Only the two pauses at the speaker changes are shortened, so
Mark's reading keeps its natural rhythm for listen-and-repeat. Word times come from Whisper on the FINAL cut, snapped to voice onsets.
Writes remotion/public/newyear27/main.mp4 and remotion/src/newyear27.json. Run (repo root): .venv/bin/python projects/2027-01-newyear-english/build.py"""
import csv, json, os, re, subprocess, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../.."; A = f"{H}/audio"; os.makedirs(A, exist_ok=True)
SRC = f"{R}/raw-footage/2027-newyear/main.mov"; OUTD = f"{R}/remotion/public/newyear27"; os.makedirs(OUTD, exist_ok=True); OUT = f"{OUTD}/main.mp4"
WH, MD = f"{R}/tools/whisper.cpp/build/bin/whisper-cli", f"{R}/tools/whisper.cpp/models/ggml-large-v3-turbo.bin"
ENC = ["-c:v", "h264_videotoolbox", "-b:v", "20M", "-r", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2"]
dur = lambda p: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

def voice(path, step=.01):
    with wave.open(path) as f:
        sr = f.getframerate(); a = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
    w = int(sr * step); r = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + w] ** 2)) + 1e-9) for i in range(0, len(a) - w, w)])
    sp = r > np.percentile(r, 10) + 14
    return [i * step for i in range(1, len(sp)) if sp[i] and not sp[max(0, i - 8):i].any()]   # onsets after >= 80 ms of quiet

# 1. cut: raw hard cuts at 9.50 (Joy -> Mark) and 37.43 (Mark -> Joy); voice gaps 8.98–9.84 and 37.02–37.98 shortened
SEGS = [(0, 9.18), (9.70, 37.22), (37.82, dur(SRC))]
fc, cat = [], ""
for k, (s, e) in enumerate(SEGS):
    fc.append(f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={e - s - .02:.3f}:d=0.02[a{k}]")
    cat += f"[v{k}][a{k}]"
fc.append(cat + f"concat=n={len(SEGS)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", *ENC, OUT], check=True)
total = dur(OUT); M0 = SEGS[0][1] - SEGS[0][0]; J2 = M0 + SEGS[1][1] - SEGS[1][0]
print("cut ->", round(total, 3), "s; Mark", round(M0, 2), "Joy2", round(J2, 2))

# 2. word times on the final cut, one Whisper pass per section in its language
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT, "-ac", "1", "-ar", "16000", f"{A}/fin.wav"], check=True)
words = []
for name, s, e, lang in [("j1", 0, M0, "ko"), ("mk", M0, J2, "en"), ("j2", J2, total, "ko")]:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-t", f"{e - s:.3f}", "-i", f"{A}/fin.wav", f"{A}/{name}.wav"], check=True)
    subprocess.run([WH, "-m", MD, "-l", lang, "-ml", "1", "-sow", "-f", f"{A}/{name}.wav", "-ocsv", "-of", f"{A}/{name}"], check=True, capture_output=True)
    for r in list(csv.reader(open(f"{A}/{name}.csv")))[1:]:
        tx = r[2].strip()
        if tx: words.append((s + int(r[0]) / 1000, tx))
open(f"{H}/words_final.txt", "w").write(" ".join(f"{t:.2f}:{w}" for t, w in words))
on = voice(f"{A}/fin.wav")
def snap(t):
    c = [s for s in on if t - .35 <= s <= t + .08]
    return min(c, key=lambda s: abs(s - t)) if c else t - .05
norm = lambda s: re.sub(r"[^0-9a-z가-힣]", "", s.lower())
stream = [(ch, t) for t, w in words for ch in norm(w)]; text = "".join(c for c, _ in stream); pos = 0
def find(keys):
    global pos
    for key in keys.split("|"):
        k = text.find(norm(key), pos)
        if k >= 0: pos = k + len(norm(key)); return round(snap(stream[k][1]), 3)
    raise SystemExit(f"not heard: {keys}\n{text}")

# 3. plan. Captions in Joy's script words; [..] yellow, {..} sky blue. Card sentences are Joy's script word for word (British 'practise').
caps = []
def cap(txt, k1, k2=None, **kw):
    c = {"s": find(k1), "text": txt, **kw}
    if k2: c["l2"] = find(k2)
    caps.append(c)
cap("잠깐 잠깐! ✋", "잠깐")
cap("2027년 [영어 목표],", "2027|이천")
cap("영국인 {마크}랑\n영어로 말해볼까요?", "영국인", "영어로")
cap("오늘은 [초급·중급] 버전으로\n준비했어요!", "오늘은", "준비", aside="(듣고 따라 말하며 영어 말하기를 연습해요!)")
cap("Let's start with the {beginner}\nand {intermediate} versions.", "let's", "and", en=True, who="Mark T 🇬🇧")
lv = []
def level(name, ko, label_key, sents):
    st = find(label_key); ss = []
    for en, k, key in sents: ss.append({"s": find(key), "en": en, "ko": k})
    lv.append({"s": st, "name": name, "ko": ko, "sents": ss})
level("Beginner", "초급", "beginner", [
    ("In 2027, I want to speak English.", "2027년에는 영어로 말하고 싶어요.", "in"),
    ("I will practise every day.", "매일 연습할 거예요.", "iwillpract"),
    ("I will make mistakes, but I will keep going.", "실수하더라도 계속할 거예요.", "iwillmake")])
level("Intermediate", "중급", "intermediate", [
    ("One of my goals for 2027 is to speak English with more confidence.", "2027년 목표 중 하나는 영어를 더 자신 있게 말하는 거예요.", "oneof"),
    ("I'll practise a little every day, even when I'm busy.", "바쁘더라도 매일 조금씩 연습할 거예요.", "illpract|ill"),
    ("I know mistakes are part of learning.", "실수도 배움의 일부라는 걸 알아요.", "iknow")])
cap("[고급 버전]도\n받아보고 싶다면", "고급", "받아", who="Joy T 🇰🇷")
cap("댓글에 [‘고급’]이라고\n남겨주세요 💬", "댓글", "남겨")
cap("{대본} 보내드릴게요!", "대본")
cap("그럼 안녕! 👋", "그럼|안녕")
for k, c in enumerate(caps): c["e"] = round((caps[k + 1]["s"] if k + 1 < len(caps) else total) - .02, 3)
caps[3]["e"] = round(M0 - .02, 3); caps[4]["e"] = round(lv[0]["s"] - .02, 3)
lv[0]["e"] = round(lv[1]["s"] - .02, 3); lv[1]["e"] = round(J2 - .02, 3)
caps[5]["s"] = max(caps[5]["s"], round(J2, 3)); caps[-1]["e"] = round(total, 3)
plan = {"fps": 30, "duration": round(total, 3), "frames": int(np.ceil(total * 30)), "mark": round(M0, 3), "joy2": round(J2, 3), "caps": caps, "levels": lv}
json.dump(plan, open(f"{R}/remotion/src/newyear27.json", "w"), ensure_ascii=False, indent=1)
print(text)
for c in caps: print(c["s"], c["e"], c.get("l2", ""), c["text"].replace("\n", " / "))
for l in lv: print(l["name"], l["s"], l["e"], [s["s"] for s in l["sents"]])
