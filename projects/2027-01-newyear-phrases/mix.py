"""Mix for 새해릴스 2 (표현 바꾸기): voice from the cut + a few light SFX (DAY 34 kit), -14 LUFS, no music (Joy adds her own).
Usage (repo root): .venv/bin/python projects/2027-01-newyear-phrases/mix.py PICTURE OUT"""
import json, re, subprocess, sys
pic, out = sys.argv[1:3]; p = json.load(open("remotion/src/phrases27.json")); it = p["items"]; dur = p["duration"]
# title sparkle, a pop on each of Mark's answers, the 중급 bus driving in and out, the sheet sliding in on the CTA, goodbye
S = [(.1, "sparkle", -16), *[(x["a"] + .05, "pop", -16) for x in it], (p["extra"]["s"], "whoosh", -18), (p["extra"]["l2"] - .3, "whoosh", -15), (p["extra"]["e"] - .75, "whoosh", -16), (p["shot3"] + .2, "whoosh", -17), (p["shot3"] + .6, "sparkle", -16), (p["outro"][-1]["s"], "pop", -18)]
ins = ["-i", "remotion/public/phrases27/main.mp4"]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={dur},atrim=0:{dur}[v]"]; lab = ["[v]"]
for k, (t, snd, g) in enumerate(S):
    ms = int(max(0, t) * 1000); ins += ["-i", f"projects/2026-11-day34-bookguide/versions/main/audio/sfx_{snd}.wav"]
    fc.append(f"[{k + 1}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{k}]"); lab.append(f"[s{k}]")
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=first,atrim=0:{dur}[mix]"); g = ";".join(fc)
m = subprocess.run(["ffmpeg", "-hide_banner", *ins, "-filter_complex", g + ";[mix]loudnorm=I=-14:TP=-2:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True)
j = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
shift = lambda s: re.sub(r"\[(\d+):a\]", lambda mm: f"[{int(mm.group(1)) + 1}:a]", s)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, *ins, "-filter_complex", shift(g) + f";[mix]{ln},aresample=48000[o]", "-map", "0:v", "-map", "[o]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(dur), out], check=True)
print("mixed ->", out)
