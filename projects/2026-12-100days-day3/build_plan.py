# 100일 영어 book reel built on DAY 3 (owner, 3 Dec 2026): "Let me teach you real British English in 30 seconds".
# Clock pops above Mark's raised hand on "put 30 seconds on the clock" (WOW), then counts 30 → 0 in the corner; the book's own
# Day 3 page crops illustrate each line; book cover + "comment BEAR → 50% off the digital edition" + link in bio CTA.
# Writes remotion/src/bookday3.json and work/plan.json.   usage: python3 build_plan.py [DAY]
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{HERE}/../..')
FPS = 30; DAY = sys.argv[1] if len(sys.argv) > 1 else ''
words = json.load(open(f'{ROOT}/raw-footage/100days/markw.json'))['transcription']
W = [(s['offsets']['from'] / 1000, s['offsets']['to'] / 1000, s['text'].strip()) for s in words if s['text'].strip()]
FIX = {50.54: 'from'}                                   # whisper heard "from me" as "for me"
W = [(a, b, FIX.get(round(a, 2), w)) for a, b, w in W]

A, B = 0.42, 58.33                                      # start on "let me teach you" (drop the opening "Okay,")
SIL = [(20.3146, 20.7563), (23.7423, 24.043), (28.5851, 28.8863), (31.0609, 31.4772), (41.6571, 42.2005)]
KEEP = 0.18
segs, a = [], A
for s, e in SIL:
    if e - s > KEEP: segs.append([a, s + KEEP / 2]); a = e - KEEP / 2
segs.append([a, B])
def out_t(t):
    acc = 0
    for s, e in segs:
        if t < s: return acc
        if t <= e: return acc + t - s
        acc += e - s
    return acc
speech_end = out_t(B)
cuts, acc = [], 0
for s, e in segs: cuts.append(dict(src=round(s, 3), start=round(acc * FPS), frames=round((e - s) * FPS))); acc += e - s
for i in range(len(cuts) - 1): cuts[i]['frames'] = cuts[i + 1]['start'] - cuts[i]['start']
o = lambda t: round(out_t(t), 3)
def words_in(s, e): return [dict(w=w, t=o(a)) for a, b, w in W if s - 0.05 <= a < e]

CAP = [  # (source start, end, Korean, English, highlighted Korean word)
    (0.42, 5.20, '30초 만에 진짜 영국 영어 알려드릴게요', 'Let me teach you real British English in 30 seconds.', '30초'),
    (5.20, 9.60, '끝까지 보세요! 시계에 30초 올려요 ⏱', 'So stay till the end, and let’s put 30 seconds on the clock.', '끝까지'),
    (9.60, 14.25, '붐비는 카페에서 한국 분들이 자주 하는 말', 'Okay, in a busy café, Koreans often ask, “Is here empty?”', '자주'),
    (14.25, 20.10, '영어에선 장소가 아니라 자리를 물어요', 'But in English, we don’t ask if the place is empty. We ask about the seat.', '자리'),
    (20.10, 25.80, '이렇게 말해요: 여기 자리 있나요?', 'So say, “Is anyone sitting here?” Or, “Is this seat free?”', '여기 자리 있나요?'),
    (25.80, 30.90, '모르는 사람 옆이라면 더 공손하게', 'Next to a stranger, be extra polite: “Do you mind if I sit here?”', '더 공손하게'),
    (30.90, 34.65, '그냥 “I sit here.”는 명령처럼 들려요!', 'But never just “I sit here.” That sounds like an order.', '명령'),
    (34.65, 41.66, '챌린지! 카페에서 의자를 가리키며 말해 보세요', 'Your challenge: next time you’re in a café, point at the chair and say, “Sorry, is anyone sitting here?” Great.', '챌린지!'),
    (42.20, 46.50, '오늘 문장은 새 책 『100일 영어』 3일차!', 'That’s Day 3 from our new book, 100 Days of English.', '100일 영어'),
    (46.50, 51.95, '하루 한 문장, 진짜 영국 영어, 페이지마다 30초 영상', 'One sentence a day, real British English, with a 30-second video from me on every page.', '30초 영상'),
    (51.95, 54.65, '디지털 · 종이책 지금 나왔어요!', 'Out now in digital and paperback.', '지금'),
    (54.65, 58.33, '링크는 프로필에! 팔로우하고 저장하세요', 'For more, the link is in our bio. Follow and save.', '프로필'),
]
caps = [dict(s=o(s), e=o(e), ko=ko, en=en, hi=hi, words=words_in(s, e)) for s, e, ko, en, hi in CAP]
ev = lambda kind, s, e, **k: dict(kind=kind, s=o(s), e=o(e), **k)
EV = [
    ev('hook', 0.42, 9.0),
    ev('clock', 9.05, 41.9, dock=o(9.9), start=o(9.9), hand=[765, 470]),      # pops above the raised hand, docks, counts 30 → 0
    ev('mistake', 12.85, 19.9, stamp=o(13.45), seat=o(18.45)),
    ev('line', 20.2, 25.8, hl=o(20.82), free=o(23.68)),
    ev('ladder', 25.85, 34.65, polite=o(28.86), order=o(32.34)),
    ev('challenge', 34.65, 41.66, say=o(39.55), great=o(41.72)),
    ev('book', 42.2, 54.65, title=o(44.74), chips=o(46.54), out=o(52.0)),
    ev('cta', 54.65, 58.33, bio=o(55.48), follow=o(57.02), save=o(57.78)),
]
END = 5.0
plan = dict(fps=FPS, frames=round((speech_end + END) * FPS), speechEnd=round(speech_end, 3), day=DAY, cuts=cuts, captions=caps, events=EV)
json.dump(plan, open(f'{ROOT}/remotion/src/bookday3.json', 'w'), ensure_ascii=False, indent=1)
os.makedirs(f'{HERE}/work', exist_ok=True); json.dump(plan, open(f'{HERE}/work/plan.json', 'w'), ensure_ascii=False, indent=1)
print(f'speech {speech_end:.2f} s + end {END} s = {plan["frames"] / FPS:.2f} s, {len(cuts)} cuts')
for c in caps:
    d = c['e'] - c['s']; n = len(re.sub(r'[^가-힣]', '', c['ko']))
    print(f"{c['s']:6.2f} {d:4.1f}s {n / d:4.1f}/s {c['ko']}{'  <-- fast' if n / d > 6.5 or d < 1.2 else ''}")
