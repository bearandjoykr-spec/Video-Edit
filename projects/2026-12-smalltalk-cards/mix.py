"""Joy's voice + light SFX + Joy's lo-fi track (audio/lofi.mp3, 15 LU under the voice, ducked), -14 LUFS. Usage: .venv/bin/python projects/2026-12-smalltalk-cards/mix.py PICTURE OUT"""
import json, re, subprocess, sys
pic, out = sys.argv[1:3]; dur = 1063 / 30; K = "projects/2026-11-day34-bookguide/versions/main/audio/sfx_"
SEG = [[0, 2.88], [2.98, 9.18], [9.46, 13.8], [14.06, 14.8], [15.72, 26.1], [26.76, 32.52], [33.02, 35.5]]   # same table as SmallTalkCards.tsx: cut time -> real time
def real(c):
    acc = 0
    for a, b in SEG:
        if c < acc + b - a: return a + c - acc
        acc += b - a
    return SEG[-1][1]
S = [(1.76, "impact", -24), *[(x - .2, "whoosh", -23) for x in (2.88, 9.08, 14.2, 21.08, 26.9)], *[(x, "pop", -23) for x in (3.5, 4.5, 6.2, 6.62, 7.2, 11.6, 12.4, 14.7, 17.86, 18.95, 20.15, 27.1)],
     (16.25, "sparkle", -23), (25.0, "pop", -21), (25.7, "chime", -23), *[(27.4 + .14 * i, "pop", -28) for i in (1, 2, 3)], (30.45, "sparkle", -26)]
S = [(real(t), K + n + ".wav", g) for t, n, g in S] + [(real(29.05), "projects/2026-12-mom-english/audio/sfx_kakao.wav", -14)]
ins = ["-i", "remotion/public/stc/main.mp4"]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={dur},atrim=0:{dur}[v]"]; lab = ["[v]"]
for k, (t, f, g) in enumerate(S):
    ms = int(max(0, t) * 1000); ins += ["-i", f]; fc.append(f"[{k+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{k}]"); lab.append(f"[s{k}]")
lufs = lambda f: float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
MUS = "projects/2026-12-smalltalk-cards/audio/lofi.mp3"; gain = lufs("remotion/public/stc/main.mp4") - 15 - lufs(MUS); print("music gain", round(gain, 1))
ins += ["-i", MUS]; fc[0] = fc[0][:-3] + ",asplit[v][key]"
fc.append(f"[{len(S)+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{dur},volume={gain}dB,afade=t=in:d=0.3,afade=t=out:st={dur-1.6}:d=1.6[m0];[m0][key]sidechaincompress=threshold=0.05:ratio=2:attack=30:release=500[mus]"); lab.append("[mus]")
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=first,atrim=0:{dur}[mix]"); g = ";".join(fc)
m = subprocess.run(["ffmpeg", "-hide_banner", *ins, "-filter_complex", g + ";[mix]loudnorm=I=-14:TP=-2:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True)
j = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
sh = lambda x: re.sub(r"\[(\d+):a\]", lambda q: f"[{int(q.group(1)) + 1}:a]", x)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, *ins, "-filter_complex", sh(g) + f";[mix]{ln},aresample=48000[o]", "-map", "0:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(dur), out], check=True); print("mixed ->", out)
