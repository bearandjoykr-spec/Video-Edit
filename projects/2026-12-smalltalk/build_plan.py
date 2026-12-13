# Small-talk reel for 성인 영유 1기 (owner, 13 Dec 2026): "Small talk. Three lines, 30 seconds." Mark is cut out (white wall) and
# set on a lively background; "스몰토크" pops out on his first words; every phrase starts ON the owner's music beat grid
# (sections on full beats with a music swell before them, other phrases on half beats); the three lines are the book's own
# Week 3 lines; yellow 성인 영유 bus with 11 students + beep beep on "Class 1"; comment / link-in-bio CTA.
# Writes remotion/src/smalltalk.json and work/plan.json.   usage: python3 build_plan.py [DAY]
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{HERE}/../..')
FPS = 30; DAY = sys.argv[1] if len(sys.argv) > 1 else ''
C = json.load(open(f'{ROOT}/raw-footage/smalltalk/chunks.json'))            # speech chunks (source seconds) from the footage
BEATS = json.load(open(f'{HERE}/music/beats.json'))                           # librosa beat times of the owner's track
M0 = 2.67 - 0.20                                                               # music time at reel 0: the track's hit at 2.67 s lands on "Small talk"
grid_full = [b - M0 for b in BEATS if b - M0 >= 0]
grid_half = sorted(grid_full + [(a + b) / 2 for a, b in zip(grid_full, grid_full[1:])])

# phrases: (chunk indices, English as spoken, grid, min gap before, section tag)
P = [
    ([0], 'Small talk.', 'full', 0.0, 'hook'),
    ([1, 2], 'Three lines, 30 seconds. Let’s go!', 'full', 0.45, 'hook2'),
    ([3], 'One.', 'full', 0.40, 'n1'),
    ([4], 'To start a chat:', 'half', 0.10, 'n1b'),
    ([5], 'Lovely weather, isn’t it?', 'full', 0.15, 'l1'),
    ([6, 7, 8], 'In Britain, we open with the weather.', 'half', 0.15, 'e1a'),
    ([9, 10, 11], 'Rain or shine, it works.', 'half', 0.10, 'e1b'),
    ([12], 'Two.', 'full', 0.40, 'n2'),
    ([13], 'To keep it going:', 'half', 0.10, 'n2b'),
    ([14], 'How’s your day going?', 'full', 0.15, 'l2'),
    ([15], 'Friendlier than “How are you?”', 'half', 0.15, 'e2a'),
    ([16, 17], 'and you’ll get a real answer.', 'half', 0.10, 'e2b'),
    ([18], 'Three.', 'full', 0.40, 'n3'),
    ([19, 20], 'To leave politely:', 'half', 0.10, 'n3b'),
    ([21, 22], 'It was lovely chatting with you.', 'full', 0.15, 'l3'),
    ([23], 'Say it with a smile,', 'half', 0.15, 'e3a'),
    ([24], 'and you’ll be remembered.', 'half', 0.10, 'e3b'),
    ([25], 'Start,', 'full', 0.40, 'r1'),
    ([26], 'keep going,', 'full', 0.05, 'r2'),
    ([27], 'finish.', 'full', 0.05, 'r3'),
    ([28], 'That’s small talk, done!', 'full', 0.10, 'done'),
    ([29, 30], 'Want to practise these with me, live?', 'full', 0.45, 'live'),
    ([31], 'There is only one place left', 'full', 0.15, 'one'),
    ([32], 'in Class 1 of our 영유,', 'half', 0.10, 'bus'),
    ([33], 'our English kindergarten for adults.', 'half', 0.10, 'kinder'),
    ([34], 'One seat.', 'full', 0.15, 'seat'),
    ([35], 'When it’s gone, it’s gone.', 'half', 0.10, 'gone'),
    ([36], 'Comment below', 'full', 0.15, 'comment'),
    ([37], 'and link in our bio, before someone else takes it.', 'half', 0.10, 'bio'),
    ([38], 'Take care, bye!', 'full', 0.15, 'bye'),
]
IN_GAP = 0.14                                         # pause kept between chunks inside one phrase
place = {}                                            # chunk index -> out time of its start
ph = []                                               # phrases with out times
t_end = 0.0
for k, (idx, en, grid, gap, tag) in enumerate(P):
    g = grid_full if grid == 'full' else grid_half
    t0 = 0.20 if k == 0 else next(x for x in g if x >= t_end + gap - 1e-6)
    t = t0
    for i in idx:
        place[i] = t; t += C[i][1] - C[i][0] + IN_GAP
    t_end = t - IN_GAP
    ph.append(dict(tag=tag, en=en, s=round(t0, 3), e=round(t_end, 3), idx=idx))
T = {p['tag']: p for p in ph}
speech_end = t_end
END = 3.6                                             # CTA hold after "bye" (bus drives off, music up)
total = speech_end + END

# video cuts: each chunk's picture runs from the middle of the gap before it to the middle of the gap after it; where the
# footage has less silence than the reel needs, the last quiet frame is held (freeze)
order = sorted(place); cuts = []
bounds = [0.0] + [(place[a] + C[a][1] - C[a][0] + place[b]) / 2 for a, b in zip(order, order[1:])] + [total]
for n, i in enumerate(order):
    a, b = bounds[n], bounds[n + 1]
    lo = C[order[n - 1]][1] + 0.02 if n else 0.0                      # earliest usable source time (after the previous chunk's speech)
    hi = C[order[n + 1]][0] - 0.02 if n + 1 < len(order) else 59.95   # latest usable source time
    src_a = C[i][0] - (place[i] - a); src_b = C[i][0] + (b - place[i])
    pre = max(0.0, lo - src_a); post = max(0.0, src_b - hi)
    # a hold shorter than 0.3 s reads as a stutter: let the footage run on instead (a few frames of the neighbouring take)
    if pre < 0.3: lo, pre = min(lo, src_a), 0.0
    if post < 0.3 and n + 1 < len(order): hi, post = max(hi, src_b), 0.0
    if pre > 1 / FPS: cuts.append(dict(start=a, end=a + pre, src=lo, freeze=True))
    cuts.append(dict(start=a + pre, end=b - post, src=max(src_a, lo)))
    if post > 1 / FPS: cuts.append(dict(start=b - post, end=b, src=hi, freeze=True))
for c in cuts: c['f0'] = round(c['start'] * FPS); c['f1'] = round(c['end'] * FPS)
cuts = [dict(start=c['f0'], frames=c['f1'] - c['f0'], src=round(c['src'], 3), **({'freeze': True} if c.get('freeze') else {})) for c in cuts if c['f1'] > c['f0']]
voice = [dict(src=round(C[i][0] - 0.03, 3), dur=round(C[i][1] - C[i][0] + 0.09, 3), at=round(place[i] - 0.03, 3)) for i in order]

def words(tag):                                       # word times spread over the phrase's chunks by letter count
    p = T[tag]; ws = p['en'].split(); out = []
    spans = [(place[i], C[i][1] - C[i][0]) for i in p['idx']]; tot = sum(d for _, d in spans)
    n = sum(len(w) for w in ws); acc = 0
    for w in ws:
        pos = acc / n * tot; acc += len(w)
        for s, d in spans:
            if pos <= d + 1e-6: out.append(dict(w=w, t=round(s + pos, 3))); break
            pos -= d
    return out

CAP = [  # (first tag, last tag, Korean, highlighted word, show English?)
    ('hook2', 'hook2', '딱 3문장, 30초면 끝! 가보자고 🚀', '3문장', True),
    ('n1', 'n1b', '하나! 말을 걸 때', '말을 걸 때', True),
    ('e1a', 'e1a', '영국에선 날씨 얘기로 시작해요', '날씨', True),
    ('e1b', 'e1b', '비가 와도 맑아도 OK!', 'OK!', True),
    ('n2', 'n2b', '둘! 대화를 이어갈 때', '이어갈 때', True),
    ('e2a', 'e2a', '“How are you?”보다 훨씬 다정해요', '다정', True),
    ('e2b', 'e2b', '진짜 대답이 돌아와요', '진짜 대답', True),
    ('n3', 'n3b', '셋! 예의 바르게 마무리할 때', '마무리', True),
    ('e3a', 'e3b', '웃으며 말하면, 기억에 남아요 😊', '기억', True),
    ('live', 'live', '저랑 라이브로 연습하고 싶다면?', '라이브', True),
    ('one', 'bus', '성인 영유 1기, 딱 한 자리 남았어요!', '딱 한 자리', True),
    ('kinder', 'kinder', '어른을 위한 영어 유치원이에요', '영어 유치원', True),
    ('seat', 'gone', '딱 한 자리! 마감되면 끝이에요', '마감', True),
    ('bye', 'bye', '또 만나요, 바이! 👋', '바이', True),
]
caps = []
for a, b, ko, hi, en in CAP:
    i0, i1 = [p['tag'] for p in ph].index(a), [p['tag'] for p in ph].index(b)
    w = [x for p in ph[i0:i1 + 1] for x in words(p['tag'])]
    nxt = ph[i1 + 1]['s'] if i1 + 1 < len(ph) else total
    caps.append(dict(s=T[a]['s'], e=round(min(T[b]['e'] + 0.35, nxt - 0.03), 3), ko=ko, hi=hi, words=w))

LINES = [  # the three lines, word for word from 『하루 한 문장 100일 영어』 Week 3 (Day 15, 16, 21)
    dict(n=1, tag='l1', chip='말 걸기', en='Lovely weather, isn’t it?', pron='[러블리 웨더, 이즌잇↘]', ko='날씨 참 좋죠?', emoji='☀️'),
    dict(n=2, tag='l2', chip='이어가기', en='How’s your day going?', pron='[하우즈 유어 데이 고잉↘]', ko='오늘 하루 어떠세요?', emoji='💬'),
    dict(n=3, tag='l3', chip='마무리', en='It was lovely chatting with you.', pron='[잇 워즈 러블리 채팅 위드 유]', ko='이야기 나눠서 즐거웠어요.', emoji='👋'),
]
secs = []
for L, (ntag, nxt) in zip(LINES, (('n1', 'n2'), ('n2', 'n3'), ('n3', 'r1'))):
    secs.append(dict(L, s=T[ntag]['s'], say=T[L['tag']]['s'], sayEnd=T[L['tag']]['e'], e=round(T[nxt]['s'] - 0.12, 3), words=words(L['tag'])))
beats_out = [round(b, 3) for b in grid_full if b < total]
EV = dict(
    hook=dict(s=T['hook']['s'], sub=T['hook2']['s'], go=words('hook2')[-2]['t'], e=round(T['n1']['s'] - 0.1, 3)),
    clock=dict(s=T['n1']['s'], e=T['done']['e']),
    rain=dict(s=T['e1b']['s'], e=T['e1b']['e'] + 0.3),
    swap=dict(s=T['e2a']['s'], strike=words('e2a')[2]['t'], e=T['e2b']['e'] + 0.2),
    smile=dict(s=T['e3a']['s'], e=T['e3b']['e'] + 0.2),
    recap=dict(s=round(T['r1']['s'] - 0.1, 3), at=[T['r1']['s'], T['r2']['s'], T['r3']['s']], done=T['done']['s'], e=round(T['live']['s'] - 0.12, 3)),
    live=dict(s=T['live']['s'], e=round(T['one']['s'] - 0.05, 3)),
    bus=dict(s=round(T['one']['s'] + 0.1, 3), beep=T['bus']['s'], seat=T['seat']['s'], gone=T['gone']['s'], leave=round(T['comment']['s'] - 0.2, 3)),   # drives off (빵) as Mark comes back full size for the CTA
    cta=dict(s=T['comment']['s'], bio=T['bio']['s'], bye=T['bye']['s']),
)
plan = dict(fps=FPS, frames=round(total * FPS), speechEnd=round(speech_end, 3), day=DAY, m0=M0, beats=beats_out, cuts=cuts, voice=voice,
            captions=caps, sections=secs, ev=EV, phrases=[dict(tag=p['tag'], s=p['s'], e=p['e']) for p in ph])
json.dump(plan, open(f'{ROOT}/remotion/src/smalltalk.json', 'w'), ensure_ascii=False, indent=1)
os.makedirs(f'{HERE}/work', exist_ok=True); json.dump(plan, open(f'{HERE}/work/plan.json', 'w'), ensure_ascii=False, indent=1)
print(f'speech {speech_end:.2f} s + end {END} s = {total:.2f} s; {len(cuts)} cuts ({sum(1 for c in cuts if c.get("freeze"))} holds); lesson {T["done"]["e"] - T["n1"]["s"]:.1f} s')
for p in ph: print(f"  {p['s']:6.2f}-{p['e']:6.2f} {p['tag']:8} {p['en']}")
for c in caps:
    d = c['e'] - c['s']; n = len(re.sub(r'[^가-힣]', '', c['ko']))
    print(f"{c['s']:6.2f} {d:4.1f}s {n / d:4.1f}/s {c['ko']}{'  <-- fast' if n / d > 6.5 or d < 1.2 else ''}")
