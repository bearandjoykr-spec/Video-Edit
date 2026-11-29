# "Real British English in the new Harry Potter" — plan builder (owner, 29 Nov 2026).
# Mark (matte) is composited over full 9:16 trailer scenes; quiz freezes before each reveal; score counter; pen-zap ending.
# Writes remotion/src/hpbritish.json, background stills into remotion/public/hpbritish/, and work/segments.json for mix.py.
# usage: python3 build_plan.py [D-number]
import json, os, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
RAW = f'{ROOT}/raw-footage/hp'
PUB = f'{ROOT}/remotion/public/hpbritish'
os.makedirs(PUB, exist_ok=True)
FPS = 30
DN = int(sys.argv[1]) if len(sys.argv) > 1 else 25          # Christmas Countdown D-n (posting date → 25 Dec)

# trailers are 2.39:1 inside 16:9 (active rows 104..976); cx = horizontal centre of the 9:16 crop (0..1), keyed in source seconds
TR = {'t1': f'{RAW}/t1.mp4', 't3': f'{RAW}/t3.mp4'}
S = []   # segments in order
def film(src, a, b, cx, ko, en, **k): S.append(dict(kind='film', src=src, a=a, b=b, cx=cx, ko=ko, en=en, **k))
def mark(a, b, ko, en, **k): S.append(dict(kind='mark', a=a, b=b, ko=ko, en=en, **k))
def quiz(phrase, n, d=0.85): S.append(dict(kind='quiz', phrase=phrase, n=n, d=d))

# opens with Mark's scripted intro (owner, 29 Nov 2026: "it should open with the script as agreed"), hook text on top,
# the Great Hall chant playing behind him
mark(3.27, 8.80, '새 해리포터가 이번 크리스마스에 나와요 / 완전 영국 그 자체예요!', 'The new Harry Potter is coming out this Christmas / and it couldn’t be more British.',
     hook=1, live=('t1', 0.30, 0.55), lines=[[3.27, 6.45], [6.45, 8.80]], bgFrom=('t1', 0.5, 0.55))
mark(9.25, 12.20, '공개 전에 이 표현 4개만 알아두세요!', 'Learn these four phrases before it comes out.', hook=2, live=('t1', 5.85, 0.55), bgFrom=('t1', 6.0, 0.55))
film('t1', 13.90, 16.90, [[13.9, 0.46], [14.75, 0.36], [16.6, 0.36], [16.9, 0.5]], '덤블도어 좀 이상해? / 응, 완전 off his rocker야', 'Is Dumbledore a bit mad? / Yep, totally off his rocker.', phrase=1)
quiz('off his rocker', 1)
mark(19.40, 23.35, '아빠 또 춤춰… 완전 엉뚱하다니까!', 'Dad’s dancing again. He’s off his rocker!', card=dict(n=1, en='off his rocker', ko='완전 엉뚱해!', sub='살짝 미친 듯 (재밌는 뜻)'), score=1)
film('t1', 46.30, 48.60, [[46.3, 0.40]], '크림 먹은 고양이 같네?', 'The cat that got the cream?', phrase=2)
quiz('the cat that got the cream', 2)
mark(34.15, 38.60, '만점? 아주 의기양양하네!', 'Full marks? Look at you, the cat that got the cream!', card=dict(n=2, en='the cat that got the cream', ko='아주 흐뭇~ 의기양양', sub='잘돼서 신난 얼굴'), score=2)
film('t1', 54.00, 56.90, [[54.0, 0.38]], '제임스랑 판박이예요', 'He is the spit of James.', phrase=3)
quiz('the spit of…', 3)
mark(57.10, 60.00, '엄마랑 완전 붕어빵이네!', 'You’re the spit of your mum!', card=dict(n=3, en='the spit of…', ko='판박이 · 붕어빵', sub='똑 닮았어!'), score=3)
film('t3', 25.00, 26.80, [[25.0, 0.56], [25.7, 0.56], [25.75, 0.45]], '야!', 'Oi!', phrase=4)
mark(63.75, 66.55, '야, 그거 내 과자야!', 'Oi, that’s my biscuit!', card=dict(n=4, en='Oi!', ko='야! · 어이!', sub='영국식 “야!”'), score=4, stamp=True)
film('t3', 136.90, 139.30, [[136.9, 0.47]], '아 진짜, 너희 둘은 책도 안 읽어?', 'Oh, come on — don’t you two read?')
mark(70.35, 75.35, '우린 같이 읽어요! / 그러면 영어가 살아나요', 'We do read together / and English comes alive.', lines=[[70.35, 72.70], [72.70, 75.35]])
mark(76.95, 83.55, '야! 우리 팔로우했어? / 해야 할 걸… / 안 하면 마법 걸어버린다!', 'Oi! Are you following us? / You’d better be… / or I’ll put a spell on you!',
     lines=[[76.95, 78.45], [78.45, 79.45], [79.45, 81.75]], zap=True, bgFrom=('t3', 139.9, 0.5))
S.append(dict(kind='end', d=3.3, laugh=[84.35, 86.85]))

# Mark's pen tip (source px, 1080x1920) during the flick, keyed by eye from 10 fps frames
TIP = [[82.5, 600, 400], [82.6, 480, 400], [82.7, 630, 380], [82.8, 735, 365], [82.9, 756, 345], [83.0, 780, 310],
       [83.1, 710, 290], [83.2, 650, 250], [83.3, 430, 250], [83.4, 380, 150], [83.55, 380, 120]]

def cx_at(keys, t):
    if len(keys) == 1 or t <= keys[0][0]: return keys[0][1]
    for (a, x), (b, y) in zip(keys, keys[1:]):
        if a <= t <= b: return x + (y - x) * (t - a) / max(b - a, 1e-6)
    return keys[-1][1]

def still(src, t, cx, name):   # a 1080x1920 crop of one trailer frame (for quiz freezes and Mark backdrops)
    out = f'{PUB}/{name}.jpg'
    sw = 872 * 1080 / 1920                                  # crop width in source px for 9:16 out of 872 rows
    x = min(max(cx * 1920 - sw / 2, 0), 1920 - sw)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', TR[src], '-frames:v', '1',
                    '-vf', f'crop={sw:.0f}:872:{x:.0f}:104,scale=1080:1920:flags=lanczos', '-q:v', '2', out], check=True)
    return f'hpbritish/{name}.jpg'

# lay out the timeline (frames)
t = 0; plan = []; last_film = None
for i, s in enumerate(S):
    d = s.get('d') or (s['b'] - s['a'])
    f0, n = round(t * FPS), max(1, round(d * FPS))
    e = dict(s, start=f0, frames=n)
    if s['kind'] == 'film':
        e['cxk'] = [[(k - s['a']) if k >= s['a'] else 0, x] for k, x in s['cx']]
        last_film = s
    if s['kind'] == 'quiz':
        lf = last_film; e['bg'] = still(lf['src'], lf['b'] - 0.05, cx_at(lf['cx'], lf['b']), f'q{s["n"]}')
    if s['kind'] == 'mark':
        if 'bgFrom' in s: src, tt, cx = s['bgFrom']
        else: src, tt, cx = last_film['src'], last_film['b'] - 0.05, cx_at(last_film['cx'], last_film['b'])
        e['bg'] = still(src, tt, cx, f'bg{i}')
    plan.append(e); t += n / FPS

total = round(t * FPS)
out = dict(fps=FPS, frames=total, dn=DN, segs=plan, tip=TIP)
json.dump(out, open(f'{ROOT}/remotion/src/hpbritish.json', 'w'), ensure_ascii=False, indent=1)
os.makedirs(f'{ROOT}/projects/2026-11-hp-british/work', exist_ok=True)
json.dump(out, open(f'{ROOT}/projects/2026-11-hp-british/work/segments.json', 'w'), ensure_ascii=False, indent=1)

# reading-speed check for the Korean captions (BRAND.md: ≤ ~6 chars/s, ≥ 1.2 s)
import re
print(f'total {t:.2f} s, {total} frames, D-{DN}')
for e in plan:
    if e.get('ko'):
        parts = e['ko'].split(' / '); dur = e['frames'] / FPS / len(parts)
        for p in parts:
            c = len(re.sub(r'[^가-힣]', '', p)); flag = '  <-- fast' if c / dur > 6.5 or dur < 1.0 else ''
            print(f"{e['start']/FPS:6.2f} {e['kind']:5} {dur:4.1f}s {c/dur:4.1f}/s {p}{flag}")
