"""Mix for the 부모 버전 표현 reel: Joy's voice (audio_voice.wav, the final cut) + SFX + Joy's lo-fi bed (same track as 내 하루 영어), -14 LUFS.
Usage (repo root): .venv/bin/python projects/2026-12-parent-phrases/mix.py PICTURE OUT"""
import json, re, subprocess, sys, wave
import numpy as np
pic, out = sys.argv[1:3]; P = "projects/2026-12-parent-phrases"; K = "projects/2026-11-day34-bookguide/versions/main/audio"; DUR = 58.47
sr = 48000
def save(name, x):
    x = x / max(1e-9, np.abs(x).max()) * .8
    with wave.open(f"{P}/{name}", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype("<i2").tobytes())
tt = lambda d: np.arange(int(sr * d)) / sr
# "not quite" buzzer: two short buzzy blasts
b = tt(.16); bz = np.tanh(4 * np.sign(np.sin(2 * np.pi * 140 * b)) * .6 + np.sin(2 * np.pi * 280 * b)) * np.minimum(1, (0.16 - b) * 40)
save("sfx_buzz.wav", np.concatenate([bz, np.zeros(int(sr * .05)), bz]))
# level-up: quick rising arpeggio
n = lambda f, d=.075: np.sin(2 * np.pi * f * tt(d)) * np.exp(-tt(d) * 18) + .3 * np.sin(4 * np.pi * f * tt(d)) * np.exp(-tt(d) * 25)
save("sfx_levelup.wav", np.concatenate([n(784), n(988), n(1175), n(1568, .25)]))
# deflate for "right now I'm 귀찮아": sliding-down whistle
d = tt(.7); f = 700 * np.exp(-d * 2.2); save("sfx_deflate.wav", np.sin(2 * np.pi * np.cumsum(f) / sr) * np.minimum(1, (0.7 - d) * 6))
# key tap
k = tt(.04); save("sfx_tap.wav", np.random.default_rng(1).normal(0, 1, len(k)) * np.exp(-k * 160))
S = lambda x: f"{P}/{x}"
EV = [(0.05, f"{K}/sfx_sparkle.wav", -17), (2.5, f"{K}/sfx_pop.wav", -18), (5.18, f"{K}/sfx_pop.wav", -16), (9.62, f"{K}/sfx_whoosh.wav", -17),
      (9.64, f"{K}/sfx_pop.wav", -18), (14.04, S("sfx_levelup.wav"), -18), (15.6, f"{K}/sfx_pop.wav", -16), (20.0, f"{K}/sfx_sparkle.wav", -18),
      (22.0, S("sfx_levelup.wav"), -18), (24.06, f"{K}/sfx_pop.wav", -16), (28.05, f"{K}/sfx_pop.wav", -17), (28.51, f"{K}/sfx_pop.wav", -17),
      (29.02, f"{K}/sfx_pop.wav", -16), (33.5, S("sfx_levelup.wav"), -18), (35.8, f"{K}/sfx_whoosh.wav", -17), (41.54, S("sfx_buzz.wav"), -24),
      (44.22, f"{K}/sfx_chime.wav", -16), (52.33, f"{K}/sfx_whoosh.wav", -17), (54.5, f"{K}/sfx_sparkle.wav", -16), (57.71, f"{K}/sfx_sparkle.wav", -17)]
ins = ["-i", f"{P}/audio_voice.wav"]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={DUR},atrim=0:{DUR}[v]"]; lab = ["[v]"]
# music bed: low under Mark, up on the CTA, up again after "Bye"
MUS = "raw-footage/2026-12-mom-english/music.mp3"
vol = "if(lt(t,54.2),0.033,if(lt(t,54.6),0.033+(t-54.2)/0.4*0.03,if(lt(t,57.8),0.063,0.12)))"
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
