# Beginner Day 5 (built 2 Jan 2027)
Joy opens, Mark leads, Mark-voice review at the end. 456.7 s. Same format as Day 3 (approved); the notes below up to "Day 5" come from Day 3.
Workdir needs `a.mp4` (Joy) and `b.mp4` (Mark; one file for both levels: Beginner 0-250 s, Intermediate 250-553 s). `edl.py` → `matte.py` (Joy) → `cutout.sh` (Apple Vision, both; run it alone, never beside matte.py: they share the neural engine) → `room.py` (inside the workdir) → `plate.py workdir wall` → `plate.py workdir <scene>` → `plate.py workdir join` → `mix.py` → Remotion `BeginnerDay3` → mux.
- Mark: `mark()` unmixes every edge from the known empty room, with his nearest dark colour or nearest skin colour. Works best with a dark plain shirt and a light wall that stays still. The cream armchair over his shoulders and the door handle are removed there too.
- Joy: her pale blue knit is close to the grey wall, so Apple's masks decide on the knit and the fine matte on hair and fingers.
- Sound offsets: DELAY in mix.py, measured with `../beginner-day1-v2/lipcheck.py`.

## Checks before export (both levels)
- `scan3.py` : every frame of a scene, flicker and black marks, with a sheet to look at.
- `left.py b3|i3 <scene>` : room left over at the side (a piece of door was once taken for a person; plate.py now drops any loose piece with no skin in it). Three-frame hits are the soft cuts.
- `stills.js` : one picture before every caption or card change, looked at before the one export.
- `sc3.sh` builds one scene, `chain.sh` joins, mixes, renders and checks.

## Look (Joy, 1 Jan 2027)
Mark keeps the natural colour of the footage: no brightening grade, no sharpening. `grade()` only greys the colour blotches in the black shirt.
Always check Joy's shoulder and white cuff beside a raised hand (the "hello" at the start, the thumbs up).

## Pauses (Joy, 1 Jan 2027)
- Never splice a different moment into a pause. The original plays forward once and slows to a stop (`p(a, b, seconds)` in edl.py); never backwards. If there is little footage, shorten the pause (2.6 s).
- The footage Joy sends is already trimmed, so a pause can hide a cut. Keep `a`-`b` inside one unbroken moment and stop before the mouth opens for the next word.
- After a change to edl.py, look for `SHORT` in the scene log: it means the cut-out does not cover the new range.

## Day 5: what was new
- Mark's file is full range: matte.py converts it to TV range first.
- Tweed jacket on a yellow wall: the shoulder line follows Apple's mask (`jk` in plate.py). Pink knit: judged by blue against green. The light strip of wall under Joy's hand is taken out by `grey`.
- The review is a rehearsal: repeat, say it first, talk without hints, then the student's own show with a timer (45 s Beginner, 60 s Intermediate).
- Check captions and word endings with beginner-day4/snap.py and endchk.py.
- The bump on Mark's shoulder is the back of his chair: `chair` removes it, `calm` takes the middle mask of seven frames so the shoulder never jumps. `shoulder.py W scene` lists frames where the shoulder turns pale.
- The edge of Joy's pink knit is drawn by its own colour (`edge` in plate.py). `torso.npy`: see Day 4.
