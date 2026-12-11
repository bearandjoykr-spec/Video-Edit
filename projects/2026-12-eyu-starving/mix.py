"""Mix for the remade 'I'm starving!' reel: Mark's cleaned voice track (raw-footage/eyu-starving/voice.wav, from his hand-over), the owner's lo-fi
song ducked under the voices, our SFX on the card changes, the bus horn. -14 LUFS. Usage (repo root):
.venv/bin/python projects/2026-12-eyu-starving/mix.py PICTURE OUT"""
import json, re, subprocess, sys
pic, out = sys.argv[1:3]; EX_AT, EX_D = 49.35, 8.5; DUR = 61.0 + EX_D; P = "projects/2026-12-eyu-starving"; K = "projects/2026-11-day34-bookguide/versions/main/audio"
EV = [(.1, f"{K}/sfx_sparkle.wav", -16), (1.7, f"{K}/sfx_pop.wav", -15), (6.8, f"{K}/sfx_pop.wav", -16), (9.9, f"{K}/sfx_pop.wav", -16), (11.6, f"{K}/sfx_sparkle.wav", -15),
      (16.4, f"{K}/sfx_whoosh.wav", -17), (19.4, f"{K}/sfx_whoosh.wav", -17), (20.6, f"{K}/sfx_pop.wav", -16), (23.4, f"{K}/sfx_pop.wav", -16), (28.8, f"{K}/sfx_pop.wav", -16),
      (36.6, f"{K}/sfx_whoosh.wav", -16), (40.6, f"{K}/sfx_sparkle.wav", -15), (45.8, f"{K}/sfx_pop.wav", -16), (49.4, f"{K}/sfx_chime.wav", -16),
      (51.3, f"{K}/sfx_whoosh.wav", -15), (52.3, f"{P}/sfx_horn.wav", -10), (52.4, f"{K}/sfx_pop.wav", -15), (54.6, f"{K}/sfx_whoosh.wav", -16), (55.0, f"{K}/sfx_pop.wav", -16), (58.2, f"{K}/sfx_sparkle.wav", -15)]
EV = [(t + EX_D if t >= EX_AT else t, f, g) for t, f, g in EV] + [(EX_AT, f"{K}/sfx_whoosh.wav", -16)] + [(EX_AT + .5 + i * 1.6, f"{K}/sfx_pop.wav", -15) for i in range(4)]
ins = ["-i", "raw-footage/eyu-starving/voice.wav", "-i", "raw-footage/eyu-starving/lofi-track.mp3"]
fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[va][vb]", f"[va]atrim=0:{EX_AT}[v1]", f"[vb]atrim={EX_AT},asetpts=PTS-STARTPTS,adelay={int(EX_D*1000)}|{int(EX_D*1000)}[v2]",
      f"[v1][v2]concat=n=2:v=0:a=1,apad=whole_dur={DUR},atrim=0:{DUR},asplit=2[v][vk]",
      f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=-19dB,atrim=0:{DUR},afade=t=in:d=0.6,afade=t=out:st={DUR - 2.5}:d=2.5[m]",
      "[m][vk]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md]"]
lab = ["[v]", "[md]"]
for k, (t, f, g) in enumerate(EV):
    ins += ["-i", f]; ms = int(t * 1000)
    fc.append(f"[{k + 2}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{k}]"); lab.append(f"[s{k}]")
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=first,atrim=0:{DUR}[mix]"); g = ";".join(fc)
m = subprocess.run(["ffmpeg", "-hide_banner", *ins, "-filter_complex", g + ";[mix]loudnorm=I=-14:TP=-2:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True)
if "input_i" not in m.stderr: sys.exit(m.stderr[-1500:])
j = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
shift = lambda s: re.sub(r"\[(\d+):a\]", lambda mm: f"[{int(mm.group(1)) + 1}:a]", s)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, *ins, "-filter_complex", shift(g) + f";[mix]{ln},aresample=48000[o]", "-map", "0:v", "-map", "[o]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(DUR), out], check=True)
print("mixed ->", out)
