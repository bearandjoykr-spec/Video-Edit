"""'애매하다' reel, Mark (2 Jan 2027): tighten pauses -> remotion/src/data/tricky.json, renders/tr/voice.wav. `data` = JSON only.
captions.txt: source second | Korean | small English subtitle ('/' = no Korean, '-' = nothing)"""
import json, subprocess, sys
RAW, FPS, P = "raw-footage/joy-0102.mp4", 30, "projects/2027-01-tricky/"
K = [(round(a * FPS), round(b * FPS)) for a, b in [(.04, 4.22), (4.68, 7.72), (8.04, 12.44), (12.90, 17.40), (17.64, 23.98), (24.14, 29.50), (29.72, 33.13)]]
M, off = [], 0
for a, b in K: M.append((a / FPS, b / FPS, off / FPS)); off += b - a
def at(t):
    for a, b, o in M:
        if t < b: return round(o + max(0, t - a), 3)
    return off / FPS
if __name__ == "__main__":
    caps = [dict(s=at(float(s)), ko=k, en=e) for s, k, e in (l.split("|") for l in open(P + "captions.txt", encoding="utf8").read().strip().split("\n"))]
    for c, n in zip(caps, caps[1:] + [dict(s=off / FPS)]): c["e"] = n["s"]
    json.dump(dict(frames=off, sec=[at(x) for x in (4.68, 8.04, 12.90, 17.64, 24.14)], word=[at(x) for x in (10.88, 16.02, 22.34)], caps=caps), open("remotion/src/data/tricky.json", "w"), ensure_ascii=False, indent=0)
    if "data" not in sys.argv:
        fc = "".join(f"[0:a]atrim={a/FPS:.4f}:{b/FPS:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={(b-a)/FPS-.03:.4f}:d=0.03[a{i}];" for i, (a, b) in enumerate(K)) + "".join(f"[a{i}]" for i in range(len(K))) + f"concat=n={len(K)}:v=0:a=1[a]"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", RAW, "-filter_complex", fc, "-map", "[a]", "-ar", "48000", "-ac", "1", "renders/tr/voice.wav"], check=True)
    print(off, off / FPS)
