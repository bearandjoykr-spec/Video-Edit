"""Mix for 따라 말하기 Part 1 / Part 2: Mark's clean voice (rendered by RudeRepeat from voice_clean.wav) + soft SFX + Joy's lo-fi track (louder, as on
the main reel). Uses the SFX mix.py wrote. Usage (repo root): .venv/bin/python projects/2026-12-rude-phrases/mix_rep.py PICTURE OUT [PART]"""
import json, re, subprocess, sys
pic, out = sys.argv[1:3]; part = int(sys.argv[3]) if len(sys.argv) > 3 else 1; P = "projects/2026-12-rude-phrases"; K = "projects/2026-11-day34-bookguide/versions/main/audio"
rep = json.load(open(f"remotion/src/rude_rep{'' if part == 1 else part}.json")); DUR = rep["end"]; S = lambda x: f"{P}/{x}"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-vn", "-ac", "2", "-ar", "48000", S(f"rep{part}_voice.wav")], check=True)
EV = [(h, f"{K}/sfx_pop.wav", -19) for h in ((0.0, 1.88, 2.62) if part == 1 else (1.1, 1.85, 2.6))]   # hook stamps
for x in rep["items"]:
    t = x["start"]
    if x["kind"] == "title": EV.append((t, f"{K}/sfx_sparkle.wav", -18))
    if x["kind"] == "rude": EV += [(t, S("sfx_buzz.wav"), -25), (t + .02, S("sfx_chalk.wav"), -26)]
    if x["kind"] == "say": EV.append((t + .02, f"{K}/sfx_chime.wav", -21))
    if x["kind"] == "again": EV.append((t, f"{K}/sfx_pop.wav", -22))
    if x["kind"] == "turn": EV.append((t, S("sfx_levelup.wav"), -24))
    if x["kind"] == "outro": EV += [(t, f"{K}/sfx_pop.wav", -18), (t + 2.2, f"{K}/sfx_sparkle.wav", -18)]
o = next(x for x in rep["items"] if x["kind"] == "outro")["start"]
ins = ["-i", S(f"rep{part}_voice.wav")]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={DUR},atrim=0:{DUR}[v]"]; lab = ["[v]"]
# music: same level as the main reel under Mark (Joy wanted it louder), a touch up while viewers speak, up at the end
turns = "+".join(f"between(t,{x['start'] + .2:.2f},{x['start'] + x['dur'] - .2:.2f})" for x in rep["items"] if x["kind"] == "turn")
vol = f"if(gte(t,{o + 5.0:.2f}),0.17,if(gte(t,{o:.2f}),0.1,0.075))"   # no Your-turn pauses any more (Joy)
ins += ["-i", "raw-footage/2026-12-rude-phrases/music.mp3"]
fc.append(f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume='{vol}':eval=frame,afade=t=out:st={DUR - .6}:d=0.6[m]"); lab.append("[m]")
for i, (t, f, g) in enumerate(EV):
    ins += ["-i", f]; ms = int(t * 1000)
    fc.append(f"[{i + 2}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{i}]"); lab.append(f"[s{i}]")
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=first,atrim=0:{DUR}[mix]"); g = ";".join(fc)
m = subprocess.run(["ffmpeg", "-hide_banner", *ins, "-filter_complex", g + ";[mix]loudnorm=I=-14:TP=-2:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True)
if "input_i" not in m.stderr: sys.exit(m.stderr[-1500:])
j = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
shift = lambda s: re.sub(r"\[(\d+):a\]", lambda mm: f"[{int(mm.group(1)) + 1}:a]", s)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, *ins, "-filter_complex", shift(g) + f";[mix]{ln},aresample=48000[o]", "-map", "0:v", "-map", "[o]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(DUR), out], check=True)
print("mixed ->", out)
