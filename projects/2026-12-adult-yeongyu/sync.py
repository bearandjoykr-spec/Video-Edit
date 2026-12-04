"""Caption sync from the FINAL cut (Joy, 4 Dec: "싱크가 잘 안 맞아"). Whisper stamps on the original footage ran 0.5–1 s early, so
after build.py makes remotion/public/adult/main.mp4 this script transcribes that file itself (10 s chunks, word stamps), snaps each
caption's first word (and line 2's first word) to the onset of her voice in the same audio, and rewrites the caps and cues in
remotion/src/adult.json. Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/sync.py"""
import json, os, subprocess, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../.."; F = f"{H}/audio/fin"
os.makedirs(F, exist_ok=True)
WH, MD = f"{R}/tools/whisper.cpp/build/bin/whisper-cli", f"{R}/tools/whisper.cpp/models/ggml-large-v3-turbo.bin"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{R}/remotion/public/adult/main.mp4", "-ac", "1", "-ar", "16000", f"{F}/full.wav"], check=True)
plan = json.load(open(f"{R}/remotion/src/adult.json")); total = plan["duration"]
toks = []
for s in range(0, int(total) + 1, 10):
    off = max(0, s - 1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(off), "-t", "12", "-i", f"{F}/full.wav", f"{F}/c{s}.wav"], check=True)
    subprocess.run([WH, "-m", MD, "-l", "ko", "-nfa", "-dtw", "large.v3.turbo", "-ojf", "-of", f"{F}/c{s}", "-f", f"{F}/c{s}.wav"], check=True, capture_output=True)
    for seg in json.load(open(f"{F}/c{s}.json"))["transcription"]:
        for tk in seg.get("tokens", []):
            tx = tk["text"].strip(); t = off + tk["t_dtw"] / 100   # DTW token times: far closer to her voice than segment offsets
            if tx and not tx.startswith("[_") and (s <= t < s + 10 or (s == 0 and t < 10)): toks.append((t, tx))
toks.sort()
tail = max(0, total - 3)   # the last chunk sometimes drops "안녕": transcribe the last 3 s on their own
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(tail), "-i", f"{F}/full.wav", f"{F}/tail.wav"], check=True)
subprocess.run([WH, "-m", MD, "-l", "ko", "-nfa", "-dtw", "large.v3.turbo", "-ojf", "-of", f"{F}/tail", "-f", f"{F}/tail.wav"], check=True, capture_output=True)
if not any("안녕" in x for _, x in toks):
    toks += [(tail + tk["t_dtw"] / 100, tk["text"].strip()) for seg in json.load(open(f"{F}/tail.json"))["transcription"] for tk in seg.get("tokens", []) if "안녕" in tk["text"]]
stream = [(ch, t) for t, tx in toks for ch in tx if ch not in " .,?!'\"…"]
text = "".join(c for c, _ in stream)
open(f"{H}/words_final.txt", "w").write(" ".join(f"{t:.2f}:{w}" for t, w in toks))
# her voice in the final audio: 10 ms RMS, gaps under 80 ms bridged
with wave.open(f"{F}/full.wav") as f:
    sr = f.getframerate(); a = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
w = int(sr * .01); r = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + w] ** 2)) + 1e-9) for i in range(0, len(a) - w, w)])
sp = r > np.percentile(r, 10) + 14
runs, i = [], 0
while i < len(sp):
    if sp[i]:
        j = i
        while j < len(sp) and (sp[j] or sp[j:j + 8].any()): j += 1
        if j - i > 3: runs.append((i * .01, j * .01))
        i = j
    else: i += 1
def snap(t):   # the voice onset just around Whisper's stamp
    c = [s for s, _ in runs if t - .35 <= s <= t + .05]   # DTW marks a token slightly after it starts
    return min(c, key=lambda s: abs(s - t)) if c else t - .08
pos = 0
def find(key, skip=0, move=True):
    global pos
    k = text.find(key, pos)
    if k < 0: return None
    if move: pos = k + skip + 1
    return snap(stream[k + skip][1])
# (key in the transcript, chars to skip inside it, line-2 key) per caption, in order
K = [("성인", 0, None), ("새해", 0, "3년째"), ("How", 0, "I'm"), ("여행", 0, "번역기"), ("혹시", 0, "계신"), ("맞아요", 0, None), ("그래서", 0, None),
     ("어른이들을", 0, None), ("유영유", 1, "왜"), ("그야", 0, "영어만"), ("사실", 0, None), ("그래서", 0, "어른이들의"), ("필요", 0, None),
     ("틀려도", 0, None), ("열정", 0, None), ("교육", 0, None), ("그리고", 0, "여러분"), ("하루", 0, None), ("한명", 0, "일기는"),
     ("위에", 0, "댓글"), ("입학", 0, None), ("안녕", 0, None)]
caps = plan["caps"]; assert len(caps) == len(K)
for c, (key, skip, k2) in zip(caps, K):
    t = find(key, skip)
    if t is None:   # Whisper heard the words out of order: take her first voice onset after the last word it placed before this point
        prev = max([tt for tt, _ in toks if tt < (caps[caps.index(c) - 1]["s"] + 1.0)] + [0])
        t = next(s for s, _ in runs if s > max(prev, caps[caps.index(c) - 1]["s"]) + .3 and s - prev > .3)
        print("not heard in order:", key, "-> first voice onset", t)
    c["s"] = round(max(0, t - .04), 3); c.pop("l2", None)
    if k2:
        save = pos; t2 = find(k2, move=False); pos = save
        if t2: c["l2"] = round(t2 - .04, 3)
for k in range(len(caps)): caps[k]["e"] = round(caps[k + 1]["s"] - .02, 3) if k + 1 < len(caps) else total
q = plan["c"]; S = lambda k: caps[k]["s"]
end_q = max(e for s, e in runs if s < S(5) - .2)                       # end of "계신가요?" — the spin fills the pause up to "맞아요"
q.update({"check": [S(1), S(2), S(3)], "me": S(4), "spin": [round(end_q + .05, 3), round(S(5) - .02, 3)], "made": S(7), "seven": S(8), "clock": S(9),
          "day": S(11), "one": S(12), "mark": S(15), "joy": S(16), "coffee": S(17), "seats": S(18), "cta": S(19), "guide": S(20), "bye": S(21)})
pos = text.find("열정"); kp = find("킵"); q["keep"] = kp if kp else q["keep"]
json.dump(plan, open(f"{R}/remotion/src/adult.json", "w"), ensure_ascii=False, indent=1)
for k, c in enumerate(caps): print(k, c["s"], c.get("l2", ""), c["text"].replace("\n", " / "))
print(q)
