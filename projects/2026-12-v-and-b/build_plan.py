# V vs B mirror challenge reel (owner, 1 Dec 2026). Mark's footage → jump-cut timeline (pauses ≤ 0.18 s, BRAND.md DAY 35),
# Korean captions with English words lighting up, B/V mouth cards, mirror frame, pair board, karaoke challenge, save + follow end card.
# Writes remotion/src/vbmirror.json and work/plan.json (for mix.py).   usage: python3 build_plan.py [DAY]
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{HERE}/../..')
FPS = 30; DAY = sys.argv[1] if len(sys.argv) > 1 else ''
words = json.load(open(f'{ROOT}/raw-footage/vb/markw.json'))['transcription']
W = [(s['offsets']['from'] / 1000, s['offsets']['to'] / 1000, s['text'].strip()) for s in words if s['text'].strip()]
W = sorted(W + [(57.62, 58.2, 'Follow')]) ; W = [x for x in W if x[0] < 61.75]   # whisper dropped 'Follow'; 'Good luck' is cut

# scripted part only: from "Is it very or berry?" to "…next mirror practice." (the unscripted warm-up pairs and "Good luck" are left out)
A, B = 5.62, 61.90
SIL = [(2.108, 2.43), (3.604, 3.995), (11.784, 12.095), (14.518, 14.859), (18.026, 18.407), (19.172, 19.572), (20.530, 21.020),
       (21.411, 21.783), (23.739, 24.077), (24.180, 24.515), (26.991, 27.420), (30.891, 31.325), (33.290, 33.731), (36.969, 37.310),
       (38.122, 38.555), (39.049, 39.574), (40.010, 40.566), (41.001, 41.459), (41.907, 42.367), (42.805, 43.302), (43.866, 44.416),
       (45.581, 46.123), (48.898, 49.203), (51.951, 52.302), (58.905, 59.240)]
KEEP = 0.18
segs = []; a = A
for s, e in SIL:
    if s < A or e > B or e - s <= KEEP: continue
    segs.append([a, s + KEEP / 2]); a = e - KEEP / 2
segs.append([a, B])
# output time of a source time
def out_t(t):
    acc = 0
    for s, e in segs:
        if t < s: return acc
        if t <= e: return acc + t - s
        acc += e - s
    return acc
speech_end = out_t(B)
cuts = []; acc = 0
for s, e in segs:
    cuts.append(dict(src=round(s, 3), start=round(acc * FPS), frames=round((e - s) * FPS))); acc += e - s
# fix rounding so cut frames tile exactly
for i in range(len(cuts) - 1): cuts[i]['frames'] = cuts[i + 1]['start'] - cuts[i]['start']

FIX = {42.09: 'vote.'}   # whisper heard the second 'vote' as 'boat'
def words_in(s, e): return [dict(w=FIX.get(round(a, 2), w), t=round(out_t(a), 3)) for a, b, w in W if s - 0.05 <= a < e]
# captions: (source start, source end, Korean, English, highlighted Korean word)
CAP = [
    (5.62, 7.70, 'very일까요, berry일까요?', 'Is it very or berry?', 'very'),
    (7.70, 12.30, '똑같이 들린다면, 이 영상은 당신을 위한 거예요!', 'And if they sound the same when you say them, then this video is for you.', '당신'),
    (12.30, 18.30, '한국어엔 V 소리가 없어서, 대부분 둘 다 B로 말해요', 'Korean doesn’t have a V sound, so most of you use the B sound for both.', 'V 소리'),
    (18.30, 21.00, '쉽게 고쳐요! 거울을 준비하세요', 'Easy fix, grab a mirror.', '거울'),
    (21.00, 25.50, 'B: 입술을 붙였다가, 팝!', 'B, lips together, then pop. B, b, berry.', '팝!'),
    (25.50, 31.70, 'V: 윗니를 아랫입술에 살짝, 그리고 진동~', 'V, top teeth gently on your bottom lip and buzz. Very.', '진동~'),
    (31.70, 36.60, '거울 속, 윗니가 입술 위에 보여야 해요', 'In the mirror you should see your teeth on your lip.', '윗니'),
    (36.60, 42.90, '이제 번갈아 해봐요!', 'Now switch.', '번갈아'),
    (42.90, 45.60, '거울 챌린지!', 'Your mirror challenge:', '챌린지'),
    (45.60, 48.95, '“곰의 제일 좋은 조끼는 아주 파래요”', 'Bear’s best vest is very blue.', '파래요'),
    (48.95, 52.40, '세 번! 천천히, 그다음 빠르게', 'Say it three times, slowly, then fast.', '세 번'),
    (52.40, 55.60, '작은 변화가 큰 차이를 만들어요', 'It’s a small change but makes a big difference', '큰 차이'),
    (55.60, 57.50, '완벽하지 않아도 괜찮아요', 'and it doesn’t have to be perfect.', '괜찮아요'),
    (57.50, 61.90, '팔로우하고 저장해서, 다음 거울 연습 때!', 'Follow and save this for your next mirror practice.', '저장'),
]
caps = []
for s, e, ko, en, hi in CAP:
    caps.append(dict(s=round(out_t(s), 3), e=round(out_t(e), 3), ko=ko, en=en, hi=hi, words=words_in(s, e)))
ev = lambda kind, s, e, **k: dict(kind=kind, s=round(out_t(s), 3), e=round(out_t(e), 3), **k)
EVENTS = [
    ev('hook', 5.62, 12.30),                                   # very ≠ berry, behind Mark's head
    ev('nov', 12.30, 18.30),                                   # 한국어 V ❌ → ㅂ
    ev('mirror', 18.40, 42.90),                                # hand-mirror frame while practising
    ev('mouthB', 21.00, 25.50, pop=round(out_t(23.30), 3)),    # lips together → pop
    ev('mouthV', 25.50, 37.10, buzz=round(out_t(30.58), 3), check=round(out_t(31.87), 3)),
    ev('pairs', 37.10, 42.90, items=[[round(out_t(38.29), 3), 'berry', 'b'], [round(out_t(38.88), 3), 'very', 'v'], [round(out_t(40.40), 3), 'best', 'b'],
                                      [round(out_t(40.97), 3), 'vest', 'v'], [round(out_t(41.33), 3), 'boat', 'b'], [round(out_t(42.09), 3), 'vote', 'v']]),
    ev('challenge', 42.90, 52.40, sent=[dict(w=w, t=round(out_t(a), 3)) for a, b, w in W if 45.6 <= a < 48.9],
       three=[round(out_t(49.63), 3)]),
    ev('close', 52.40, 61.90, save=round(out_t(58.25), 3), follow=round(out_t(57.6), 3)),
    ev('teaser', 5.62, 42.90, at=round(out_t(42.97), 3)),     # "🪞 끝까지: 거울 챌린지" progress pill until the challenge
]
END = 4.5   # owner: bigger CTA + Kakao channel line
total = round((speech_end + END) * FPS)
plan = dict(fps=FPS, frames=total, speechEnd=round(speech_end, 3), day=DAY, cuts=cuts, captions=caps, events=EVENTS)
json.dump(plan, open(f'{ROOT}/remotion/src/vbmirror.json', 'w'), ensure_ascii=False, indent=1)
os.makedirs(f'{HERE}/work', exist_ok=True); json.dump(plan, open(f'{HERE}/work/plan.json', 'w'), ensure_ascii=False, indent=1)
print(f'speech {speech_end:.2f} s + end {END} s = {total / FPS:.2f} s, {len(cuts)} cuts')
for c in caps:
    d = c['e'] - c['s']; n = len(re.sub(r'[^가-힣]', '', c['ko']))
    print(f"{c['s']:6.2f} {d:4.1f}s {n / d:4.1f}/s {c['ko']}{'  <-- fast' if n / d > 6.5 or d < 1.2 else ''}")
