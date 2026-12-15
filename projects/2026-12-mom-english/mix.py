"""Mix for the 내 하루 영어 reel: Joy's voice (audio/voice.wav) + SFX, -14 LUFS, no music (Joy adds her own).
Usage (repo root): .venv/bin/python projects/2026-12-mom-english/mix.py PICTURE OUT"""
import json, re, subprocess, sys, wave
import numpy as np
pic, out = sys.argv[1:3]; P = "projects/2026-12-mom-english"; K = "projects/2026-11-day34-bookguide/versions/main/audio"; DUR = 78.6
# KakaoTalk-style arrival "ding": two quick bright notes
sr = 48000; tt = np.arange(int(sr * .09)) / sr
note = lambda f: np.sin(2 * np.pi * f * tt) * np.exp(-tt * 28)
ding = np.concatenate([note(1568), np.zeros(int(sr * .02)), note(2093), np.zeros(int(sr * .15))]) * .6
with wave.open(f"{P}/audio/sfx_kakao.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((ding * 32767).astype("<i2").tobytes())
EV = [(0.05, f"{K}/sfx_sparkle.wav", -17), (4.06, f"{K}/sfx_pop.wav", -16), (14.1, f"{K}/sfx_pop.wav", -16)]
EV += [(t, f"{K}/sfx_pop.wav", -18) for t in (18.5, 19.15, 19.8, 20.45, 21.1, 21.75)]          # kids' lines
EV += [(23.15, f"{K}/sfx_pop.wav", -16), (31.5, f"{K}/sfx_whoosh.wav", -18), (38.04, f"{K}/sfx_sparkle.wav", -16), (44.5, f"{K}/sfx_whoosh.wav", -16),
       (57.15, f"{K}/sfx_pop.wav", -15), (68.86, f"{K}/sfx_whoosh.wav", -16), (72.52, f"{K}/sfx_pop.wav", -15), (77.62, f"{K}/sfx_sparkle.wav", -17)]
EV += [(t, f"{P}/audio/sfx_kakao.wav", -10) for t in (60.2, 61.12, 62.58)]                       # Kakao bubbles
ins = ["-i", f"{P}/audio/voice.wav"]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={DUR},atrim=0:{DUR}[v]"]; lab = ["[v]"]
# music (Joy, 15 Dec: "Good Night" lo-fi by FASSounds, Pixabay licence). 80.7 bpm; its drop after the breakdown (70.57 s in the track) lands on the
# comment CTA (68.86 s), so the track starts 1.71 s in. Under her voice it sits ~16 LU below; from the CTA it comes up (~7 LU below), and louder after "안녕".
MUS = "raw-footage/2026-12-mom-english/music.mp3"; MOFF = 70.57 - 68.86
vol = "if(lt(t,68.6),0.033,if(lt(t,69.0),0.033+(t-68.6)/0.4*0.06,if(lt(t,77.9),0.093,0.14)))"   # Joy: louder again (+8 dB in all)
ins += ["-i", MUS]; fc.append(f"[1:a]atrim={MOFF}:{MOFF + DUR},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume='{vol}':eval=frame,afade=t=out:st={DUR - .8}:d=0.8[m]"); lab.append("[m]")
OFFS = 1
for k, (t, f, g) in enumerate(EV):
    ins += ["-i", f]; ms = int(t * 1000)
    fc.append(f"[{k + 1 + OFFS}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{k}]"); lab.append(f"[s{k}]")
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=first,atrim=0:{DUR}[mix]"); g = ";".join(fc)
m = subprocess.run(["ffmpeg", "-hide_banner", *ins, "-filter_complex", g + ";[mix]loudnorm=I=-14:TP=-2:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True)
if "input_i" not in m.stderr: sys.exit(m.stderr[-1500:])
j = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
shift = lambda s: re.sub(r"\[(\d+):a\]", lambda mm: f"[{int(mm.group(1)) + 1}:a]", s)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, *ins, "-filter_complex", shift(g) + f";[mix]{ln},aresample=48000[o]", "-map", "0:v", "-map", "[o]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(DUR), out], check=True)
print("mixed ->", out)
