"""Mix for the 혼잣말 reel: Joy's voice (audio/cut.wav from build.py) + SFX, -14 LUFS, no music (Joy adds her own).
Usage (repo root): .venv/bin/python projects/2026-12-honjatmal/mix.py PICTURE OUT"""
import json, re, subprocess, sys
import wave
import numpy as np
pic, out = sys.argv[1:3]; P = "projects/2026-12-honjatmal"; K = "projects/2026-11-day34-bookguide/versions/main/audio"; OFF = 4.0; DUR = 72.95 + OFF   # 4 s cold open (the imagine bubble) before everything
# alarm ring: two-tone digital beeps
sr = 48000; tt = np.arange(int(sr * .11)) / sr; beep = np.sin(2 * np.pi * 1760 * tt) * np.hanning(len(tt)); gap = np.zeros(int(sr * .07))
ring = np.concatenate([beep, gap, beep, gap, beep, gap, beep, np.zeros(int(sr * .3))] * 2) * .8   # louder, iPhone-ish (Joy: the alarm should ring)
with wave.open(f"{P}/audio/sfx_ring.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((ring * 32767).astype("<i2").tobytes())
# bus horn "빵빵" (Joy: the bus should beep): two short honks, a major-third chord with a little grit
ht = np.arange(int(sr * .2)) / sr; env = np.minimum(1, ht / .015) * np.minimum(1, (ht[-1] - ht) / .04)
honk = sum(np.tanh(2.5 * np.sin(2 * np.pi * f * ht)) for f in (330, 415)) / 2 * env
horn = np.concatenate([honk, np.zeros(int(sr * .09)), honk, np.zeros(int(sr * .2))]) * .7
with wave.open(f"{P}/audio/sfx_horn.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((horn * 32767).astype("<i2").tobytes())
EV = [(5.75, f"{K}/sfx_sparkle.wav", -16), (9.22, f"{K}/sfx_pop.wav", -15), (22.9, f"{K}/sfx_pop.wav", -17), (24.45, f"{K}/sfx_whoosh.wav", -16), (24.7, f"{K}/sfx_sparkle.wav", -17),
      (28.73, f"{K}/sfx_pop.wav", -15), (35.88, f"{K}/sfx_whoosh.wav", -17), (42.45, f"{P}/audio/sfx_ring.wav", -8), (36.3, f"{P}/audio/sfx_ring.wav", -15), (45.05, f"{K}/sfx_pop.wav", -15), (46.2, f"{K}/sfx_pop.wav", -17),
      (57.6, f"{K}/sfx_whoosh.wav", -16), (59.3, f"{K}/sfx_whoosh.wav", -17), (60.85, f"{K}/sfx_pop.wav", -14), (66.7, f"{K}/sfx_whoosh.wav", -17), (67.05, f"{P}/audio/sfx_horn.wav", -12), (72.08, f"{K}/sfx_sparkle.wav", -17)]
EV = [(t + OFF, f, g) for t, f, g in EV] + [(0.05, f"{K}/sfx_sparkle.wav", -17)]
ins = ["-i", f"{P}/audio/cut.wav"]; fc = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={DUR},atrim=0:{DUR}[v]"]; lab = ["[v]"]
for k, (t, f, g) in enumerate(EV):
    ins += ["-i", f]; ms = int(t * 1000)
    fc.append(f"[{k + 1}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{k}]"); lab.append(f"[s{k}]")
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=first,atrim=0:{DUR}[mix]"); g = ";".join(fc)
m = subprocess.run(["ffmpeg", "-hide_banner", *ins, "-filter_complex", g + ";[mix]loudnorm=I=-14:TP=-2:LRA=11:print_format=json[o]", "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True)
if "input_i" not in m.stderr: sys.exit(m.stderr[-1500:])
j = json.loads(re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", m.stderr)[-1])
ln = f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
shift = lambda s: re.sub(r"\[(\d+):a\]", lambda mm: f"[{int(mm.group(1)) + 1}:a]", s)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, *ins, "-filter_complex", shift(g) + f";[mix]{ln},aresample=48000[o]", "-map", "0:v", "-map", "[o]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(DUR), out], check=True)
print("mixed ->", out)
