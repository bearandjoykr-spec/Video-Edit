# Beginner Day 4 (built 2 Jan 2027)
Joy opens, Mark leads, Mark-voice review at the end. 506.7 s. Same format as Day 3 (approved); the notes below up to "Day 4" come from Day 3.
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

## Day 4: what was new
- Mark holds his hand up beside the door and the masks take the door along for a few frames. `DOOR` in plate.py lists those frames (source frame numbers); only there, everything left of his head must be skin or blue shirt. Everywhere else the normal rule is cleaner. Find such frames with `scan3.py`, look at them one by one with `seq.py`.
- Joy's retouched files are used as sent (no colour change).
- `snap.py tsx W mark.srt joy.srt [write]` moves captions to the moment the voice starts and lists any word that differs. `endchk.py project W` finds words cut off at a join.
- **Joy's shoulders and sleeves.** A hand near her shoulder made the masks eat the grey wool. `wool` in plate.py finds the wool by its brightness against the wall behind it, `wedge` clears the thin strip of wall between hand and shoulder.
- **White flashes.** When a fast hand crossed her body, white outlines showed for one to three frames. `torso.py W` learns from built scenes where she is in over 99 % of the frames (`torso.npy`); there the picture is never see-through. Build her scenes once, run torso.py, build them again.
- **Before every export** run on each scene: `flash.py W scene out.jpg` (holes that last a frame or two; a waving hand is a false alarm), `teeth.py W scene` (speckled teeth), `scan3.py`, `pj.py`. Stills every few seconds do not show one-frame faults.
- Cheeks and jaw: `jawline()` smooths the face outline (the video's blocks made it saw-toothed), closes the white sliver between collar and jaw, and keeps the pale hair above the ears. Check with `jaw.py project workdir out.jpg frame:x:y ...` (source | matte | result, 4x). On Day 5 run `nochair.py` on every Mark scene afterwards.
- `torso.py` also writes `often.npy` (where Joy is in over 55 % of the frames): it keeps her shoulder edge when a fast hand passes.
- The Day 5 videos Joy confirmed on 2 Jan 2027 were exported before `jawline()`; the code is in their plate.py but has not been used for them.
- Exports stop when the laptop lid closes: start them with `caffeinate -ims` and ask Joy to keep it open.
