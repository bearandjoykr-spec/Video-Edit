# Intermediate Day 5 (built 2 Jan 2027)
Joy opens, Mark leads, Mark-voice review at the end. 550.9 s. Same format as Day 3 (approved); the notes below up to "Day 5" come from Day 3.
Workdir needs `a.mp4` (Joy) and `b.mp4` (Mark; one file for both levels: Beginner 0-250 s, Intermediate 250-553 s). `edl.py` → `matte.py` (Joy) → `cutout.sh` (Apple Vision, both; run it alone, never beside matte.py: they share the neural engine) → `room.py` (inside the workdir) → `plate.py workdir wall` → `plate.py workdir <scene>` → `plate.py workdir join` → `mix.py` → Remotion `IntermediateDay3` → mux.
- Mark: `mark()` unmixes every edge from the known empty room, with his nearest dark colour or nearest skin colour. Works best with a dark plain shirt and a light wall that stays still. The cream armchair over his shoulders and the door handle are removed there too.
- Joy: her pale blue knit is close to the grey wall, so Apple's masks decide on the knit and the fine matte on hair and fingers.
- Sound offsets: DELAY in mix.py, measured with `../beginner-day1-v2/lipcheck.py`.

## Day 5: what was new
- Mark's file is full range: matte.py converts it to TV range first.
- Tweed jacket on a yellow wall: the shoulder line follows Apple's mask (`jk` in plate.py). Pink knit: judged by blue against green. The light strip of wall under Joy's hand is taken out by `grey`.
- The review is a rehearsal: repeat, say it first, talk without hints, then the student's own show with a timer (45 s Beginner, 60 s Intermediate).
- Check captions and word endings with beginner-day4/snap.py and endchk.py.
