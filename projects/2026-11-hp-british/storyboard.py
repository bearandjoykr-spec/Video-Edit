# Storyboard for the "British English in the new Harry Potter" reel (stills from the real trailers; Mark's shots are placeholders until he records).
# usage: python3 storyboard.py <frames dir> <out.jpg>
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FR, OUT = sys.argv[1], sys.argv[2]
FD = '../../remotion/node_modules/pretendard/dist/public/static/'
def F(w, s): return ImageFont.truetype(FD + f'Pretendard-{w}.otf', s)
W, H = 1080, 1920
BUTTER, SKY, NIGHT, CREAM = '#F6F0BA', '#AECCE6', '#1E2D4D', '#F5F0E6'

def shadow_text(img, xy, text, font, fill, anchor='mm', blur=10):
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text((xy[0] + 4, xy[1] + 8), text, font=font, fill=(0, 0, 0, 170), anchor=anchor)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(img).text(xy, text, font=font, fill=fill, anchor=anchor)

def fill(src, w, h):
    s = max(w / src.width, h / src.height); im = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2; return im.crop((x, y, x + w, y + h))

def badge(img, day='DAY N'):
    d = ImageDraw.Draw(img); f = F('Bold', 34); t = f'{day} · 출간까지 매일 업로드'
    w = d.textlength(t, font=f) + 50; d.rounded_rectangle((W - w - 40, 120, W - 40, 186), 33, fill=(30, 45, 77, 220))
    d.text((W - 40 - w / 2, 153), t, font=f, fill=CREAM, anchor='mm')
    d.rectangle((0, 0, W, 10), fill=(255, 255, 255, 60)); d.rectangle((0, 0, W * 0.3, 10), fill=BUTTER)

def mark_half(img, y0, y1, label):
    m = fill(Image.open('../../brand/assets/mark-photo.jpg').convert('RGBA'), W, y1 - y0); img.alpha_composite(m, (0, y0))
    d = ImageDraw.Draw(img); d.rounded_rectangle((40, y0 + 20, 440, y0 + 76), 28, fill=(0, 0, 0, 150))
    d.text((240, y0 + 48), 'MARK · 촬영 예정', font=F('Bold', 30), fill='white', anchor='mm')
    shadow_text(img, (W // 2, y1 - 70), label, F('ExtraBold', 46 if len(label) < 40 else 36), 'white')

def clip_frame(img, name, y0):   # the whole 16:9 trailer frame, white film edge, HBO credit
    fr = Image.open(f'{FR}/{name}.png').convert('RGBA').resize((1000, 562), Image.LANCZOS)
    d = ImageDraw.Draw(img); d.rounded_rectangle((34, y0 - 6, W - 34, y0 + 568), 22, fill='white')
    img.alpha_composite(fr, (40, y0)); ImageDraw.Draw(img).text((W - 56, y0 + 540), '© HBO / 공식 예고편', font=F('Bold', 24), fill=(255, 255, 255, 220), anchor='rb')

def phrase_card(img, y, en, ko, pron, n):
    d = ImageDraw.Draw(img)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((70, y + 14, W - 70, y + 314), 40, fill=(0, 0, 0, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d.rounded_rectangle((60, y, W - 60, y + 300), 40, fill=NIGHT)
    d.ellipse((90, y - 40, 190, y + 60), fill=BUTTER); d.text((140, y + 10), str(n), font=F('Black', 60), fill=NIGHT, anchor='mm')
    d.text((W // 2, y + 82), en, font=F('Black', 64 if len(en) < 22 else 54), fill=SKY, anchor='mm')
    d.text((W // 2, y + 170), ko, font=F('Black', 70), fill=BUTTER, anchor='mm')
    d.text((W // 2, y + 250), pron, font=F('Bold', 36), fill=CREAM, anchor='mm')

def bg():
    im = Image.new('RGBA', (W, H), NIGHT); g = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(g)
    for i in range(0, H, 6): d.line((0, i, W, i), fill=(23, 59, 92, int(255 * i / H)))
    im.alpha_composite(g); return im

panels = []
# 1 hook: the Great Hall chant, full screen, big title
p = Image.new('RGBA', (W, H)); p.alpha_composite(fill(Image.open(f'{FR}/hook.png').convert('RGBA'), W, H))
p.alpha_composite(Image.new('RGBA', (W, H), (10, 15, 30, 110)))
shadow_text(p, (W // 2, 560), '새 해리포터 드라마로 배우는', F('Bold', 54), 'white')
shadow_text(p, (W // 2, 690), '진짜 영국 영어', F('Black', 120), BUTTER)
shadow_text(p, (W // 2, 820), 'REAL British English', F('Black', 64), SKY)
shadow_text(p, (W // 2, 1300), '“Dumbledore! Dumbledore!”', F('Bold', 44), 'white')
badge(p); panels.append((p, '0–2.5 s  HOOK · 대연회장 함성 + 큰 제목 (붐!)'))
# 2 Mark intro
p = bg(); mark_half(p, 0, H, '“The new Harry Potter is SO British!”'); badge(p)
shadow_text(p, (W // 2, 1560), '12월 25일, HBO Max 공개 전에', F('ExtraBold', 50), 'white'); shadow_text(p, (W // 2, 1640), '표현 4개만 알고 보세요!', F('Black', 62), BUTTER)
panels.append((p, '2.5–5 s  Mark: 소개 한 줄 (펀치 줌)'))
# 3-6: the four phrases (split: Mark top, trailer middle, card pops over the seam)
for name, en, ko, pron, n, say in [
    ('rocker', 'off his rocker', '완전 엉뚱해!', '[오프 히즈 롸커]', 1, '“Dad’s dancing again? He’s off his rocker!”'),
    ('cream', 'the cat that got the cream', '아주 흐뭇~ 의기양양', '[더 캣 댓 갓 더 크림]', 2, '“Full marks? Look at you, the cat that got the cream!”'),
    ('spit', 'the spit of…', '판박이! 붕어빵', '[더 스핏 오브]', 3, '“You’re the spit of your mum!”'),
    ('oi', 'Oi!', '야! / 어이!', '[오이]', 4, '“Oi! That’s my biscuit!”')]:
    p = bg(); mark_half(p, 0, 700, say); clip_frame(p, name, 760); phrase_card(p, 1370, en, ko, pron, n); badge(p)
    panels.append((p, f'{n}  트레일러 2–3초 → 멈춤 + 카드 쾅 → Mark 예문 (약 7 s)'))
# 7 Hermione bridge
p = bg(); clip_frame(p, 'read', 520)
shadow_text(p, (W // 2, 1220), '“Oh, come on — don’t you two read?”', F('Bold', 46), SKY)
shadow_text(p, (W // 2, 1320), '“둘 다 책 안 읽어?”', F('Black', 66), BUTTER); badge(p)
panels.append((p, '34–37 s  헤르미온느 → 독서로 자연스럽게 연결'))
# 8 end card
p = bg(); ti = fill(Image.open(f'{FR}/title.png').convert('RGBA'), W, 700); p.alpha_composite(ti, (0, 260))
shadow_text(p, (W // 2, 1050), '우리 아이 영어, 이야기책으로 시작해요', F('ExtraBold', 50), 'white')
shadow_text(p, (W // 2, 1170), '팔로우하고', F('Black', 90), SKY); shadow_text(p, (W // 2, 1280), '내일 표현도 같이 봐요!', F('Black', 80), BUTTER)
d = ImageDraw.Draw(p); d.rounded_rectangle((290, 1390, 790, 1500), 55, fill=BUTTER); d.text((540, 1445), '＋ 팔로우', font=F('Black', 56), fill=NIGHT, anchor='mm')
d.text((540, 1580), '프로필 링크에서 Book 1 미리보기 ↗', font=F('Bold', 40), fill=CREAM, anchor='mm')
lg = Image.open('../../brand/assets/logo-full.png').convert('RGBA'); lg.thumbnail((360, 200)); p.alpha_composite(lg, ((W - lg.width) // 2, 1660))
panels.append((p, '37–42 s  엔드카드: 12.25 HBO Max · 팔로우 · 링크'))

# sheet: 4 across, captions under each
sw, sh_ = 405, 720; cap = 90
sheet = Image.new('RGB', (sw * 4 + 50, (sh_ + cap) * 2 + 30), '#f3efe6'); d = ImageDraw.Draw(sheet)
for i, (im, c) in enumerate(panels):
    x, y = 10 + (i % 4) * (sw + 10), 10 + (i // 4) * (sh_ + cap + 10)
    sheet.paste(im.convert('RGB').resize((sw, sh_), Image.LANCZOS), (x, y))
    words, line, lines = c.split(' '), '', []
    for w_ in words:
        if d.textlength(line + ' ' + w_, font=F('Bold', 20)) > sw - 10: lines.append(line); line = w_
        else: line = (line + ' ' + w_).strip()
    lines.append(line)
    for j, l in enumerate(lines[:3]): d.text((x + 4, y + sh_ + 8 + j * 26), l, font=F('Bold', 20), fill='#1E2D4D')
sheet.save(OUT, quality=90); print(OUT)
