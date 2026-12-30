"""Storyboard from real lesson frames. python storyboard.py list  -> frame numbers;  fx-venv python storyboard.py stills_dir out.jpg -> one picture"""
import sys
from edl import layout
L, _ = layout(); S = {s['id']: s for s in L}
def T(i, t):
    for q in S[i]['pieces']:
        if q['k'] == 's' and q['a'] <= t <= q['b']: return S[i]['at'] + q['at'] + round((t - q['a']) * 30)
    raise SystemExit((i, t))
P = lambda i, k, f=.5: S[i]['at'] + int(S[i]['pieces'][k]['at'] + S[i]['pieces'][k]['n'] * f)
SHOTS = [(60, '제목'), (T('m1', 4.2), '마크 티쳐 인사'), (T('m1', 12), '금요일의 나'), (T('m1t', 26.5), '금요일에 하게 될 말'), (T('m1c', 46.5), '하루에 한 단계씩'), (T('j1', 4.2), '조이쌤 인사'),
 (T('j1', 25.8), '우리 반 약속: 한 문장 더!'), (P('m2', 1), '첫 질문, 5초 대답'), (P('m2', 3), '한마디 더! 5초 대답'), (T('m3', 126.5), '듣기: 파티에서 처음 만났어요'), (P('m4', 4), 'as / in / for 따라 말하기'), (P('m4', 8), '회사원이라면'),
 (T('m4', 201.5), '전업주부, 은퇴'), (T('m5', 227.2), '영국식 한마디 a bit of a'), (P('m5', 3), '나는 어떤 사람? 따라 말하기'), (P('m5', 7), '내 차례! 5초 대답'), (P('m6', 3), '한 문장 더 붙이기'), (P('m7', 3), '힌트 보고 대화'),
 (P('m8', 3), '힌트 없이 대화'), (T('m9', 430.5), '1단계 완성'), (T('j2', 50.2), '달라진 내 대답'), (T('j2', 64.8), '오늘의 숙제'), (P('rt', 1), '마무리 복습 시작'), (P('r1foodie', 2), '① 보면서 따라 말하기'), (P('r1foodie', 4), '① 귀로만 듣고 말하기'),
 (P('r2busy', 0), '② 우리말 보고 먼저 말하기'), (P('r2busy', 1), '② 마크 티쳐 목소리로 확인'), (P('r3', 6), '③ 대화 연습'), (P('r4', 0), '④ 내가 먼저 물어보기'), (S['end']['at'] + 40, '마무리')]
if sys.argv[1] == 'list': print('\n'.join(str(f) for f, _ in SHOTS)); raise SystemExit
from PIL import Image, ImageDraw, ImageFont
d, out = sys.argv[1:3]; C = 4; w, h, g, b = 800, 450, 22, 62; R = -(-len(SHOTS) // C); pg = Image.new('RGB', (C * (w + g) + g, R * (h + b + g) + g), 'white'); dr = ImageDraw.Draw(pg); F = ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc', 34, index=6)
for i, (f, name) in enumerate(SHOTS):
    x = g + i % C * (w + g); y = g + i // C * (h + b + g); t = f // 30; dr.text((x + 4, y + 8), f'{i + 1}.  {t // 60}:{t % 60:02d}  {name}', (20, 32, 58), F); pg.paste(Image.open(f'{d}/{f}.png').convert('RGB').resize((w, h), Image.LANCZOS), (x, y + b)); dr.rectangle((x, y + b, x + w, y + b + h), outline=(215, 218, 226), width=2)
pg.save(out, quality=88); print(pg.size)
