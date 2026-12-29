"""'아쉽다~' reel (29 Dec 2026): tighten pauses. -> remotion/public/sh/base.mp4, renders/sh/voice.wav, remotion/src/data/thatsAShame.json  (add `data` to rewrite only the JSON)
captions.txt: source second|who (j Joy, k key phrase, f friend, m me, x none)|text|Korean reading|meaning"""
import json, subprocess, sys
RAW = "raw-footage/thats-a-shame.mp4"; FPS = 30; P = "projects/2026-12-thats-a-shame/"
K = [(.40, 2.96), (3.08, 5.13), (5.28, 7.28), (7.58, 11.0), (11.40, 14.82), (15.40, 17.12), (17.40, 20.48), (20.80, 24.66), (25.05, 29.12), (29.70, 32.24), (32.50, 35.64), (35.98, 40.12), (40.45, 43.56), (44.14, 46.30), (48.80, 51.90), (52.35, 55.16), (55.50, 59.12), (59.45, 62.76), (62.85, 65.0)]
K = [(round(a * FPS), round(b * FPS)) for a, b in K]; off = 0; M = []
for a, b in K: M.append([a / FPS, b / FPS, off / FPS]); off += b - a
def at(t):
    for a, b, o in M:
        if t < b: return round(o + max(0, t - a), 3)
    return off / FPS
C = [l.split("|") for l in open(P + "captions.txt", encoding="utf8").read().strip().split("\n")]
caps = [dict(s=at(float(s)), who=w, t=t.replace("/", "\n"), rd=r, ko=k) for s, w, t, r, k in C]
for c, n in zip(caps, caps[1:]): c["e"] = n["s"]
caps[-1]["e"] = off / FPS
json.dump(dict(frames=off, sec=[at(x) for x in (5.28, 15.40, 29.70, 44.14, 59.45)], word=[at(6.34), at(16.18), at(30.55)], rec=[at(x) for x in (48.9, 52.4, 55.55)], cuts=[m[2] for m in M], caps=caps), open("remotion/src/data/thatsAShame.json", "w"), ensure_ascii=False, indent=0)
if "data" not in sys.argv:
    fc = "".join(f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a/FPS}:{b/FPS},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={(b-a)/FPS-.03}:d=0.03[a{i}];" for i, (a, b) in enumerate(K))
    fc += "".join(f"[v{i}][a{i}]" for i in range(len(K))) + f"concat=n={len(K)}:v=1:a=1[v][a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", RAW, "-filter_complex", fc, "-map", "[v]", "-r", "30", "-c:v", "h264_videotoolbox", "-b:v", "30M", "-g", "30", "remotion/public/sh/base.mp4", "-map", "[a]", "-ar", "48000", "-ac", "1", "renders/sh/voice.wav"], check=True)
print(off, off / FPS)
