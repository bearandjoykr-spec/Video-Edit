"""Sound for the 성인 영유 promo (AdultPromo): Joy's and Mark's own voices on the clips where they speak (Joy, 5 Dec: muted talking looked
out of sync), light SFX from the DAY 34 kit on cuts and pop-ins, no music (Joy adds her own in CapCut). Scene times: remotion/src/promo.json.
Usage (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/mix_promo.py PICTURE OUT"""
import json, re, subprocess, sys
pic, out = sys.argv[1:3]; P = json.load(open("remotion/src/promo.json")); dur = P["duration"]
at = lambda k: P[k][0] if isinstance(P[k], list) else P[k]
V = [(f"remotion/public/{f}", P["cta"][1] - P["ctaClip"] if k == "wave" else at(k)) for f, k in P["voice"]]
S = [(.2, "sparkle", -12), (1.0, "pop", -15), (1.45, "pop", -15), (1.9, "pop", -15),
     (at("dm"), "whoosh", -17), (at("dm") + .9, "chime", -15),
     (at("show"), "whoosh", -18), (at("show") + 1.8, "sparkle", -15),
     (at("teach"), "whoosh", -18), (at("teach") + .2, "pop", -16), (P["joyAt"] + .1, "pop", -16),
     (at("goal"), "whoosh", -17), (at("goal") + 1.6, "pop", -15), (at("goal") + 2.8, "pop", -15),
     (at("day"), "whoosh", -17), (at("day") + 1.95, "pop", -14),
     (at("prep"), "whoosh", -17), (at("prep") + 2.5, "sparkle", -13),
     (at("price"), "whoosh", -17), (at("price") + .15, "pop", -13), (at("price") + 2.4, "whoosh", -15), *[(at("price") + 3.4 + i * .27, "pop", -19) for i in range(4)],
     (at("cta"), "whoosh", -17), (at("cta") + .7, "chime", -13)]
ins, fc, lab = [], [], []
for k, (f, t) in enumerate(V):
    ms = int(t * 1000); ins += ["-i", f]
    fc.append(f"[{len(ins) // 2}:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.03,adelay={ms}|{ms}[v{k}]"); lab.append(f"[v{k}]")
for k, (t, snd, g) in enumerate(S):
    ms = int(t * 1000); ins += ["-i", f"projects/2026-11-day34-bookguide/versions/main/audio/sfx_{snd}.wav"]
    fc.append(f"[{len(ins) // 2}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{k}]"); lab.append(f"[s{k}]")
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0,apad=whole_dur={dur},atrim=0:{dur}[mix]"); g = ";".join(fc)
m = subprocess.run(["ffmpeg", "-hide_banner", "-f", "lavfi", "-i", "anullsrc", *ins, "-filter_complex", g + ";[mix]loudnorm=I=-14:TP=-2:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"],
                   capture_output=True, text=True)
j = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, *ins, "-filter_complex", g + f";[mix]{ln},aresample=48000[o]", "-map", "0:v", "-map", "[o]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(dur), out], check=True)
print("mixed ->", out)
