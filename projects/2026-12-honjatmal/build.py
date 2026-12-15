"""혼잣말 3가지 reel (Joy, 12 Dec 2026): cut Joy's main take, freeze on her finger-up for the 'imagine' bubble (think.mov audio),
insert alarm2.mov ('Oh, time to eat!') after the alarm part. Writes remotion/public/honjat/{main.mp4,think.mp4,alarm1.mp4}
and projects/2026-12-honjatmal/audio/cut.wav. Run from the repo root: .venv/bin/python projects/2026-12-honjatmal/build.py"""
import json, subprocess
R = "raw-footage/2026-12-honjatmal"; P = "projects/2026-12-honjatmal"; O = "remotion/public/honjat"
subprocess.run(["mkdir", "-p", O])
A, FRZ, THINK = (0, 24.4), 25.0, 4.0          # main up to just after '예를 들면'; freeze frame; think clip length
B, ALARM2, C = (26.5, 40.6), 2.30, (40.75, 68.9)
V = "scale=1080:1920,fps=30,format=yuv420p,setsar=1"
HOOK = THINK   # Joy, 12 Dec: the imagine moment also opens the reel as the hook (freeze + think audio)
fc = [f"[0:v]trim=start={FRZ}:duration=0.034,setpts=PTS-STARTPTS,{V},loop=loop={int(HOOK*30)-1}:size=1:start=0,setpts=N/30/TB[vh]",
      f"[1:a]atrim=0:{HOOK},asetpts=PTS-STARTPTS,apad=whole_dur={HOOK}[ah]",
      f"[0:v]trim={A[0]}:{A[1]},setpts=PTS-STARTPTS,{V}[v0]",
      f"[0:v]trim=start={FRZ}:duration=0.034,setpts=PTS-STARTPTS,{V},loop=loop={int(THINK*30)-1}:size=1:start=0,setpts=N/30/TB[v1]",
      f"[1:a]atrim=0:{THINK},asetpts=PTS-STARTPTS,apad=whole_dur={THINK}[a1b]",
      f"[0:v]trim={B[0]}:{B[1]},setpts=PTS-STARTPTS,{V}[v2]",
      f"[2:v]trim=0:{ALARM2},setpts=PTS-STARTPTS,{V}[v3]",
      f"[0:v]trim={C[0]}:{C[1]},setpts=PTS-STARTPTS,{V}[v4]",
      f"[0:a]atrim={A[0]}:{A[1]},asetpts=PTS-STARTPTS[a0]",
      f"[0:a]atrim={B[0]}:{B[1]},asetpts=PTS-STARTPTS[a2]", f"[2:a]atrim=0:{ALARM2},asetpts=PTS-STARTPTS,apad=whole_dur={ALARM2}[a3]",
      f"[0:a]atrim={C[0]}:{C[1]},asetpts=PTS-STARTPTS[a4]",
      "[vh][ah][v0][a0][v1][a1b][v2][a2][v3][a3][v4][a4]concat=n=6:v=1:a=1[v][a]"]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{R}/main.mov", "-i", f"{R}/think.mov", "-i", f"{R}/alarm2.mov", "-filter_complex", ";".join(fc),
                "-map", "[v]", "-c:v", "h264_videotoolbox", "-b:v", "20M", "-an", f"{O}/main.mp4", "-map", "[a]", "-ac", "1", "-ar", "48000", f"{P}/audio/cut.wav"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{R}/think.mov", "-an", "-vf", V, "-c:v", "h264_videotoolbox", "-b:v", "12M", f"{O}/think.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{R}/alarm1.mov", "-an", "-vf", "fps=30,format=yuv420p", "-c:v", "h264_videotoolbox", "-b:v", "12M", f"{O}/alarm1.mp4"], check=True)
t1 = HOOK + A[1] - A[0]; t2 = t1 + THINK; t3 = t2 + B[1] - B[0]; t4 = t3 + ALARM2; end = t4 + C[1] - C[0]
seg = {"hook": HOOK, "think": [t1, t2], "alarm2": [t3, t4], "end": end, "map": [[A[0], HOOK], [B[0], t2], [C[0], t4]]}
json.dump(seg, open(f"{P}/segments.json", "w"), indent=1); print(seg)
