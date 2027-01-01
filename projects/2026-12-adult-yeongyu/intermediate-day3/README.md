# Intermediate Day 3 (built 1 Jan 2027)
Joy opens, Mark leads, Mark-voice review at the end. 591.4 s. Same format as Day 2 (approved).
Workdir needs `a.mp4` (Joy) and `b.mp4` (Mark; one file for both levels: Beginner 0-250 s, Intermediate 250-553 s). `edl.py` → `matte.py` (Joy) → `cutout.sh` (Apple Vision, both; run it alone, never beside matte.py: they share the neural engine) → `room.py` (inside the workdir) → `plate.py workdir wall` → `plate.py workdir <scene>` → `plate.py workdir join` → `mix.py` → Remotion `IntermediateDay3` → mux.
- Mark: `mark()` unmixes every edge from the known empty room, with his nearest dark colour or nearest skin colour. Works best with a dark plain shirt and a light wall that stays still. The cream armchair over his shoulders and the door handle are removed there too.
- Joy: her pale blue knit is close to the grey wall, so Apple's masks decide on the knit and the fine matte on hair and fingers.
- Sound offsets: DELAY in mix.py, measured with `../beginner-day1-v2/lipcheck.py`.
