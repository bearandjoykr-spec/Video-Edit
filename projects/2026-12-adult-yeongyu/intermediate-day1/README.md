# Intermediate · Day 1 (filmed 29-30 Dec 2026)
Same pipeline, look and checks as `../beginner-day1-v2/README.md`; only the differences are here.
- `edl.py`: the cut. Left out: "Sorry for the sound effects", two false starts, one repeated line. Pauses: 3 s to repeat, 5 s to answer.
- `matte.py`: Mark's camera was framed further left than for Beginner Day 1, so WARP lines his room up first; plate.py's room, chair and door numbers then still fit.
- `cutout.sh` + `person.swift`: Mark is cut out with Apple Vision (after matte.py, before plate.py). Use this for every new Mark recording; the older matte was too coarse at sleeves and wrists.
- `plate.py`: no LEAD (both files are in sync, checked on m/b/p); stretched pauses are blended. `person()` = both Vision masks together, `hair()` = hair and neck gaps by wall colour, `arm()` = the open cuff at 5:51. Frame numbers in REPEAT, MUG, TEA, CHAIR, ARM, NECK belong to this recording only.
- `w.mp4` in the work folder = Mark's Beginner Day 1 recording ("Are you ready?" in the review).
- Cards and captions: `remotion/src/IntermediateDay1.tsx` + `intermediate-day1-layout.json`.
- `mix.py` DELAY: both recordings have sound 1-2 frames ahead of the lips.
- Mug sticker (3:38): `Mug` in the tsx follows his real mug; its soft boing is in `mix.py`.
- `chairmap.py`, `mend.py`: from the first version, no longer used.
- Approved by Joy, 31 Dec 2026.
