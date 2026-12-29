"""Voices + light SFX + Joy's lo-fi track 16 LU under, ducked, -14 LUFS. Usage: .venv/bin/python projects/2026-12-thats-a-shame/mix.py PICTURE OUT"""
import json, re, subprocess, sys
pic, out = sys.argv[1:3]; J = json.load(open("remotion/src/data/thatsAShame.json")); dur = J["frames"] / 30; K = "projects/2026-11-day34-bookguide/versions/main/audio/sfx_"
# Joy (29 Dec): the effect comes in the quiet gap just before each phrase, clearly audible
S = [(0.05, "sparkle", -26)] + [x for a, w in zip(J["sec"], J["word"]) for x in ((a + .02, "whoosh", -27), (w - .25, "chime", -20))] + [(c["s"] - .12, "pop", -22) for c in J["caps"] if c["who"] in "fm"] + [(J["sec"][3] + .02, "whoosh", -27)] + [(r - .2, "chime", -22) for r in J["rec"]] + [(J["sec"][4] + .05, "sparkle", -24)]
VO, MUS = "renders/sh/voice.wav", "projects/2026-12-smalltalk-cards/audio/lofi.mp3"
lufs = lambda f: float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
gain = lufs(VO) - 16 - lufs(MUS); F = "aformat=sample_rates=48000:channel_layouts=stereo"
ins = ["-i", pic, "-i", VO, "-i", MUS]; fc = [f"[1:a]{F},acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,apad=whole_dur={dur},asplit[v][key]", f"[2:a]{F},atrim=0:{dur},volume={gain}dB,afade=t=in:d=0.3,afade=t=out:st={dur-1.4}:d=1.4[m0];[m0][key]sidechaincompress=threshold=0.05:ratio=2:attack=30:release=500[mus]"]; lab = "[v][mus]"
for k, (t, n, g) in enumerate(S): ms = int(max(0, t) * 1000); ins += ["-i", f"{K}{n}.wav"]; fc.append(f"[{k+3}:a]{F},atrim=0:0.75,afade=t=out:st=0.05:d=0.7,volume={g}dB,adelay={ms}|{ms}[s{k}]"); lab += f"[s{k}]"
g = ";".join(fc) + f";{lab}amix=inputs={len(S)+2}:normalize=0:duration=first,atrim=0:{dur}[mix]"
m = subprocess.run(["ffmpeg", "-hide_banner", *ins, "-filter_complex", g + ";[mix]loudnorm=I=-14:TP=-2:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True); j = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", g + f";[mix]{ln},aresample=48000[o]", "-map", "0:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(dur), out], check=True); print("mixed ->", out)
