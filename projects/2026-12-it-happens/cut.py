"""'그럴 수도 있지' reel (28 Dec 2026): keep the spoken parts, tighten pauses. -> renders/ih/cut.mp4, voice.wav, remotion/src/data/itHappens.json
Usage (repo root): .venv/bin/python projects/2026-12-it-happens/cut.py"""
import json, subprocess
RAW = "raw-footage/it-happens.mp4"; FPS = 30
K = [(0, 5.92), (6.10, 7.80), (8.00, 11.58), (11.76, 13.72), (13.84, 17.50), (17.66, 22.60), (22.78, 24.64), (24.92, 28.80), (29.18, 31.12), (31.12, 40.36), (40.66, 42.42), (42.70, 45.16), (45.34, 49.26), (49.58, 51.30), (51.42, 57.03), (57.20, 60.16), (60.44, 67.54), (67.80, 71.46), (71.68, 74.05)]
K = [(round(a * FPS), round(b * FPS)) for a, b in K]
off = 0; M = []
for a, b in K: M.append([a / FPS, b / FPS, off / FPS]); off += b - a
def at(t):
    for a, b, o in M:
        if t < b: return round(o + max(0, t - a), 3)
    return off / FPS
C = [l.split("|") for l in open("projects/2026-12-it-happens/captions.txt", encoding="utf8").read().strip().split("\n")]
caps = [dict(s=at(float(s)), who=w, t=t.replace("/", "\n"), sub=u.replace("/", "\n")) for s, w, t, u in C]
for c, n in zip(caps, caps[1:]): c["e"] = n["s"]
caps[-1]["e"] = off / FPS
sec = [at(x) for x in (6.10, 29.18, 49.58, 67.80)]
json.dump(dict(frames=off, sec=sec, word=[at(6.88), at(30.08), at(50.46)], alt=at(22.85), cuts=[m[2] for m in M], caps=caps), open("remotion/src/data/itHappens.json", "w"), ensure_ascii=False, indent=0)
fc = "".join(f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a/FPS}:{b/FPS},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={(b-a)/FPS-.03}:d=0.03[a{i}];" for i, (a, b) in enumerate(K))
fc += "".join(f"[v{i}][a{i}]" for i in range(len(K))) + f"concat=n={len(K)}:v=1:a=1[v][a]"
import os, sys
if "data" not in sys.argv:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", RAW, "-filter_complex", fc, "-map", "[v]", "-r", "30", "-c:v", "h264_videotoolbox", "-b:v", "30M", "renders/ih/cut.mp4", "-map", "[a]", "-ar", "48000", "-ac", "1", "renders/ih/voice.wav"], check=True)
print(off, off / FPS, sec)
