"""Joy's small-talk lead-magnet reel (23 Dec 2026): jump cuts. raw-footage/smalltalk-hook.mp4 -> remotion/public/stc/main.mp4 + cuts.json"""
import json, subprocess
SRC, OUT = "raw-footage/smalltalk-hook.mp4", "remotion/public/stc/main.mp4"
# speech blocks in source seconds (pauses over 0.4 s tightened; the wave is kept)
SEG = [(0, 2.88), (2.98, 9.18), (9.46, 13.80), (14.06, 14.80), (15.72, 26.10), (26.76, 32.52), (33.02, 35.42)]
fc = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={b-a-.02:.3f}:d=0.02[a{k}];" for k, (a, b) in enumerate(SEG))
fc += "".join(f"[v{k}][a{k}]" for k in range(len(SEG))) + f"concat=n={len(SEG)}:v=1:a=1[v][a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "h264_videotoolbox", "-b:v", "20M", "-r", "30", "-pix_fmt", "yuv420p", "-g", "15", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", OUT], check=True)
cuts, acc = [], 0
for a, b in SEG[:-1]: acc += b - a; cuts.append(round(acc, 3))
json.dump({"seg": SEG, "cuts": cuts, "dur": round(acc + SEG[-1][1] - SEG[-1][0], 3)}, open("projects/2026-12-smalltalk-cards/cuts.json", "w")); print(cuts)
