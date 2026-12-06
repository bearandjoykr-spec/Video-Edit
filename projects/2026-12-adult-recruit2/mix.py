"""Mix for 성인 영유 모집 2: Joy's voice (from the cut) + light SFX on the graphics (DAY 34 kit), -14 LUFS, no music (Joy adds her own),
as in the first 성인 영유 reel. Usage (repo root): .venv/bin/python projects/2026-12-adult-recruit2/mix.py PICTURE OUT"""
import json, re, subprocess, sys
pic, out = sys.argv[1:3]; p = json.load(open("remotion/src/adult2.json")); c = p["caps"]; dur = p["duration"]
S = [(.1, "sparkle", -14), (.5, "whoosh", -18), (c[1]["s"], "whoosh", -16), *[(c[1]["s"] + .5 + i * .35, "pop", -16) for i in range(5)],
     (c[2]["s"] + .25, "sparkle", -12), *[(c[k]["s"], "pop", -13) for k in (3, 4, 5, 6, 8)], (c[9]["s"], "whoosh", -14), (c[9]["s"] + .5, "chime", -13),
     (c[10]["s"], "pop", -13), (c[12]["s"], "pop", -12), (c[13]["s"], "whoosh", -16)]
ins = ["-i", "remotion/public/adult2/main.mp4"]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={dur},atrim=0:{dur}[v]"]; lab = ["[v]"]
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
