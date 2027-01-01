# Intermediate Day 4 (built 2 Jan 2027)
Joy opens, Mark leads, Mark-voice review at the end. 597.7 s. Same format as Day 3 (approved); the notes below up to "Day 4" come from Day 3.
Workdir needs `a.mp4` (Joy) and `b.mp4` (Mark; one file for both levels: Beginner 0-250 s, Intermediate 250-553 s). `edl.py` → `matte.py` (Joy) → `cutout.sh` (Apple Vision, both; run it alone, never beside matte.py: they share the neural engine) → `room.py` (inside the workdir) → `plate.py workdir wall` → `plate.py workdir <scene>` → `plate.py workdir join` → `mix.py` → Remotion `IntermediateDay3` → mux.
- Mark: `mark()` unmixes every edge from the known empty room, with his nearest dark colour or nearest skin colour. Works best with a dark plain shirt and a light wall that stays still. The cream armchair over his shoulders and the door handle are removed there too.
- Joy: her pale blue knit is close to the grey wall, so Apple's masks decide on the knit and the fine matte on hair and fingers.
- Sound offsets: DELAY in mix.py, measured with `../beginner-day1-v2/lipcheck.py`.

## Day 4: what was new
- Mark holds his hand up beside the door and the masks take the door along for a few frames. `DOOR` in plate.py lists those frames (source frame numbers); only there, everything left of his head must be skin or blue shirt. Everywhere else the normal rule is cleaner. Find such frames with `scan3.py`, look at them one by one with `seq.py`.
- Joy's retouched files are used as sent (no colour change).
- `snap.py tsx W mark.srt joy.srt [write]` moves captions to the moment the voice starts and lists any word that differs. `endchk.py project W` finds words cut off at a join.
