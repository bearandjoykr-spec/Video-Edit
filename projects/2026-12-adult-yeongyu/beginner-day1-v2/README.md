# Beginner Day 1, Mark-leads format (8:03)
Order: `python3 edl.py W/layout.json` (copy to `remotion/src/beginner-day1v2-layout.json`) -> `python3 matte.py W 3` -> `fx-venv python room.py` (run inside W) -> `fx-venv python plate.py W wall`, then scene ids in parallel, then `join` -> `fx-venv python mix.py W W/mix.wav` -> Remotion `beginnerday1v2-index.ts` (public-dir with plate.mp4, fonts, brand) -> mux.
W holds `a.mp4` (Joy) and `b.mp4` (Mark).
- Mark's beauty filter drops when a hand passes his face: cover those moments with the full-screen sweep (PANELS), never show them.
- `fill.py`: the matte loses fast hands and cuffs; it rebuilds them from a second person detector and his empty room. `unwall` in plate.py turns the grey wall left in Joy's hair into the cream.
- Every lesson ends with a review of about 3 minutes (Joy, 30 Dec 2026): Mark's voice only, big cards, repeat twice / say it first from Korean / chat / student asks first. Lessons are promised as 8 to 10 minutes.
- Captions: never trust whisper word times. Set each start at the first sound after the silence (`onset.py` has `gaps()`), then listen to every caption window.
- Fonts (Joy chose, 30 Dec 2026): English Playfair Display Bold, Korean captions Pretendard, titles and tabs Jua, small Korean meanings Gowun Dodum. Gaegu is too hard to read when small.
- Mark's outline (plate.py): `shoulders` redraws the shoulder line, the chair colour is removed only away from hands, `bare_wall` and `fingers` take the yellow wall out of hand edges. Check every frame, not samples.
