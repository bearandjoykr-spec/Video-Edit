"""Joy's voice + light SFX (no music: Joy adds her own), -14 LUFS. Usage: .venv/bin/python projects/2026-12-smalltalk-cards/mix.py PICTURE OUT"""
import json, re, subprocess, sys
pic, out = sys.argv[1:3]; dur = 32.7; K = "projects/2026-11-day34-bookguide/versions/main/audio/sfx_"
S = [(0.02, "pop", -20), (1.76, "impact", -20), *[(x - .3, "whoosh", -17) for x in (2.88, 9.08, 21.08, 26.9)], *[(x, "pop", -21) for x in (3.45, 4.42, 6.2, 6.62, 7.2, 7.95, 8.5, 11.6, 12.4, 14.7, 17.86, 18.95, 20.15, 27.1)],
     (14.1, "whoosh", -21), (16.25, "sparkle", -21), (25.0, "pop", -19), (25.7, "chime", -21), *[(27.4 + .14 * i, "pop", -27) for i in (1, 2, 3)], (30.45, "sparkle", -24)]
S = [(t, K + n + ".wav", g) for t, n, g in S] + [(29.05, "projects/2026-12-mom-english/audio/sfx_kakao.wav", -14)]
ins = ["-i", "remotion/public/stc/main.mp4"]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={dur},atrim=0:{dur}[v]"]; lab = ["[v]"]
for k, (t, f, g) in enumerate(S):
    ms = int(max(0, t) * 1000); ins += ["-i", f]; fc.append(f"[{k+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{k}]"); lab.append(f"[s{k}]")
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=first,atrim=0:{dur}[mix]"); g = ";".join(fc)
m = subprocess.run(["ffmpeg", "-hide_banner", *ins, "-filter_complex", g + ";[mix]loudnorm=I=-14:TP=-2:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True)
j = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
sh = lambda x: re.sub(r"\[(\d+):a\]", lambda q: f"[{int(q.group(1)) + 1}:a]", x)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, *ins, "-filter_complex", sh(g) + f";[mix]{ln},aresample=48000[o]", "-map", "0:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(dur), out], check=True); print("mixed ->", out)
