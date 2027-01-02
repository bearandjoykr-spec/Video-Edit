# The Bear & Joy Co. — Reels brand rules (approved 4 Nov 2026)

## v2 reel style (owner request, 4 Nov 2026) — overrides the type, caption, pacing and music rules below for Reels
The owner found v1 "a little boring" and asked for more energy. For every Reel:
- **Fonts (updated by owner, 4 Nov 2026):** Pretendard for everything on screen. Black (900) for big words and pops, ExtraBold (800) for Korean captions, Bold (700) for English and small lines. Noto Color Emoji for flags and emoji. Playfair Display only in the logo wordmark image.
- **Colours (owner reference):** pastel Butter Yellow #F6F0BA and Sky Blue #AECCE6, alternating on key words, with white for small lines. Soft dark shadows, no hard outlines. Layout follows the owner's reference: a small white line above a big pastel line.
- **Captions:** white Pretendard with a soft shadow. Each Korean line has one butter-yellow highlight word. English words light up sky blue as they are spoken.
- **Key-point pops:** big pastel Pretendard Black words with a soft shadow and a bouncy entrance (no boxes), about every 3–5 s, with emoji and 🇬🇧 / 🇰🇷 flags where relevant. Each has a pop or boing sound.
- **Behind the head:** 2–3 big pastel Korean words per reel (Pretendard Black, small white English line above), with an impact and sparkle sound.
- **Camera:** punch zoom on every caption (100% / 108%), shake on key moments, a big punch-in for jokes.
- **Series:** "🔥 DAY N · 출간까지 매일 업로드 📚" badge, big during the hook, then docked top-right. A progress bar along the top with the bear walking along it.
- **Follow CTA (5 s end card):** logo, "DAY N ✅ · 출간까지 매일 업로드 중 📚", a big two-line "팔로우하고 / DAY N+1 같이 봐요!", and a large "＋ 팔로우" button that a 👆 taps and that flips to "팔로잉 ✓", with the Kakao button below.
- **Music:** original lo-fi hip hop, about 82 BPM, about 8 dB under the voice with light ducking. The beat stops for jokes and drops back in with a hit.
- **Look:** a brighter, punchier grade (more contrast and saturation) with light grain.
- **Caption reading speed (owner feedback, Day 23):** in Day 23 the Korean lines around "보셨죠? 정말 엉망이죠." flashed by too fast. Keep every Korean caption to at most ~6 characters per second and on screen for at least 1.2 s. Achieve that by showing it slightly before the speech, holding it into the next pause, or merging very short lines (e.g. "예를 들어볼게요." with the next line). Never speed up the footage. Check the reading-speed table before rendering.
- Template: `remotion/src/BearJoyReelV2.tsx`. Plans: `projects/*/build_timeline_v2.py`. Mix: `mix.py <version> <picture> <out> timeline_v2.json -8 2.5`.

Visual version: `brand/brand-sheet.html` (published at https://claude.ai/artifact/MU7MQRqet5eMyBhUcyqNq1).
Source of the look: bearandjoy.com. Structure adapted from a reference reel and from research on top-performing Reels.

## Logo and art (`brand/assets/`)
- `logo-full.png` — bear + butterfly + wordmark, transparent background.
- `bear-butterfly.png` — artwork only. `wordmark-navy.png` for cream backgrounds, `wordmark-cream.png` for navy backgrounds.
- Wordmark reads "The Bear & Joy Co." exactly. Never gold, never stretched, never recoloured. Art is never redrawn.
- Logo only on the end card. Optional small bear watermark at the top-left, 60% opacity.

## People
- **Mark (마크 선생님, British teacher):** always use `brand/assets/mark-photo.jpg` (owner-supplied, 5 Nov 2026), shown as `mark-avatar.png` (circle with a sky-blue and butter-yellow ring) whenever a video mentions him. Never cut his image from other footage.
- **Joy (조이 선생님):** use `brand/assets/joy-photo.png` (owner-supplied, 5 Nov 2026), shown as `joy-avatar.png`, until the owner supplies a headshot.
- **Mark and Joy together (support from both):** `brand/assets/mark-joy-photo.jpg` (owner-supplied, 5 Nov 2026).

## Colour
| Name | Hex | Use |
|---|---|---|
| Night | #1E2D4D | cards, end screen, caption shadow |
| Deep blue | #173B5C | logo/headings on cream |
| Gold | #C9A84C | one highlight word, English caption line, borders, stars |
| Cream | #F5F0E6 | all text on video |
| Parchment | #FAEEDF | light backgrounds |
| Kakao | #FEE500 | Kakao button only |

## Type
- English titles: Playfair Display (600; italic 400 for English caption lines).
- Korean titles and captions: Gowun Batang Bold.
- Small labels, prices, dates: Noto Sans KR.

## Captions
- Korean first, Gowun Batang Bold, Cream, soft Night shadow. When the line includes an English phrase, it goes below in gold Playfair italic.
- One phrase at a time (~6–10 Korean syllables). At most one gold word per caption.
- Centred, top edge at 63% of frame height, inside the safe zone (top 11.5%, bottom 20%, right 11%, left 4%).

## Hook (first 1.5–2 s)
- Small gold caps line "BEAR & JOY · LITTLE STEPS" + big English Playfair title + Korean title under it.
- Pick ONE hook type: result first, parent's worry, two kinds of parent (gentle), the unexpected, the open question (the bear who needs a name), today's phrase.
- Say it out loud and show it as on-screen text from frame 1, with motion at the same time.
- The hook must match the payoff. No clickbait.

## Cards and motion
- Night cards at 86% with a thin gold border and 24 px corners, in the top third. Book art goes on a cream mat.
- Step pill: gold outline, Playfair caps ("DAY 1 · 1일차"). Progress: a row of stars, gold when done.
- Cards fade and rise 16 px over 400 ms with a gentle ease. Book spreads change with a page turn or a 10-frame dissolve. No hard slides, glitches or bounces.
- Jump cuts alternate between 100% and 105% framing. Slow push-ins on illustrations.

## Pacing
- First useful thing by 5 s. Cut greetings and intros.
- Scene change about every 10 s. Something small moves every 2–4 s.
- Cut pauses longer than 0.4 s and repeated takes. Keep natural breaths.
- Length: 15–35 s for reach reels, 60–90 s for step-by-step guides.
- The last line loops back into the first frame. Answer any open question in the last 3 s.

## Sound
- The creator's own voice first. Soft piano, celesta or acoustic music at 70–90 BPM, about 20 dB under the voice, ducked further under speech. Royalty-free or Instagram's library only.
- Sound effects: a page turn when book art appears and a tiny chime when a star turns gold. Nothing else.
- Final mix at −14 LUFS with peaks no higher than −1 dBTP.

## Ending and caption text
- The last 5 s fade to Night. The bear and butterfly drift in, then the cream wordmark, one warm Korean line, and a Kakao pill reading "카카오톡 채널 추가하기".
- Post caption ends with a reason to share, e.g. "영어 그림책 고민하는 친구에게 보내주세요".

## Children
- Show children's faces only with their parents' consent. Hands, books and the back of a head tell the story just as well.

## Export
- 1080×1920, 30 fps, H.264, about 12 Mbps, AAC 48 kHz. Captions burned in, plus Korean and English .srt files.

## Process
- Always show a storyboard for approval before exporting.

## Class video feedback (owner, 5 Nov 2026)
See "Owner feedback from Day 1" in `docs/class-video-style.md`: a plan card and countdown instead of a cold open, music only on the ending, and no QR code or link on screen.

## Music source (owner, 5 Nov 2026) — overrides "original lo-fi" above and in docs/class-video-style.md
Do not generate music (`synth_lofi.py` is for sound effects only from now on). The owner found the generated music not good enough. Find real licensed tracks, keep each track's source and licence with the project, and let the owner choose by ear, because Claude cannot hear them.

## Little Steps welcome film (owner, 5 Nov 2026)
"Day 0" is an internal name only. On screen and in public it is **Little Steps to Big Adventures**. Keep words well away from the frame edges (at least 64 px at the sides and 40 px at the top of a 1920×1080 frame).
Backgrounds: the owner's watercolour Oxford and Seoul paintings (`brand/assets/art-river.jpg`, `art-both.jpg`, `art-lawn.jpg`), with slow moving clouds kept in the sky over them.
No logo in the top-left of this film (owner, 5 Nov 2026): the version cut from their end card clipped the bear's head. The owner's animated logo closes the video.

## Day 25 reel feedback (owner, 6 Nov 2026)
- Captions: Korean only, no English subtitle line. English appears only as big keyword pops (BEDTIME, RHYME, LOVE…) and as the word behind Mark's head ("TOP 3").
- The owner asked for an energetic, "viral" Korean Instagram feel and a stronger image filter: warm, punchy grade with light sharpening (see `projects/2026-11-day25-kyobo/cut.py`, `LOOK`).
- iPhone footage arrives as HLG HDR. Convert it to SDR with macOS `avconvert -p Preset1920x1080` before editing, or it looks washed out.
- Phone voice memos: clean with `projects/2026-11-day25-kyobo/voice.sh` (DeepFilterNet + clarity EQ). The owner approved the result.
- Book 1 cover for promos: `brand/assets/book1-cover.png` (from the publisher review PDF, page 2). Reservation call to action: comment 🐻 or DM.
- **Describing the Bear & Joy book (owner, 6 Nov 2026):** never translate the title as "곰이 기쁨을 찾았다" or 「곰이 기쁨을 찾은 이야기」. Keep the names: **「Bear가 Joy를 찾은 이야기!」**.

## Day 28 reel feedback (Joy, co-owner, 10 Nov 2026)
- **Hook / thumbnail:** no blurred pull-back on the first scene, so the frame works as the thumbnail. A big two-line title in front of the sharp picture, between the mic and the captions ("영어로 물어보면" white ~108 px over "묵묵부답?" butter yellow ~190 px), with no emoji. It is already on screen at frame 1.
- **DAY badge:** do not show it over the hook (it covered Joy's face). It pops in already docked top-right once the hook ends.
- **Behind-the-head pull-backs:** use a plain Bear & Joy cream background (#F5F0E6) instead of the blurred video, with deep-blue (#173B5C) words.
- **Mark's English lines (recorded voice):** a different font from the Korean captions (Playfair Display italic, lighting up sky blue as he speaks), Korean translation underneath, and his small avatar with a 🇬🇧 flag while he speaks.
- **Mark's name on screen (Joy, 10 Nov 2026):** "Mark T" (not "마크 선생님"), in Playfair Display italic butter yellow, with a big 🇬🇧 flag (about 70–85 px) next to the name so it reads at a glance. In the hook a small pill introduces him: avatar, "Mark T 🇬🇧" and a Korean line in Gowun Batang Bold ("영국인 선생님 발음으로 들어보세요").
- **Hook (Joy, 10 Nov 2026):** no long caption under the hook title; only the big title shows while the first sentence plays, with punch-ins for energy.
- **Colour (Joy, 10 Nov 2026):** keep the camera's own colours on Joy's footage. The v2 grade (saturation + sepia) made skin look yellow. Plans set `"look": "original"` (no grade, grain or vignette).
- **Mark's recorded lines:** clean them on their own (DeepFilterNet + clarity EQ, `projects/2026-11-day28-questions/voice.py`) so his English is crisp; Joy's voice stays as recorded.
- **Music level:** the licensed track must be clearly audible under talking reels (Day 28 at -20 dB with heavy ducking was "almost inaudible"). Use about -15 dB with light ducking (ratio 2).
- **Viral pass (Joy approved, 10 Nov 2026):** open cold on the problem itself (Mark asks a question, the child is silent: crickets + "……", then the title slams in), and cut lines that repeat what a pop or the next line already says. Day 28 went from 111 s to 84 s with every English example kept.

## Promo / ad videos (Joy, 11 Nov 2026)
- For ads Joy lifted the Reels brand look: clean ad style is fine (Oxford blue page #002147 with cream type — Mark, 11 Nov 2026: "not white"; Joy chose Oxford blue over cream. Spoken words light up bright yellow over a thin yellow underline, since a half-height marker was muddy on navy. Cream theme stays available, black Pretendard headline with a yellow marker, footage in a rounded 4:5 card, speaker badges "Mark T 🇬🇧" / "Joy 🇰🇷", white end card with the logo). Template: `remotion/src/LittleStepsAd.tsx`, project `projects/2026-11-day1-ad/`.
- Format that Joy asked for: Mark says one phrase, Joy shows it in the activity, alternating; short (~28 s).
- Joy's Day 1 class footage is mirrored (worksheet text reads backwards); flip her shots back.
- Ad call to action (Joy, 11 Nov 2026): "무료 체험 신청은 프로필 링크에서" on the end card (Day 1 is free; sign-up is on the profile link), and the same line near the top of the post caption. No voice line needed.
- Ad titles (Joy, 11 Nov 2026): Apple SD Gothic Neo ExtraBold for the headline (not Pretendard Black, not Playfair), no highlight bars (spoken words just turn yellow), no 🐻 emoji (it is not our bear). On screen the hosts are "Mark T 🇬🇧" and "Joy T 🇰🇷".

## Harry Potter episodes (owner, 11 Nov 2026) — one-off override when the topic is Harry Potter
- Owner accepts the copyright risk of using Harry Potter film clips, the "Harry P" fan font (dafont, `remotion/public/fonts/HarryP.ttf`, git-ignored) for the opening title, and the Great Hall image as background.
- Music still licensed: Day 29 uses Pixabay "School of Magic" (source in the project's `music/SOURCE.md`).
- Owner asked for face-tracked round glasses and a lightning scar on Mark for the first ~3 s (`projects/2026-11-day29-christmas-phrases/face_props.py`).
- Korean captions: Claude drafts when the owner has none; use "장난 완료" for "Mischief managed" (Korean edition).
- **Series label (owner, 11 Nov 2026):** these Harry Potter/Christmas reels are a new series, "Christmas Countdown · 크리스마스 카운트다운 · D-n", where n = days from the posting date to 25 Dec (Day 29 posts 12 Nov → D-43). It replaces "DAY N · 출간까지 매일 업로드" on these videos.
- **Caption type for this series:** IM Fell English (storybook serif) for English captions and subtitles, Gowun Batang 700 for Korean; words light up gold with a golden snitch hopping on the spoken word. Harry P font for titles, countdown numbers and film lines.
- **Engagement:** end card asks parents to comment their favourite Harry Potter phrase; "Is your English ready?" stays in English.

## Day 29 reel feedback (owner, 12 Nov 2026) — Mark answers "내 영어 발음이 안 좋으면 아이 영어도 문제?"
- **Korean wording:** when Mark says "English kindergarten", the Korean caption says **영어 유아학원** (the name used in Korea), not 영어유치원.
- **Joy's off-camera question:** her mic was very close, so the voice was piercing. Soften it (cut 2–6 kHz and the top end, de-ess) and set it about 1.5 dB under Mark (`projects/2026-11-accent-question/voice.py`).
- **Music:** the owner supplies the track and asked to "use the drop for the big reveal": mute the beat on the question beat (그게 뭘까요?) and line the track's drop up with the answer. Find the drop with librosa (bass returning after a breakdown) and offset the track to it.
- **CTA:** the end card must push hard for the follow and send people to the link in the bio: "팔로우하고 / DAY N+1도 같이! 🔥", the follow button tapped early (1.2 s / 1.8 s), then a big butter-yellow card "🔗 프로필 링크 확인!" + "🎁 무료 체험 신청은 프로필 링크에서" with a ☝️ pointing up to the profile, then the share line. It replaces the Kakao pill on these reels. Put the link line near the top of the post caption too.

## Sensitive topics: Mark's 영유 interview (Joy, 13 Nov 2026)
- Goal is empathy, not accusation: the message is "test scores are not everything; English should be learned happily, without pressure".
- Say "영유" on screen; first caption mention "유아 영어학원(영유)" (they are hagwons, not kindergartens). Hashtags #영유 #영어유치원.
- Keep the speaker's own disclaimer and a standing "※ 개인 경험담" note on sharp claims. Lead with a shared feeling ("영유 성적표, 그게 전부일까요?"), not the sharpest accusation.
- Tone in two steps: calm white pops without playful emoji while the problem is named; warm brand colours from the positive turn; end on a cream message card and an empathy question for comments.
- Mark's tag for this kind of video: "20년 이상 교육 경력 · 한국·일본 등 여러 나라".

## DAY 33 chalkboard format (Joy, 17 Nov 2026)
- **Fonts going forward (Joy: "use this font feel in future videos"):** Gaegu 700 (Korean handwriting) and Patrick Hand (English chalk handwriting) for boards, titles' sub-lines and phrase cards; Pretendard stays for captions and big hook titles. Files: remotion/public/fonts/Gaegu-Bold.ttf, PatrickHand.ttf (fetch-fonts.sh).
- Phrase lessons: chalkboard on top, speaker below; swap-in words change exactly when the word is heard (probe the audio; whisper word times can run ~0.5 s early). No slow/repeat replays (Joy: they cut words and looked messy).
- Captions break into clean two-line phrases at natural pauses.
- Thumbnail: the speaker cut out (upper body, white sticker edge) on a torn-paper panel.

## Cinematic brand film "한 마디의 문" (Joy, 18 Nov 2026) — `projects/2026-11-cinematic-film/`
- Joy wants a film-studio, trailer feel (reference: instagram.com/reel/DfMxl9QpHuP): B/W archival cold open with big statement type, colour break on a hit, place supers ("Seoul, Korea"), fast world montage, title over flags, black end card. Clean bilingual subtitles, Korean above English; film grade and grain are welcome.
- Use only the footage that earns its place; fill gaps with Pexels / Pixabay (Freepik allowed, 3 free a day). Record every stock clip's licence in the project (`STOCK.md`).
- No close-ups of Joy's face in this film (Joy: it felt out of place) — neither the Oxford-tower shot nor her hanbok selfie. Show our picture book instead: the film ends on 「Bear & Joy」 leaning on Oxford stone with the Radcliffe Camera behind (her clip IMG_4380).
- Music: Pixabay trailer tracks (licence recorded in `music/SOURCE.md`); Joy chooses by ear.
- **Type and B/W points (Joy, 18 Nov 2026, reference frames):** key statements sit on black-and-white shots, even after the colour break. Statements are huge, tall condensed serif (Gowun Batang squeezed to ~78%) at the top-left with a small English line under them; place supers are very large condensed Playfair at the lower-left with a small Korean line; montage lines are single red rows (Korean left, English right) over B/W texture. Code: `projects/2026-11-cinematic-film/storyboard.py` (`cond_text`, `draw_line`).
- Joy trusts Claude's judgement on this film's direction ("너가 하자는 대로 할게").
- **Tagline (Joy, 18 Nov 2026): "Born in Oxford · Built in Seoul" is ours.** Use it in English as written (big centred line in the film, and on the end card under the wordmark). The line "서울에서 런던까지" was dropped.

## Brand film v3 feedback (Joy, 18 Nov 2026) — overrides the "cinematic trailer" notes above for this film
- The trailer cut felt tacky and said nothing: website subtitles were far too big, and it doesn't need to look like a film. **Our voice must come through**: more copy is welcome, written as one clear message.
- No red text. Piano music instead of epic trailer music. Drop the Wales footage.
- Why the travel: once a child has English, they can talk to people anywhere in the world. Other countries from free stock sites are welcome.
- Story to follow: the Bear & Joy series journey (24 cards, `projects/2026-11-cinematic-film/bear-journey-cards.webp`): a bear with no name leaves Oxford, travels country by country, meets people and places, finds who he is, and at the end the children give the bear his name ("A Name Made of Everywhere").
- Type: small and restrained (storybook subtitles), not huge condensed statements.
- **Core message (Joy, 18 Nov 2026):** "한국과 세계를 잇는 언어, 영어를 뽐내고 싶어." The film shows English itself: a child's own English lines in each country. The 24 cards only gave the route; the Bear with No Name story is a separate video (Mark agreed it may be).
- **No AI-made pictures (Joy, 18 Nov 2026):** do not use AI-generated art in the brand film: the Oxford/Seoul watercolours (`art-river`, `art-both`, `art-lawn`), the "And so they went on a little adventure…" page render, the book-cover render or the 24 story cards. Use real footage and the real printed book only (the logo on the end card stays).
- **Small Bear & Joy art (Joy, 18 Nov 2026):** Joy supplied a sitting-bear-with-butterfly drawing and the logo (`projects/2026-11-cinematic-film/overlay/`). Used small and only three times in the brand film: the bear beside the real book at the start, the butterfly over the title, the butterfly landing on the book at the end. No stock shots in which other publishers' books are visible.
- **Narration script approved (Joy, 18 Nov 2026):** the 12 lines in `projects/2026-11-cinematic-film/plan.py` LINES (style 'voice') are final; Mark records them as written. Both books must appear: the blue Walkbook and the cream Book One (cover shot still needed from Joy).
- **v5 (Mark + Joy, 19 Nov 2026):** Mark: "I like it but not love it… the concept is wow." Subtitles change exactly when the scene changes (one subtitle per shot), cuts land on music beats, cute kids playing/reading are in, and Joy asked for a punchier grade and edit (look 'vivid', soft vignette only).

## DAY 35 feedback (Joy, 19–20 Nov 2026) — applies to every reel from DAY 36
- **Safe zone, stricter than above:** Instagram shows reels cropped (feed and grid show the middle 4:5, and the app UI covers the bottom).
  Keep every text, badge and emoji between **y 300 and y 1450** on the 1080×1920 frame, and 70 px from the sides.
  No "DAY N" badge or emoji right at the top; no captions near the bottom edge.
- No white flashes or punch zooms on cuts; use short dissolves (0.3 s) or straight cuts on the beat.
- No clearly visible faces of strangers (staff, other parents, children); crowds from behind or far away are fine.
- Cut-outs of Joy/Mark: fill holes inside the silhouette so scarves, mics and hands never flicker (`projects/2026-11-day35-expo/fill_matte.py`).
- Voice-over: no dead air; pauses between sentences ≤ 0.2 s.
- Joy may add music herself in another app: then deliver with voice + light SFX only.
- DAY 35 (event-logistics tips, 70 s, mostly B-roll) reached ~800 views. Lesson: lead with faces (Joy and Mark), a curiosity hook in the
  first second, value that works for viewers who are NOT at the event, a countdown that makes people stay to the end, and 35–45 s.
- Stock footage (Joy, 21 Nov 2026): do not use clips with Muslim subjects (e.g. hijab); pick other people for the same scene.

## Brand film v6 (Joy, 21 Nov 2026)
- v5 felt slow. Open on a globe (our route of 24 stories, navy and gold like the website globe) that spins and dives into the UK and Oxford, then our book's Oxford page, the bear's house, and the **blue door swinging open onto Oxford** (built from Joy's Book One door page in 3D perspective, `genclips.py`).
- Use our books' own illustrations that Joy supplies (`projects/2026-11-cinematic-film/bookart/`) together with real footage, moved with camera moves and punchy zoom transitions. (The earlier "no AI pictures" rule is about art that is not from our books.)
- **How the bear looks (Joy):** sketchy pen line, soft navy-black watercolour, a lightly fuzzy, plush body, straw hat with a pink ribbon. Keep this look whenever the bear appears.
- The 24 stories / 12 places beat goes by fast (one beat per city, small place labels).

## Paper pop-up explainer "Once upon a time" (owner, 24 Nov 2026) — `projects/2026-11-paper-explainer/`
- Made with the owner's **animation skill** (`.claude/skills/animation/`, three.js kit → self-contained HTML + MP4). Vertical 1080×1920 for Instagram.
- Look: a paper pop-up book on a desk; each page turn reveals the next part; pieces fold up off the page, "on twos" like stop-motion.
- Story first, then the system: "Once upon a time, you and your child…" → the worry about pronunciation → the bear arrives → what Bear & Joy is
  → ① Storybook (READ) → ② Walkbook with the Korean-sound pronunciation guide and STOP · LOOK · LISTEN (SPEAK) → ③ Little Steps 7-day web play
  with Mark and Joy's team (TALK) → mums, dads, grandparents and friends talking in English with children → CTA.
- **Never show complete book pages.** Cut the bear, Joy the butterfly and small scenes out of the books (`anim/cutouts.py`), give them a solid
  white paper edge, and animate them on the page. Covers may appear as product cards. The proofs are unpublished: keep them out of git.
- CTA for this film: **comment "Bear" to be the first to own Book 1** ("댓글에 ‘Bear’ 남기고 Book 1을 가장 먼저 만나보세요!").
- **Update (owner, 24 Nov 2026, later the same day):** the explainer is in **Korean** for our Korean audience (narration, step titles, CTA:
  "댓글에 ‘Bear’를 남기고 Book 1의 첫 주인이 되어보세요!"); the family dialogue stays in the English they use. Look: vintage paper animation
  drawn like a **vintage Korean ink-and-colour picture** (수묵담채): hanji paper, ink-brush lines that "boil", muted traditional washes, families
  in hanbok (색동 sleeves for children, 댕기 braids, 쪽머리 with 비녀), ink-wash mountains, pine, a lattice door, a full moon, red seals;
  Gowun Batang for narration and Nanum Brush Script for titles. Soft piano (licensed, credited in the caption).
  The story: parents practise with the pronunciation guide, "아하!", then take the conversation starters into the park, dinner and bedtime —
  "완벽하지 않아도 괜찮아요. 즐거우면 돼요." Reference for technique only: github.com/eeselapp/claude-paper-animation (boiling ink lines).

## Harry Potter British English reel (owner, 29 Nov 2026)
- Lesson format with short official-trailer clips (2–3 s each, about 12 s in total), credited "© HBO 공식 예고편"; never the HBO logo or poster as our branding.
- Every scene fills the full 9:16 frame (trailer letterbox bars cropped away). Mark is cut out (AI matte) and composited over the scenes with a white sticker edge, a soft sky-blue glow and sparkles ("magically put me on top of the scenes").

## DAY 43 V vs B mirror challenge (owner, 1 Dec 2026) — `projects/2026-12-v-and-b/`
- Hook: "🇬🇧 영국 원어민 선생님의 / 30초 발음 교정" from frame 1 (kept off Mark's face), plus a 30-second countdown ring from the start of the explanation.
- Sound effects: never synthesised bells or tinkles ("awful"). Use free public-domain (CC0) SFX (sources in `raw-footage/vb/sfx/SOURCE.md`: Kenney UI, OpenGameArt swishes and pops).
- Music: louder whenever Mark isn't speaking, from the fun part of the track (drop on the key moment).
- End card: big "follow + save for more", the cream wordmark on navy (the navy logo was invisible), and a Kakao card: send your attempt and Mark will help fix your sound; "카카오 채널 링크는 프로필에".
- Pronunciation videos: the hand-held mic hid Mark's mouth, so mouth-shape cards carried the lesson.

## DAY 44: 『하루 한 문장 100일 영어』 book reel (owner, 3 Dec 2026) — `projects/2026-12-100days-day3/`
- Format: "Let me teach you real British English in 30 seconds, stay till the end" → a 30 s lesson from one book page → "for more, link in bio".
- On "put 30 seconds on the clock" a clock pops above Mark's raised hand with a "wow" sound, then counts 30 → 0 in the corner.
- Use the book's own page crops (from the owner's proof PDF, git-ignored) as the visuals while Mark teaches.
- CTA: link in bio + "댓글에 BEAR → 디지털 에디션 50% 할인". Digital and paperback are both live when the video posts.

## ★ Proven style: 2027 성인 영유 모집 reel (Joy, 5 Dec 2026) — `projects/2026-12-adult-yeongyu/`
Joy: about 40 comments and the best views in a long while. **Remember this editing style and reuse it** for talking-head reels (promos especially).
- Joy's own talking head, full frame, pauses jump-cut. A short beat (hold) after the hook line before the next part.
- Caption-led: big condensed Do Hyeon captions in y 300–1450, **90 px side margins** with auto-fit (nothing cut on Instagram), keywords in mint and larger, small (aside) lines, label chips (`Mark 🇬🇧`, `Joy 🇰🇷`). Line 2 appears when she reaches it.
- **Sync on the final cut:** run `sync.py` after the cut (Whisper DTW word times on the finished audio, snapped to her voice onsets). Never map stamps from the raw footage.
- Restrained motion: smooth push-in on emphasis, at most one pull-back (sky-blue #AECCE6 paper behind, not the reference's olive), one spin into a reveal ("맞아요"), one wiggling keyword (영어만), toy blocks for the key phrase (어른이 영유).
- Her real material (curriculum pages) pops up bottom-right on the lines it explains.
- A clear comment CTA ("댓글에 '저요'") with a reward (입학 안내서), and the full goodbye wave at the end.
- Light SFX (pops, whooshes, chimes), no music (Joy adds her own).

## 2027 새해영어 🐑 read-along reel (Joy, 8 Dec 2026) — `projects/2027-01-newyear-english/`
- Format: Joy opens, Mark reads a short script per level (초급 / 중급) on a white read-along card (English in Patrick Hand, small Korean in Gaegu under each line, the sentence he is saying highlighted); Joy closes with a comment CTA. Real footage, no background swap.
- **Programme title as an app-style icon top-right** (Joy: not over our heads): cream rounded square, navy rounded type "2027 / 새해 / 영어", yellow sparkle and arc, small BEAR & JOY.
- Captions in the ★ proven 성인 영유 reel-1 style (Do Hyeon, mint keywords, label chips, push-ins, one pull-back, one spin, one wiggle) — Joy asked for it again.
- (aside) lines in a pastel colour of their own (pink #FFC9E4), not the keyword mint, in a 굴림-like rounded gothic (Gowun Dodum; Gulim itself is not on the Mac).
- When something is promised ("대본 보내드릴게요"), show it: the scripts peek out of an envelope like letters (the locked level blurred), so viewers feel they get something.
- Captions follow what is said on camera (comment keyword '고급', as spoken).

## 새해릴스 2: phrase swaps Q&A (Joy, 10 Dec 2026) — `projects/2027-01-newyear-phrases/`
- Over-the-shoulder Q&A: Joy asks (Mark looks down), Mark answers. While Joy asks, her question sits on a **white rounded card that covers Mark's whole face** (text alone over his face looked awkward). While Mark answers, his phrase sits on his chest: ~~old~~ → **new** in mint, Korean pronunciation in pastel pink below.
- No "대신" caption: when Joy says 대신, a **red bar strikes through the old phrase** on the card.
- Programme icon a little smaller (72%); it moves to the corner away from faces (top-left in the Q&A shot, where Mark's head is top-right).
- The promised freebie (one-page sheet of the 10 phrases) peeks in on the 'Cheers!' CTA, most lines blurred.
- Mark's longer English remarks (not the taught phrases): Korean caption only, with wide side margins (Joy, 10 Dec: English + Korean was too wide and would be cropped on Instagram).
- On Mark's 중급 버스 line, Joy's 성인 영유 중급반 red double-decker (중급 sign, 성인 영유 🇬🇧🇰🇷 INTERMEDIATE · 1기 · one level up) drives in, stops, and drives off (`Bus` in remotion/src/Phrases27.tsx, rebuilt from her mock-up).

## 성인 영유 1분 체험 "I'm starving!" (Joy, 11 Dec 2026)
Remade from Mark's paper-collage version (Joy found its fonts 촌스러워). `remotion/src/EyuStarve.tsx`, `projects/2026-12-eyu-starving/` (mix.py, export.sh).
- One white learning card (top 330) for the lesson: Patrick Hand English, the target sound ("ar") on a mint highlighter, Gowun Dodum pronunciation, Do Hyeon meaning. No "별" gloss for "star"; no spinning effects.
- Mark/Joy sticker cut-outs big at the bottom while they speak, with navy name tags: "Mark T 🇬🇧 / 20년 교육 경력" (not "진짜 영국인") and "Joy T 🇰🇷 / 한국어로 쉽고 정확하게" — Joy's tag on the RIGHT, away from her face. No tags in the closing two-shot; Mark larger than Joy there.
- Our strength goes on screen: 20년 교육 경력 원어민 Mark T × 한국어로 설명하는 Joy T.
- Lively background: pastel gradient that changes colour per part of the lesson, drifting light blobs and dots, food doodles floating up (faint behind the thumbnail title).
- Thumbnail = frame 0, complete from the first frame: navy pill "성인 영유 1분 체험 🇬🇧🇰🇷", big "아 배고파~ / ~~I'm hungry~~ 말고 / 영어로는?", Mark large with his tag; everything inside the 3:4 profile-grid crop (y 240–1680). Chips never inherit the caption shadow (it smeared the pink chip).
- After the challenge, a "이렇게 써 보세요 ✍️" card with 4 example sentences (music-only gap, one pop each). Yellow bus → Joy's real website screen recording in a phone frame.
- Update (Joy, 11 Dec): no music in the mix (Joy adds her own). Early teaser at 2–6.7 s: a blurred example card with "🎁 끝까지 보면 바로 쓰는 문장 4개!" so people watch to the end. "What 성인 영유 looks like": Joy's own three KakaoTalk 공지방 screens (Day 1 class video, 간식 시간 + Mark's reply, Mark's Goodnight Story voice note), shown big and scrolling under "📱 성인 영유는 카톡으로 이렇게 와요", marked 예시 화면; stickers step away there and nobody pops up between scenes.

## Small talk "3 lines, 30 seconds" + 성인 영유 1기 last-seat CTA (Mark, 13 Dec 2026)
`remotion/src/SmallTalk.tsx`, `projects/2026-12-smalltalk/` (build_plan.py, mix.py, export.sh). Approved as v4; package in `exports/instagram/smalltalk/`.
- Hook: "스몰토크" bursts out of Mark's mouth as a comic pop. The owner's music (loud between lines, effects on its beat); the comment word '저요' shows in the CTA even though it isn't said; no DAY badge.
- Background: calm pastel gradient per section, never a sunburst ("a little garish").
- Never show where the clip is cut at Mark's arms: full width (slightly over-scaled) when he is big.
- While teaching, Mark is a small cut-out in the bottom-left corner with a white outline and a faded inner edge. No circle bubble.
- Smoothness (Mark: "very glitchy", "smooth it out"):
  - Render Remotion with one tab per process (`--concurrency=1`). For speed, run 4 such processes on frame ranges, never 4 tabs in one render.
  - Clean the matte (hole fill, 3-frame median).
  - No bounce on Mark.
  - Every jump cut crossfades over 5 frames.
  - No freeze-holds shorter than 0.3 s.
  - Never freeze on a motion-blurred frame.
- English subtitles: 40 px white on a navy pill, words lighting up yellow (thin outlined text on pastel was hard to read).
- Yellow bus with 11 students and one flashing empty seat, "빵빵" horn (CC0), "딱 1자리 남음!".

## Brand-intro reel, pinned (Joy, 14–15 Dec 2026)
- Joy: the brand films lacked people, a hook and a CTA. The pinned 32 s intro reel is cut only from lines Mark and Joy really said (`projects/2026-12-brand-intro/`), in the ★ proven caption style.
- Hook (Joy: "초반 훅을 잘 잡아줘", then "이 부분이 매력적이지 않아" about a generic "영국 원어민 × 영유 선생님 / 뭐가 다를까?"): open on the greeting only (~3 s), and put the headline on screen from frame 0 as bold Black Han Sans on a navy band plus a cream band. Joy picked the USP line: "**원어민 발음**은 영국 선생님이 / **한국어 설명**은 영유 선생님이". A hook should state what only we offer, not describe us or ask a vague question.
- Update (Joy, 15 Dec): back to the draft headline (white Do Hyeon, mint keywords): "영국 원어민 × 영유 선생님 / 둘이 같이 가르치면 뭐가 다를까? 🤔". No picture-book content in this reel (Mark's "Look, it's a bear", Book One, "아이는 → 그림책" all removed); it is about 성인 영유 only.

### 내 하루 영어 reel (15 Dec 2026, Joy approved)
- Same caption editing as the 1기 reel, new colours (pastel yellow keywords, lilac / pink / mint boxes). `remotion/src/MomEnglish.tsx`, `projects/2026-12-mom-english/`.
- Cover: big three-line title over the chest plus a "🇬🇧 무료 자료 제공 🎁" box (Joy: readable at a glance from the profile grid; show the UK flag and the free material).
- When Mark is named, show his photo with the "Mark T 🇬🇧 / 20년 교육 경력" tag. Mom is labelled "영어 왕초보 엄마 🔰" (not "우리 엄마 💗").
- Kids' English in handwriting, left and right of the head; Kakao quotes as real yellow/white bubbles with a "카톡" ding.
- Real free stock video (Mixkit) behind a cut-out is OK when Joy asks for it (혼잣말 reel, 12 Dec): fill the matte's holes and hold thin fingers steady (`projects/2026-12-honjatmal/fix_matte.py`), white sticker outline.

## Travel English game series (Joy, 21 Dec 2026)
- "여행 영어 게임": one stage per reel (EP1 입국심사, then 카페, 식당, a final recap). Plan and storyboard: `projects/2026-12-travel-game/`.
- Animated, not filmed: Joy and Mark T 🇬🇧 are original pixel "minimi"-style avatars drawn from their brand photos (`projects/2026-12-travel-game/minimi.py`; Joy long straight hair, Mark short hair with an officer cap). Never use Cyworld's or any other game's art. This series is the one exception to "always show Mark's photo". Only voices are recorded.
- Every move makes a game sound (steps, jumps, cursor, items, coins, gauge up/down, boss alarm, stamp, fanfare). SFX are synthesised 8-bit sounds made on the Mac, never copied from games.
- Big words, HUD and the cover use the pixel font Galmuri (OFL, `remotion/public/fonts/Galmuri11*.woff2`, licence `Galmuri-OFL.txt`); captions stay Pretendard. The cover title is game-style, not "여행 영어는 시험 아니고 게임이에요" (Joy found it weak).
- No DAY number, no "출간까지 매일 업로드" line and no "DAY N+1" in these reels. The end card says "팔로우하고 STAGE 2 같이 봐요!" with "NEXT STAGE ▶ …".
- Make it feel like a real game: a 자신감 gauge, item slots (cheat phrases), a boss HP bar, LV UP / EXP pops, a stage-select map, game-style SFX. Never copy GTA's type or screens.
- Music: the owner's own original 8-bit soundtrack (Joy, 21 Dec 2026), from the artifact https://claude.ai/artifact/4VXznmahZCQbq4kJinee8K (EP1_full_40s.mp3 plus loops and stings for later episodes). Joy chose it, so it overrides the Music source rule for this series. No real game soundtracks.
- Pixel logo for this series: `projects/2026-12-travel-game/bearjoy-pixel-logo.png` (mark: `bearjoy-pixel-mark.svg`, drawn by `pixel_logo.py` from the brand bear, hat and butterfly). Use it on the end card instead of the painted logo.
- British English (holiday). Share line: "여행 가는 친구한테 보내주세요".

## Small-talk DM cards + lead reel (Joy, 23 Dec 2026) — `projects/2026-12-smalltalk-cards/`
- DM cards for Instagram commenters carry Bear & Joy branding only (no 어른이 영유), with the pixel minimi characters instead of our faces (`projects/2026-12-adult-yeongyu/make_smalltalk_cards.py`).
- "성인 영유 첫 번째 소개 영상" = the ★ proven reel (blue-striped cardigan, wood wall): its three caption layers (box chip, main, point note in another font) are the reference, not the AdultLux reel. Fonts and keyword colours may change per scene so it never gets dull.
- Pure white background asked for: palm, fingers and mic must be cut out cleanly (`white.py`: wall plate + warm/dark mask on top of the matte).
- When her tone drops after an energetic hook, change the scene there (colour wipe into a pixel skit). Avatars of Mark and Joy ask and answer; Mark speaks English.
- A freebie is shown scrolling in a phone with its sentences pixelated.
- v2 feedback (Joy): jump cuts made captions unreadable, so keep her own pauses and let two-line captions stay up; no colour-panel wipe with a word on it, and no white dip either (it washed out her face, v4): plain cuts. Flat pink/blue/yellow outlined bubbles and flat yellow titles looked 촌스러워: use pearl/ivory bubbles with a soft shadow and Playfair italic, and a champagne-blush-lilac gradient on the title keyword. In the "외국인을 만나면" part, English speech bubbles only, no avatars. Music for this reel: her own lo-fi track (`audio/lofi.mp3`, git-ignored).
- v3 (Joy): on pure white the pearl bubbles vanished, so English bubbles are pastel blue with navy Playfair italic; the hook/thumbnail keyword "여기 주목" is handwritten Gaegu in soft pink (#FFC9E4), thickened and tightly spaced (replaces the gradient).
- v5 (Joy): no whoosh sound on scene changes. Thumbnail and opening: no English bubbles; "영어" in white with a thin pink outline and glow; the freebie shown as two small cards with a pastel-blue "무료 자료 🎁" label.
- v6 (Joy): the pink outline on "영어" was 별로; it is plain pastel blue (#A9D8FF), no outline.

## Travel word card (Joy, 23 Dec 2026) — `projects/2026-12-travel-words/`
- The DM freebie for the "해외에서 잘 안 통하는 단어 7개" reel: not the small-talk card style but travel-themed, and ONE image, a boarding pass (1080x1920) with each word, an example sentence, Korean and pronunciation. Do not strike the Konglish through (unreadable); mark it with ❌.
- The reel (`projects/2026-12-travel-words/`, `TravelWords.tsx`): two Joys side by side on ONE pure white background (Joy: "아예 흰 바탕으로, 배경색 같도록"). Left says the Konglish, right the English, then Mark's example with a small photo (never his "one, two"). Whoever is not speaking stands still and listens. Comment keyword: "카드".
- Reel ending: only pink Joy, centred (Joy). All ending text and the card sit inside y 300-1450.

### Repeat after Mark (Joy, 24 Dec 2026, travel words reel)
- Word reels can end with a repeat-after-me part. Listening: Mark's face large, his voice and the English word. Repeating: the Korean reading large, stressed syllable in pink. Example: `projects/2026-12-travel-words/`.
- Joy's face should look bright and fresh, never green. When two takes sit side by side, match the darker or greener one to the better one (`GRADE` in that project's `build.py`).

### Christmas message reel (Joy, 25 Dec 2026)
- Emotional greeting format: Joy asks a warm question, Mark's voice reads the lines as a letter that writes itself and scrolls, Joy ends by asking viewers to send the video on. No teaching, no comment keyword. Example: `projects/2026-12-christmas/` (drawn room behind Joy, music box "Silent Night" synthesised in the repo).
- A plain wall behind Joy makes a clean seasonal background possible. Check every frame where her hand waves.

### List-style information reel (Joy, 28 Dec 2026, "그럴 수도 있지")
- Keep the real filmed background. No drawn rooms, pasted bear or floating emoji: Joy said it looks like AI.
- Type copied from Joy's reference (all three looks together): (1) slim white gothic with a soft dark shadow (Pretendard Bold, scaleX .7), (2) mint (#A8F0B4) box with slim black type, plus a round mint number, (3) mint handwriting for every caption (Gaegu Bold; she compared it with Kyobo Handwriting 2025 and preferred Gaegu).
- The top label shows the Korean reading in brackets under the English phrase, in mint Kyobo Handwriting 2025 with a soft shadow: (잇 해픈즈), (페어 이너프), (아이 겟 댓). Joy tried deep pink and chose mint.
- Cover and hook title: large tall cream (#FFF1A6) and white type with a black outline. Template: `remotion/src/ItHappens.tsx`.
- Layout (Joy chose it over a plain wall and a mint border): solid deep green page (#1F4A3C), title and phrase label on the green, Joy in a rounded window below (x 44-1036, y 710-1856). Name tags (친구 / 나) sit beside the Korean line, never on her mouth.
- Sticker version (Joy, 29 Dec 2026, "아쉽다~"): Joy cut out with a white outline, popping out of a rounded sky-blue panel (#A9CBEE) on a cream page (#F7F2E8); Oxford blue (#002147) only for text and tabs. White top box = situation tab, English, Korean reading; dialogue box (friend white, me pale blue) with the meaning as separate text under it. Rejected as dated: neon mint on navy, squeezed type with black outline, yellow titles, outlined captions, saying the title twice. Final (approved): all text boxes square-cornered and slim, a gap between the two caption strips, only the photo panel is rounded; cover and first screen identical ("Bear & Joy" small on top, "아쉽다~" hand-drawn wobbly lettering, slim gothic question in SemiBold, small navy box "필수 문장 3개"); a chime 0.25 s before each key phrase, about as loud as the voice or softer; sky panel right to the last wave. Captions in handwriting (Gaegu until 온글잎 새하얀체 is installed; 배민 꾸불림체 is the title style she likes).

### Mark's 성인 영유 recruitment reel (Joy, approved 30 Dec 2026)
- Mark is cut out on sky blue (#AECCE6, mulberry paper) for the whole video, so his room never shows. No spin or pull-back: they reveal the cut edge of the coat. End before a fast wave; blurred hands do not cut cleanly.
- Hook: a real class scene on top, caption in the middle, Mark below; cover = first frame. Class scenes are stills from the finished lesson videos, never promo cards.
- Captions never cross his hair: text fades out first, then he moves. Small 어른이영유 blocks top-right as the programme logo throughout.
- Do Hyeon captions, mint keywords, pink/mint chips as in the ★ proven reel; on sky blue, navy text with white keywords. Template: `remotion/src/YeongyuMark.tsx`, cut-out: `projects/2026-12-yeongyu-mark/cutout.py`.

### Mark's phrase reel, "애매하다~" (Joy, approved 2 Jan 2027)
- Same sticker layout as Joy's "아쉽다~", but the page is Oxford blue (#002147) instead of cream for Mark. Sky panel and tabs (#A9CBEE, navy type), cream title and subtitles, white boxes.
- Mark speaks English: Korean handwriting strip plus a small English subtitle (40 px) between the box and his hair, never on his face. The box shows "애매하다 = ?" until he says the phrase.
- Template: `remotion/src/Tricky.tsx`, `projects/2027-01-tricky/` (captions.txt, build.py, sticker.py, render.sh). render.sh bundles with a small `--public-dir`; a full bundle copies 7 GB and filled the disk.
