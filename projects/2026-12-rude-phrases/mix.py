"""Mix for the Rude English Phrases reel: Mark's voice + chalk / buzzer / chime SFX + the 영유 bus (engine, horn) + Joy's lo-fi track
(sub_clair "lofi hip hop", Pixabay), louder than before (Joy, 19 Dec: yesterday's music was too quiet). -14 LUFS.
Usage (repo root): .venv/bin/python projects/2026-12-rude-phrases/mix.py PICTURE OUT"""
import json, re, subprocess, sys, wave
import numpy as np
pic, out = sys.argv[1:3]; P = "projects/2026-12-rude-phrases"; K = "projects/2026-11-day34-bookguide/versions/main/audio"; DUR = json.load(open(f"projects/2026-12-rude-phrases/segments.json"))["end"]
sr = 48000
def save(name, x):
    x = x / max(1e-9, np.abs(x).max()) * .8
    with wave.open(f"{P}/{name}", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype("<i2").tobytes())
tt = lambda d: np.arange(int(sr * d)) / sr
# "not quite" buzzer: two short buzzy blasts
b = tt(.22); bz = (np.sin(2 * np.pi * 330 * b) + .3 * np.sin(2 * np.pi * 660 * b)) * np.exp(-b * 9) * np.minimum(1, b * 200)
save("sfx_buzz.wav", np.concatenate([bz, np.sin(2 * np.pi * 262 * tt(.26)) * np.exp(-tt(.26) * 8)]))   # soft "uh-oh" boop
# level-up: quick rising arpeggio
n = lambda f, d=.075: np.sin(2 * np.pi * f * tt(d)) * np.exp(-tt(d) * 18) + .3 * np.sin(4 * np.pi * f * tt(d)) * np.exp(-tt(d) * 25)
save("sfx_levelup.wav", np.concatenate([n(784), n(988), n(1175), n(1568, .25)]))
# deflate for "right now I'm 귀찮아": sliding-down whistle
d = tt(.7); f = 700 * np.exp(-d * 2.2); save("sfx_deflate.wav", np.sin(2 * np.pi * np.cumsum(f) / sr) * np.minimum(1, (0.7 - d) * 6))
# key tap
k = tt(.04); save("sfx_tap.wav", np.random.default_rng(1).normal(0, 1, len(k)) * np.exp(-k * 160))
# chalk scribble: scratchy band-limited noise
c = tt(.35); rng = np.random.default_rng(2); nz = rng.normal(0, 1, len(c)); nz = np.convolve(nz, np.ones(3) / 3, 'same') - np.convolve(nz, np.ones(25) / 25, 'same')
save("sfx_chalk.wav", nz * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 11 * c))) * np.minimum(1, (0.35 - c) * 12))
# bus engine: low diesel rumble with a little rattle
e = tt(9.0); eng = np.sin(2 * np.pi * 42 * e) + .6 * np.sin(2 * np.pi * 84 * e + np.sin(2 * np.pi * 7 * e)) + .25 * rng.normal(0, 1, len(e)) * (0.5 + 0.5 * np.sin(2 * np.pi * 21 * e))
save("sfx_engine.wav", eng * np.minimum(1, e / .6) * np.minimum(1, (9.0 - e) / .8))
S = lambda x: f"{P}/{x}"
seg = json.load(open(f"{P}/segments.json")); B = seg["beat"]; SY = seg["say"]
EV = [(0.0, f"{K}/sfx_pop.wav", -19), (1.88, f"{K}/sfx_pop.wav", -19), (2.62, f"{K}/sfx_pop.wav", -19), (3.05, S("sfx_deflate.wav"), -24),
      (4.03, f"{K}/sfx_pop.wav", -18), (16.45, f"{K}/sfx_sparkle.wav", -17), (seg["outro"]["0"], f"{K}/sfx_pop.wav", -18)]
for i in range(10):
    EV += [(B[str(i)], S("sfx_buzz.wav"), -25), (B[str(i)] + .02, S("sfx_chalk.wav"), -26), (max(SY[str(i)], B[str(i)] + .7) + .02, f"{K}/sfx_chime.wav", -20)]
O = seg['outro']['0'] - 51.57   # outro times were set on the first cut
EV += [(O + 56.7, S("sfx_engine.wav"), -17), (O + 57.55, "projects/2026-12-honjatmal/audio/sfx_horn.wav", -11), (O + 57.3, f"{K}/sfx_pop.wav", -16),
       (O + 60.66, f"{K}/sfx_pop.wav", -17), (O + 65.5, "projects/2026-12-honjatmal/audio/sfx_horn.wav", -12), (O + 65.6, f"{K}/sfx_whoosh.wav", -15)]
ins = ["-i", f"{P}/audio_voice_clean.wav"]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={DUR},atrim=0:{DUR}[v]"]; lab = ["[v]"]
# music bed: low under Mark, up on the CTA, up again after "Bye"
MUS = "raw-footage/2026-12-rude-phrases/music.mp3"
q = O + 56.4; vol = f"if(lt(t,{q:.2f}),0.075,if(lt(t,{q + .4:.2f}),0.075+(t-{q:.2f})/0.4*0.035,if(lt(t,{q + 9.1:.2f}),0.11,0.17)))"   # ~7 dB louder than the last reels
ins += ["-i", MUS]; fc.append(f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume='{vol}':eval=frame,afade=t=out:st={DUR - .6}:d=0.6[m]"); lab.append("[m]")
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
