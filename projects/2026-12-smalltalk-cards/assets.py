"""Phone strip (the 5 DM cards stacked, sentences pixelated, titles readable) and the casual Mark minimi. -> remotion/public/stc/"""
import glob, os
from PIL import Image
O = "remotion/public/stc"; W = 460
def mosaic(im, box, b=30):
    r = im.crop(box); w, h = r.size
    im.paste(r.resize((max(1, w // b), max(1, h // b)), Image.BILINEAR).resize((w, h), Image.NEAREST), box[:2])
cards = []
for i, f in enumerate(sorted(glob.glob("exports/instagram/smalltalk-cards/*.png"))):
    im = Image.open(f).convert("RGB")
    if i == 0: mosaic(im, (330, 400, 1000, 1060))
    elif i < 4: mosaic(im, (182, 362, 898, 1090)); mosaic(im, (84, 1112, 996, 1230))
    else: mosaic(im, (182, 262, 900, 480)); mosaic(im, (92, 580, 988, 1060))
    cards.append(im.resize((W, int(W * 1.25)), Image.LANCZOS))
g = 14; H = sum(c.height + g for c in cards); s = Image.new("RGB", (W, H), "#ffffff"); y = 0
for c in cards: s.paste(c, (0, y)); y += c.height + g
s.save(f"{O}/strip.png"); print(s.size)
m = open("projects/2026-12-adult-yeongyu/make_smalltalk_cards.py", encoding="utf-8").read()
G = {}; q = open("projects/2026-12-travel-game/minimi.py", encoding="utf-8").read(); G["__file__"] = ""; exec(q[q.index("PAL = {"):q.index("def svg")], G)
mk = G["MARK"].strip().splitlines()
mk[:5] = ["....KKKKKKKK....", "...KRRRRRRRRK...", "..KRRRRRRRRRRK..", "..KRRRRRRRRRRK..", "..KRRRRRRRRRRK.."]; mk[13:17] = ["..KLLLWWWWLLLK..", ".KLLLLLWWLLLLLK.", ".KSLLLLLLLLLLSK.", "..KLLLLLLLLLLK.."]
for n, rows in (("mark", mk), ("joy", G["JOY"].strip().splitlines())):
    im = Image.new("RGBA", (16, 21))
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c != ".": im.putpixel((x, y), tuple(int(G["PAL"][c][k:k + 2], 16) for k in (1, 3, 5)) + (255,))
    im.resize((256, 336), Image.NEAREST).save(f"{O}/{n}.png")
