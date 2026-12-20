"""Mix for 성인 영유 1기 (clean & premium): Joy's voice + soft SFX on the graphics (DAY 34 kit, quiet), the bus horn, -14 LUFS.
No music (Joy adds her own on Instagram). Usage (repo root): .venv/bin/python projects/2026-12-adult-lux/mix.py PICTURE OUT"""
import json, re, subprocess, sys
pic, out = sys.argv[1:3]; p = json.load(open("remotion/src/lux.json")); C = {c["id"]: c for c in p["caps"]}; dur = p["duration"]
K = "projects/2026-11-day34-bookguide/versions/main/audio"
s = lambda i, d=0: C[i]["s"] + d
S = [(s("travel") - .1, f"{K}/sfx_whoosh.wav", -22), (s("joy"), f"{K}/sfx_pop.wav", -22), (s("mark"), f"{K}/sfx_pop.wav", -22),
     *[(s("one", i * .18), f"{K}/sfx_pop.wav", -24) for i in range(3)], (s("title", .2), f"{K}/sfx_chime.wav", -20),
     (s("30") - .1, f"{K}/sfx_whoosh.wav", -22), (s("lv1", .1), f"{K}/sfx_pop.wav", -21), (s("lv2", .1), f"{K}/sfx_pop.wav", -21),
     (s("goal", .1), f"{K}/sfx_sparkle.wav", -20), (s("date") - .1, f"{K}/sfx_whoosh.wav", -22), (s("bus", .2), f"{K}/sfx_whoosh.wav", -20),
     (s("bus", 1.2), "projects/2026-12-honjatmal/audio/sfx_horn.wav", -19), (s("see", .1), f"{K}/sfx_whoosh.wav", -22), (s("bye") - .1, f"{K}/sfx_chime.wav", -22)]
ins = ["-i", "remotion/public/lux/main.mp4"]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={dur},atrim=0:{dur}[v]"]; lab = ["[v]"]
for k, (t, f, g) in enumerate(S):
    ms = int(max(0, t) * 1000); ins += ["-i", f]
    fc.append(f"[{k + 1}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{k}]"); lab.append(f"[s{k}]")
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=first,atrim=0:{dur}[mix]"); g = ";".join(fc)
m = subprocess.run(["ffmpeg", "-hide_banner", *ins, "-filter_complex", g + ";[mix]loudnorm=I=-14:TP=-2:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True)
j = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
shift = lambda x: re.sub(r"\[(\d+):a\]", lambda mm: f"[{int(mm.group(1)) + 1}:a]", x)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, *ins, "-filter_complex", shift(g) + f";[mix]{ln},aresample=48000[o]", "-map", "0:v", "-map", "[o]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(dur), out], check=True)
print("mixed ->", out)
