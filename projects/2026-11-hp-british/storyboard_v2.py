# Storyboard v2 (owner, 29 Nov 2026): every scene full 9:16, Mark cut out and composited "magically" over the trailer scenes.
# usage: python3 storyboard_v2.py <frames dir with mark-cut.png> <out.jpg>
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.argv = sys.argv  # reuse helpers from v1 without running its sheet
src = open('storyboard.py').read().split('panels = []')[0]; exec(src)

def scene(name, cx=0.5, dark=60):
    fr = Image.open(f'{FR}/{name}.png').convert('RGBA'); fr = fr.crop((0, 104, fr.width, 976)) if name != 'title' else fr; s = H / fr.height   # trailers are 2.39:1 inside 16:9: drop the black bars
    fr = fr.resize((round(fr.width * s), H), Image.LANCZOS); x = int(min(max(cx * fr.width - W / 2, 0), fr.width - W))
    im = fr.crop((x, 0, x + W, H)); im.alpha_composite(Image.new('RGBA', (W, H), (8, 12, 28, dark)))
    g = Image.new('L', (W, H)); d = ImageDraw.Draw(g)
    for y in range(H): d.line((0, y, W, y), fill=int(max(0, (y - 1150) / 770) * 190))   # darker at the bottom for Mark
    im.alpha_composite(Image.new('RGBA', (W, H), (8, 12, 28, 255)), (0, 0)) if False else None
    im = Image.composite(Image.new('RGBA', (W, H), (8, 12, 28, 255)), im, g); return im

def mark(im, side='right', w=820, glow=SKY):
    m = Image.open(f'{FR}/mark-cut.png').convert('RGBA'); m = m.resize((w, round(m.height * w / m.width)), Image.LANCZOS)
    x = W - w + 60 if side == 'right' else -60; y = H - m.height
    a = m.split()[3]; edge = a.filter(ImageFilter.MaxFilter(15))
    gl = Image.new('RGBA', m.size, glow); gl.putalpha(edge.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.8)))
    im.alpha_composite(gl, (x, y)); wh = Image.new('RGBA', m.size, 'white'); wh.putalpha(edge); im.alpha_composite(wh, (x, y)); im.alpha_composite(m, (x, y))
    for sx, sy, r in [(x + 80, y + 60, 10), (x + w - 120, y + 30, 7), (x + 40, y + 260, 6)]:
        d = ImageDraw.Draw(im); d.polygon([(sx, sy - 3 * r), (sx + r, sy - r), (sx + 3 * r, sy), (sx + r, sy + r), (sx, sy + 3 * r), (sx - r, sy + r), (sx - 3 * r, sy), (sx - r, sy - r)], fill=BUTTER)

def card(im, y, en, ko, pron, n):
    d = ImageDraw.Draw(im)
    shadow_text(im, (W // 2, y), en, F('Black', 92 if len(en) < 16 else 70), SKY)
    shadow_text(im, (W // 2, y + 120), ko, F('Black', 100), BUTTER)
    shadow_text(im, (W // 2, y + 215), pron, F('Bold', 44), 'white')
    d.ellipse((70, y - 150, 190, y - 30), fill=BUTTER); d.text((130, y - 90), str(n), font=F('Black', 72), fill=NIGHT, anchor='mm')

def sub(im, y, en, ko=None):
    shadow_text(im, (W // 2, y), en, F('Bold', 46), 'white')
    if ko: shadow_text(im, (W // 2, y + 66), ko, F('ExtraBold', 50), BUTTER)

def credit(im): ImageDraw.Draw(im).text((44, 153), '© HBO 공식 예고편', font=F('Bold', 26), fill=(255, 255, 255, 200), anchor='lm')

panels = []
p = scene('hook', 0.5, 90); shadow_text(p, (W // 2, 520), '새 해리포터 드라마로 배우는', F('Bold', 56), 'white')
shadow_text(p, (W // 2, 660), '진짜 영국 영어', F('Black', 130), BUTTER); shadow_text(p, (W // 2, 800), 'REAL British English', F('Black', 68), SKY)
sub(p, 1180, '“Dumbledore! Dumbledore!”'); credit(p); badge(p); panels.append((p, '0–2.5 s HOOK: 대연회장 함성, 풀스크린 + 큰 제목'))
p = scene('hook', 0.3, 110); mark(p, 'right', 900); sub(p, 560, '“The new Harry Potter is SO British!”', '새 해리포터, 완전 영국 영어 맛집!'); badge(p)
panels.append((p, '2.5–5 s 마크가 연회장 안에 짠! 등장'))
for name, cx, side, en, ko, pron, n, say, sko in [
    ('rocker', 0.62, 'left', 'off his rocker', '완전 엉뚱해!', '[오프 히즈 롸커]', 1, '“Dad’s dancing again? He’s off his rocker!”', '아빠 또 춤춰? 완전 엉뚱해!'),
    ('cream', 0.36, 'right', 'the cat that got the cream', '아주 흐뭇~ 의기양양', '[더 캣 댓 갓 더 크림]', 2, '“Full marks? The cat that got the cream!”', '100점? 아주 의기양양하네!'),
    ('spit', 0.40, 'right', 'the spit of…', '판박이! 붕어빵', '[더 스핏 오브]', 3, '“You’re the spit of your mum!”', '엄마랑 완전 붕어빵이네!'),
    ('oi', 0.52, 'left', 'Oi!', '야! / 어이!', '[오이]', 4, '“Oi! That’s my biscuit!”', '야! 그거 내 과자야!')]:
    p = scene(name, cx); card(p, 470, en, ko, pron, n); mark(p, side, 760); sub(p, 1080, say, sko); credit(p); badge(p)
    panels.append((p, f'{n} 장면 2–3초 → 멈춤 + 카드 쾅 → 마크가 장면 안에서 예문'))
p = scene('read', 0.5); mark(p, 'right', 700); sub(p, 420, '“Oh, come on — don’t you two read?”', '“둘 다 책 안 읽어?”'); sub(p, 1080, '“We do! Read together.”', '우리는 읽어요! 함께 읽어요.'); credit(p); badge(p)
panels.append((p, '33–37 s 헤르미온느 → 마크 웃으며 답 (독서로 연결)'))
p = scene('title', 0.5, 0); mark(p, 'right', 640); sub(p, 1020, '“Oi! Are you following us? You’d better be… or I’ll put a spell on you!”'.replace('us? ', 'us?\n') if False else '“Oi! Are you following us?”', '어이! 우리 팔로우했어?'); sub(p, 1160, '“…or I’ll put a spell on you!”', '안 하면… 마법 걸어버린다!')
shadow_text(p, (W // 2, 560), '12.25 HBO Max 공개', F('ExtraBold', 52), 'white')
d = ImageDraw.Draw(p); d.rounded_rectangle((60, 1330, 500, 1440), 55, fill=BUTTER); d.text((280, 1385), '＋ 팔로우', font=F('Black', 56), fill=NIGHT, anchor='mm')
d.text((280, 1500), '프로필 링크 ↗', font=F('Bold', 40), fill=CREAM, anchor='mm'); panels.append((p, '37–43 s 마크: Oi! 팔로우 안 하면 마법! 지팡이 휙 → 반짝 → 팔로잉 ✓'))

sw, sh_, cap = 405, 720, 70
sheet = Image.new('RGB', (sw * 4 + 50, (sh_ + cap) * 2 + 30), '#f3efe6'); d = ImageDraw.Draw(sheet)
for i, (im, c) in enumerate(panels):
    x, y = 10 + (i % 4) * (sw + 10), 10 + (i // 4) * (sh_ + cap + 10)
    sheet.paste(im.convert('RGB').resize((sw, sh_), Image.LANCZOS), (x, y))
    words, line, lines = c.split(' '), '', []
    for w_ in words:
        if d.textlength(line + ' ' + w_, font=F('Bold', 20)) > sw - 10: lines.append(line); line = w_
        else: line = (line + ' ' + w_).strip()
    lines.append(line)
    for j, l in enumerate(lines[:2]): d.text((x + 4, y + sh_ + 8 + j * 26), l, font=F('Bold', 20), fill='#1E2D4D')
sheet.save(OUT, quality=90); print(OUT)
