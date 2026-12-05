"""Sound for the 성인 영유 promo (AdultPromo): no voice and no music (Joy adds her own in CapCut), only light SFX from the DAY 34 kit on
the cuts and pop-ins. Usage (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/mix_promo.py PICTURE OUT"""
import subprocess, sys
pic, out = sys.argv[1:3]
PR = {"hook": 0, "dm": 4.6, "show": 8.2, "teach": 11.4, "goal": 16.0, "day": 20.4, "prep": 24.6, "price": 28.8, "cta": 34.0}; dur = 39.5
S = [(.2, "sparkle", -12), (1.0, "pop", -15), (1.45, "pop", -15), (1.9, "pop", -15),
     (PR["dm"], "whoosh", -17), (PR["dm"] + .9, "chime", -15),
     (PR["show"], "whoosh", -17), (PR["show"] + .9, "sparkle", -13),
     (PR["teach"], "whoosh", -17), (PR["teach"] + .5, "pop", -13), (PR["teach"] + 2.0, "pop", -13),
     (PR["goal"], "whoosh", -17), (PR["goal"] + 1.6, "pop", -15), (PR["goal"] + 2.8, "pop", -15),
     (PR["day"], "whoosh", -17), (PR["day"] + 1.95, "pop", -14),
     (PR["prep"], "whoosh", -17), (PR["prep"] + 2.5, "sparkle", -13),
     (PR["price"], "whoosh", -17), (PR["price"] + .15, "pop", -13), (PR["price"] + 2.4, "whoosh", -15), *[(PR["price"] + 3.4 + i * .27, "pop", -19) for i in range(4)],
     (PR["cta"], "whoosh", -17), (PR["cta"] + .7, "chime", -13)]
ins, fc, lab = [], [f"anullsrc=r=48000:cl=stereo,atrim=0:{dur}[z]"], ["[z]"]
for k, (t, snd, g) in enumerate(S):
    ms = int(t * 1000); ins += ["-i", f"projects/2026-11-day34-bookguide/versions/main/audio/sfx_{snd}.wav"]
    fc.append(f"[{k + 1}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{k}]"); lab.append(f"[s{k}]")
fc.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0:duration=first,atrim=0:{dur},alimiter=limit=0.7[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, *ins, "-filter_complex", ";".join(fc).replace("[z]", "[z]", 1), "-map", "0:v", "-map", "[o]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(dur), out], check=True)
print("mixed ->", out)
