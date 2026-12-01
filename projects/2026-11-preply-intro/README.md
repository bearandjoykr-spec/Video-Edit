# Mark's Preply tutor intro (owner, 30 Nov 2026)

Mark's personal Preply profile video — **not** a Bear & Joy video (owner: "this is for my preply teachers profile",
"it can be whatever works for preply", "I am a premium teacher so it needs to feel premium", "use all the visuals you can to make it wow").

- Preply rules (help.preply.com, "video introduction guidelines"): horizontal, 30 s – 2 min, eye level, steady, good light/sound;
  upload to YouTube as **unlisted** (not private); no contact details or links. Final cut is 1:42.7.
- Source: `raw-footage/preply/clean.mov` (1080p30 single take, no captions — Drive id 19Ak1oUHgzdc7IbYN-9601-O50Na_YaUF).
  `preply_raw.mov` is the same take with CapCut-style captions burned in (not used).
- Look: Oxford blue / cream / muted gold, Playfair Display titles + Pretendard text, fine gold line icons, slow eased motion,
  info panels on the right third, subtitles bottom with the spoken word in gold. Mark's AI matte stands over Oxford, a
  globe (d3-geo) and Japan / South Korea / Thailand photos (`STOCK.md`). The cut-out stays full size: the take crops his head.
- Dropped "Let me share you a bit about myself" (grammar slip in a tutor video); pauses > 0.3 s tightened to 0.25 s.

## Pipeline (repo root)
1. `python3 projects/2026-11-preply-intro/cut.py` → work/segments.json, work/cut.mov, work/voice.wav, remotion/public/preply/cut.mp4
2. `npx --prefix remotion hyperframes remove-background raw-footage/preply/clean.mov -o renders/preply/mark_matte.webm --device cpu --quality best`
   (needs onnxruntime-node: `npm install onnxruntime-node@1.21.1 --onnxruntime-node-install-cuda=skip --prefix ~/.cache/hyperframes/optional/onnxruntime-node@1.21.1`; ~50 min on 4 cloud cores)
   then `python3 projects/2026-11-preply-intro/cut.py matte-only matte` → remotion/public/preply/matte.webm
3. whisper `-ml 1 -sow -ojf` on work/voice.wav → work/words_cut.json; `subtitles.txt` holds the hand-set phrase breaks
4. `python3 projects/2026-11-preply-intro/build_plan.py` → remotion/src/preplyintro.json
5. `python3 projects/2026-11-preply-intro/mix.py work/mix.wav projects/2026-11-preply-intro/music/lofi.mp3 -17 0 --nofx` (-14 LUFS, ≤ -1 dBTP). **No sound effects** (owner, 30 Nov 2026: "the sound effects are terrible")
6. Remotion comp `PreplyIntro` (1920×1080) → `bash projects/2026-11-preply-intro/export.sh`
Storyboard stills: `cd remotion && node stills-preply.mjs <outdir> <seconds…>`.

## Owner feedback on the first preview (30 Nov 2026)
- Sound effects removed entirely (voice + lofi music only).
- The last 7 s are a CTA end card: Mark's video shrinks into a framed card on the left; right side "Book a 25-minute trial lesson.",
  "Let's see how I can help you.", chips IELTS preparation · Business English · Accent coaching, and a bouncing ↓ "Book with the button below".
- The earlier "Book a trial lesson" panel became "Your English journey — Let's take it together." so the CTA is not said twice.

## Owner feedback on preview v2 (1 Dec 2026)
- Counter: 0→15 in ~1 s with a scale-up (the "0" sat too long); label "years of teaching" (caps "Experience").
- Oxford: a different shot (Radcliffe Camera, blue sky) with a Union Jack beside "United Kingdom".
- Places: Mark was blocking the photos, so his video shrinks into a framed corner card (bottom-left) over Oxford, the globe and
  the countries; the AI matte is no longer used. All seven countries he has taught in: Japan, South Korea, Thailand, Costa Rica,
  India, Nepal, Bali (Indonesia) — globe arcs from Oxford to each, then a photo montage with flags ("Taught in · n / 07").
- Dogs: Mark's own photo of his two golden retrievers (`remotion/public/preply/photos/dogs.jpg`).
