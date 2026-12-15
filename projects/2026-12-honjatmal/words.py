"""Word times on the final cut (per-section Whisper passes, -ml 1 -sow). Writes audio/words.json [[start, end, word], ...]."""
import csv, json, subprocess
P = "projects/2026-12-honjatmal"; W = ["tools/whisper.cpp/build/bin/whisper-cli", "-m", "tools/whisper.cpp/models/ggml-large-v3-turbo.bin", "-ml", "1", "-sow", "-ocsv"]
SECS = [(0, 24.4, "ko"), (24.4, 28.4, "en"), (28.4, 42.5, "ko"), (42.5, 44.8, "en"), (44.8, 58.0, "ko"), (58.0, 72.95, "ko")]
out = []
for i, (a, b, l) in enumerate(SECS):
    w = f"{P}/audio/sec{i}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{P}/audio/cut.wav", "-ss", str(a), "-to", str(b), "-ar", "16000", "-ac", "1", w], check=True)
    subprocess.run(W + ["-l", l, "-f", w, "-of", w[:-4]], check=True, capture_output=True)
    for r in csv.DictReader(open(w[:-4] + ".csv", encoding="utf-8", errors="replace")):
        t = r["text"].strip()
        if t and not t.startswith("["): out.append([round(a + int(r["start"]) / 1000, 2), round(a + int(r["end"]) / 1000, 2), t])
json.dump(out, open(f"{P}/audio/words.json", "w"), ensure_ascii=False)
print(" ".join(f"{s}:{t}" for s, e, t in out))
