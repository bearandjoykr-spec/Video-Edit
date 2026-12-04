"""Mix for the 2027 adult-영유 ad: Joy's voice (from the cut video) + light SFX on the graphics (DAY 34 kit: stamp thud, pen-tick pops,
sparkle on 어른이 영유, whoosh, chime on KEEP GOING and the guide), -14 LUFS, no music (Joy adds her own).
Usage (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/mix.py PICTURE OUT"""
import json, re, subprocess, sys
pic, out = sys.argv[1:3]; p = json.load(open("remotion/src/adult.json")); C = p["c"]; dur = p["duration"]
caps = p["caps"]
S = [(.1, "sparkle", -14), *[(c, "pop", -13) for c in C["check"]], (caps[4]["s"], "whoosh", -17), (C["made"] + .1, "sparkle", -12), (caps[8]["s"], "whoosh", -18),
     (caps[10]["s"], "whoosh", -17), (caps[12]["s"], "pop", -13), (C["keep"] - .2, "chime", -12), (C["mark"], "pop", -13), (C["joy"], "pop", -13),
     (C["seats"], "pop", -13), (C["now"], "chime", -13), (C["cta"], "pop", -12), (C["guide"], "chime", -14)]   # pops on chips, whoosh on pull-backs, chime on push-ins
ins = ["-i", "remotion/public/adult/main.mp4"]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={dur},atrim=0:{dur}[v]"]; lab = ["[v]"]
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
