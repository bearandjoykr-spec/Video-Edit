# The ending (owner, 29 Nov 2026): Mark flicks a pen like a wand, a magic bolt zaps out of the tip into the screen,
# the screen flashes, and the reel turns into a "FOLLOW NOW (or else…)" card (a joke).
# usage: python3 storyboard_end.py <frames dir> <out.jpg>
import sys, math, random
from PIL import Image, ImageDraw, ImageFilter
src = open('storyboard_v2.py').read().split('\npanels = []\n')[0]; exec(src)
random.seed(4)

def bolt(im, a, b, width=10, col=BUTTER, glow=SKY, forks=3):
    lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
    def path(a, b, n=14, j=60):
        pts = [a]
        for i in range(1, n):
            t = i / n; x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t
            pts.append((x + random.uniform(-j, j), y + random.uniform(-j, j)))
        return pts + [b]
    main = path(a, b); fork = [path(main[random.randint(3, 9)], (b[0] + random.uniform(-380, 380), b[1] + random.uniform(-380, 380)), 8, 40) for _ in range(forks)]
    for pts, w in [(main, width)] + [(f, width // 2) for f in fork]:
        d.line(pts, fill=glow, width=w * 5, joint='curve')
    lay = lay.filter(ImageFilter.GaussianBlur(26)); d = ImageDraw.Draw(lay)
    for pts, w in [(main, width)] + [(f, width // 2) for f in fork]:
        d.line(pts, fill=col, width=w, joint='curve'); d.line(pts, fill='white', width=max(2, w // 3), joint='curve')
    im.alpha_composite(lay)

def burst(im, c, r=420, n=26):
    lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
    for i in range(n):
        a = i / n * 2 * math.pi + random.uniform(-0.1, 0.1); L = r * random.uniform(0.5, 1.2)
        d.line((c[0], c[1], c[0] + math.cos(a) * L, c[1] + math.sin(a) * L), fill=(255, 255, 240, 230), width=random.randint(4, 12))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    core = Image.new('RGBA', (W, H)); ImageDraw.Draw(core).ellipse((c[0] - 120, c[1] - 120, c[0] + 120, c[1] + 120), fill=(255, 255, 245, 255)); im.alpha_composite(core.filter(ImageFilter.GaussianBlur(45)))
    for _ in range(40):
        a = random.uniform(0, 2 * math.pi); L = random.uniform(200, 700); x, y = c[0] + math.cos(a) * L, c[1] + math.sin(a) * L; s = random.uniform(6, 16)
        ImageDraw.Draw(im).polygon([(x, y - 3 * s), (x + s, y - s), (x + 3 * s, y), (x + s, y + s), (x, y + 3 * s), (x - s, y + s), (x - 3 * s, y), (x - s, y - s)], fill=random.choice([BUTTER, SKY, 'white']))

panels = []
# a: the threat
p = scene('title', 0.5, 40); mark(p, 'right', 760); sub(p, 760, '“Oi! Are you following us?”', '어이! 우리 팔로우했어?'); sub(p, 930, '“You’d better be…”', '해야 할 걸…'); badge(p)
panels.append((p, 'a · 마크가 펜을 지팡이처럼 들고 “Oi!…”'))
# b: the zap from the pen tip at the lens
p = scene('title', 0.5, 70); mark(p, 'right', 760); tip = (640, 1190)
bolt(p, tip, (300, 520)); bolt(p, tip, (560, 300), 8, forks=2); burst(p, (330, 500), 300)
shadow_text(p, (W // 2, 1000), '“…or I’ll put a spell on you!”', F('Black', 56), BUTTER); shadow_text(p, (W // 2, 1080), '안 하면… 마법 걸어버린다!', F('ExtraBold', 50), 'white')
panels.append((p, 'b · “spell!” 펜 끝에서 번개가 화면 쪽으로 지지직 + 화면 흔들림'))
# c: white flash + crackle, the screen "breaks"
p = Image.new('RGBA', (W, H), (255, 255, 250, 255)); burst(p, (W // 2, H // 2), 900, 40)
lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
for _ in range(9):
    pts = [(W // 2, H // 2)]; a = random.uniform(0, 2 * math.pi)
    for k in range(6): pts.append((pts[-1][0] + math.cos(a) * 140 + random.uniform(-50, 50), pts[-1][1] + math.sin(a) * 140 + random.uniform(-50, 50)))
    d.line(pts, fill=(30, 45, 77, 200), width=4)
p.alpha_composite(lay); panels.append((p, 'c · 화면 번쩍! 하얀 플래시 + 마법 금 (0.3초)'))
# d: FOLLOW NOW (or else…)
p = Image.new('RGBA', (W, H), NIGHT); g = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(g)
for r in range(900, 0, -20): d.ellipse((W // 2 - r, 900 - r, W // 2 + r, 900 + r), fill=(174, 204, 230, int(60 * (1 - r / 900))))
p.alpha_composite(g.filter(ImageFilter.GaussianBlur(30))); burst(p, (W // 2, 520), 260, 18)
p.alpha_composite(Image.new('RGBA', (W, H), (30, 45, 77, 120)))
shadow_text(p, (W // 2, 460), '마법에 걸렸습니다', F('Bold', 52), 'white')
shadow_text(p, (W // 2, 640), 'FOLLOW', F('Black', 190), BUTTER); shadow_text(p, (W // 2, 820), 'NOW', F('Black', 190), BUTTER)
shadow_text(p, (W // 2, 960), '(or else…)', F('Black', 76), SKY)
d = ImageDraw.Draw(p); d.rounded_rectangle((240, 1080, 840, 1210), 65, fill=BUTTER); d.text((540, 1145), '＋ 팔로우', font=F('Black', 66), fill=NIGHT, anchor='mm')
shadow_text(p, (W // 2, 1290), '→ 팔로잉 ✓ 로 휙!', F('Bold', 40), CREAM)
shadow_text(p, (W // 2, 1380), '(농담이에요 :) 내일 표현도 같이 봐요!)', F('Bold', 40), 'white')
lg = Image.open('../../brand/assets/logo-full.png').convert('RGBA'); lg.thumbnail((340, 190)); p.alpha_composite(lg, ((W - lg.width) // 2, 1480))
panels.append((p, 'd · “FOLLOW NOW (or else…)” 카드 · 손가락이 탭 → 팔로잉 ✓ · 로고'))

sw, sh_, cap = 405, 720, 70
sheet = Image.new('RGB', (sw * 4 + 50, sh_ + cap + 20), '#f3efe6'); d = ImageDraw.Draw(sheet)
for i, (im, c) in enumerate(panels):
    x, y = 10 + i * (sw + 10), 10
    sheet.paste(im.convert('RGB').resize((sw, sh_), Image.LANCZOS), (x, y))
    words, line, lines = c.split(' '), '', []
    for w_ in words:
        if d.textlength(line + ' ' + w_, font=F('Bold', 20)) > sw - 10: lines.append(line); line = w_
        else: line = (line + ' ' + w_).strip()
    lines.append(line)
    for j, l in enumerate(lines[:2]): d.text((x + 4, y + sh_ + 8 + j * 26), l, font=F('Bold', 20), fill='#1E2D4D')
sheet.save(OUT, quality=90); print(OUT)
