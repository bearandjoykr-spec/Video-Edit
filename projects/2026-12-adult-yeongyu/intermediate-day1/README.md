# Intermediate · Day 1 (filmed 29-30 Dec 2026)
Same pipeline, look and checks as `../beginner-day1-v2/README.md`; only the differences are here.
- `edl.py`: the cut. Left out: "Sorry for the sound effects", two false starts, one repeated line. Pauses: 3 s to repeat, 5 s to answer.
- `matte.py`: Mark's camera was framed further left than for Beginner Day 1, so WARP lines his room up first; plate.py's room, chair and door numbers then still fit.
- `plate.py`: no LEAD (both files are in sync, checked on m/b/p), no REPEAT; stretched pauses are blended so the slow motion stays smooth.
- `w.mp4` in the work folder = Mark's Beginner Day 1 recording ("Are you ready?" in the review).
- Cards and captions: `remotion/src/IntermediateDay1.tsx` + `intermediate-day1-layout.json`.
- `chairmap.py` (run in the work folder, before plate.py): learns the chair back's place and colours from the whole recording; plate.py's `seat()` uses it to remove the chair without touching hands or shirt.
- `mend.py`: puts the shirt back in seven short moments, taking it from an earlier plate (`plate_old`, made with commit 2485606).
- `mix.py` DELAY: both recordings have sound 1-2 frames ahead of the lips.
