"""Mark's voice + light SFX (no music: Joy adds her own), -14 LUFS. Usage: .venv/bin/python projects/2026-12-yeongyu-mark/mix.py PICTURE OUT"""
import json, re, subprocess, sys
pic, out = sys.argv[1:3]; J = json.load(open("remotion/src/data/yeongyuMark.json")); dur = J["frames"] / 30; C = J["caps"]; K = "projects/2026-11-day34-bookguide/versions/main/audio/sfx_"
S = [(.05, "sparkle", -22), (J["blocks"] - .5, "sparkle", -20)]
for i, c in enumerate(C):
    if i and c.get("chip") and c["chip"] != C[i - 1].get("chip"): S.append((max(0, c["s"] - .08), "pop", -19))
    if bool(c.get("shots")) != bool(C[i - 1].get("shots")) and i: S.append((c["s"] - .1, "whoosh", -21))
    if "영유\"" in c["t"]: S.append((c["l2"] - .25, "chime", -20))
    if "12명" in c["t"]: S.append((c["l2"] - .15, "chime", -21))
F = "aformat=sample_rates=48000:channel_layouts=stereo"; ins = ["-i", pic, "-i", "remotion/public/ym/main.mp4"]; fc = ["[1:a]asplit=3[a0][a1][a2]"] + [f"[a{i}]atrim={a/30}:{(a+n)/30},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={n/30-.03}:d=0.03[b{i}]" for i, (_, a, n) in enumerate(J["src"])] + [f"[b0][b1][b2]concat=n=3:v=0:a=1,{F},highpass=f=75,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120:makeup=1.4,apad=whole_dur={dur}[v]"]; lab = "[v]"
for k, (t, n, g) in enumerate(S): ms = int(max(0, t) * 1000); ins += ["-i", f"{K}{n}.wav"]; fc.append(f"[{k+2}:a]{F},atrim=0:0.8,afade=t=out:st=0.05:d=0.75,volume={g}dB,adelay={ms}|{ms}[s{k}]"); lab += f"[s{k}]"
g = ";".join(fc) + f";{lab}amix=inputs={len(S)+1}:normalize=0:duration=first,atrim=0:{dur}[mix]"
m = subprocess.run(["ffmpeg", "-hide_banner", *ins, "-filter_complex", g + ";[mix]loudnorm=I=-14:TP=-2:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True); m.returncode and sys.exit(m.stderr[-900:]); j = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", g + f";[mix]{ln},aresample=48000[o]", "-map", "0:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(dur), out], check=True); print("mixed ->", out)
