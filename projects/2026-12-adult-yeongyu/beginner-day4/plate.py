"""Mark (colour evened, a touch smaller, moved right to sit where Joy sits) and Joy on the class cream, cut together by edl.py. Joy's matte = hyperframes; Mark's = person.swift
(Apple Vision), written to workdir/vm by cutout.sh. fx-venv python plate.py workdir wall|<scene id>,...|join"""
import threading, subprocess, sys, os, glob, re, collections, concurrent.futures, numpy as np, cv2
TH = int(os.environ.get('TH', 2))   # frames worked on at once in one scene
from edl import layout
W0, what = sys.argv[1:3]; os.environ['ROOM'] = f'{W0}/room.npz'
_r = np.load(os.environ['ROOM']); ROOM, KN = _r['med'], _r['known'].astype(np.float32); W, H = 1920, 1080; CREAM = np.array([0xFB, 0xF7, 0xEE], np.float32)
HANDS = {'J': [(480, 120, 1080, 1080), (1400, 120, 1920, 1080)]}   # where Joy's hands move
REPEAT = {1423}   # single frames that cannot be cut out cleanly: show the frame before again
LEAD = {}   # frames; both files of this day are in sync (lipcheck.py)
CH = {}
for f in glob.glob(f'{W0}/rg/*.mp4'):
    m = re.search(r'/([MJ])_(\d+)_(\d+)\.mp4$', f)
    if m: CH.setdefault(m[1], []).append((int(m[2]), int(m[3]), f[:-4]))
for w in CH: CH[w].sort()
def rd(f, fmt, c, n0=0, *pre, vf=None):
    v = f"trim=start_frame={n0}" + (',' + vf if vf else '')
    q = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '1', *pre, '-i', f, '-vf', v, '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', fmt, '-'], stdout=subprocess.PIPE)
    try:
        while len(b := q.stdout.read(W * H * c)) == W * H * c: yield np.frombuffer(b, np.uint8).reshape(H, W, c)
    finally: q.kill(); q.wait()
def lab(x): return cv2.cvtColor(x, cv2.COLOR_RGB2LAB)[..., 1:].astype(np.float32)
A = ('-c:v', 'libvpx-vp9')
GR = np.load(f'{W0}/grade.npy').astype(np.float32) if os.path.exists(f'{W0}/grade.npy') else None
def grade(o): return o.astype(np.float32) if GR is None else np.clip(cv2.transform(o.astype(np.float32), np.c_[GR[:3].T, GR[3]]), 0, 255)   # Joy (1 Jan 2027): Mark keeps his natural colour, no filter. grade.npy only puts back the colours of the file she sent, which match the approved Day 3
TORSO = cv2.GaussianBlur(cv2.resize(np.load(f'{W0}/torso.npy').astype(np.float32), (W, H)), (13, 13), 0) if os.path.exists(f'{W0}/torso.npy') else np.zeros((H, W), np.float32)   # torso.py: where Joy herself is in over 99 % of the frames, so no wall can show there, however fast a hand passes
OFTEN = np.load(f'{W0}/often.npy').astype(np.float32) if os.path.exists(f'{W0}/often.npy') else np.zeros((H // 2, W // 2), np.float32); OFTEN[:310] = 0; OFTEN = cv2.GaussianBlur(cv2.resize(OFTEN, (W, H)), (9, 9), 0)
KNF = cv2.resize(KN, (W, H)); ROOMF = cv2.resize(ROOM, (W, H))
TEX = np.zeros((H, W), np.float32); TEX[780:, 380:530] = 1; TEX = cv2.GaussianBlur(TEX, (31, 31), 0)   # the door handle with the mug on it
def unwall(o, a, wall, where):   # Joy's hair edges still hold a little grey wall: turn just that grey into the cream
    band = cv2.GaussianBlur(dilate((a < .6).astype(np.uint8), np.ones((61, 61), np.uint8)).astype(np.float32), (31, 31), 0)
    if not hasattr(unwall, 'g'): unwall.g = CREAM / np.load(f'{W0}/wallrgb_J.npy')
    near = np.clip((13 - np.linalg.norm(lab(o) - wall, axis=2)) / 6, 0, 1) * band * where; near = cv2.GaussianBlur(near, (5, 5), 0)[..., None]
    f = o.astype(np.float32); return np.clip(f * (1 + (unwall.g * 1.02 - 1) * near), 0, 255)
EL = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
cv2.setNumThreads(1)
def max3(v): a, b, c = cv2.split(v.astype(np.float32, copy=False)); return cv2.max(cv2.max(a, b), c)
def mean3(v): return cv2.transform(v.astype(np.float32, copy=False), np.full((1, 3), 1 / 3, np.float32))
def disc(v, k): return v.dtype == np.uint8 and k.shape[0] >= 11 and not k[0, 0]
def dilate(v, k):   # a round brush on a 0/1 mask is a distance: the same answer as cv2's, many times faster
    if not disc(v, k): return cv2.dilate(v, k)
    return (cv2.distanceTransform((v == 0).astype(np.uint8), cv2.DIST_L2, 5) <= k.shape[0] // 2 + .25).astype(np.uint8) if v.any() else np.zeros_like(v)
def erode(v, k):
    if not disc(v, k): return cv2.erode(v, k)
    return v.copy() if v.all() else (cv2.distanceTransform(v, cv2.DIST_L2, 5) > k.shape[0] // 2 + .25).astype(np.uint8)
def morph(v, op, k): return cv2.morphologyEx(v, op, k) if not disc(v, k) else erode(dilate(v, k), k) if op == cv2.MORPH_CLOSE else dilate(erode(v, k), k)
def q4(v): return cv2.resize(v, (v.shape[1] // 4, v.shape[0] // 4), interpolation=cv2.INTER_AREA)
def near_colour(f4, w4):   # the colour of him nearest to each pixel, from the parts marked in w4
    c = None; h, w = w4.shape; f4, w4 = cv2.resize(f4 * w4[..., None], (w // 2, h // 2), interpolation=cv2.INTER_AREA), cv2.resize(w4, (w // 2, h // 2), interpolation=cv2.INTER_AREA)
    for q in (13, 4.5, 1.5):
        b = cv2.GaussianBlur(w4, (0, 0), q); e = cv2.GaussianBlur(f4, (0, 0), q) / np.maximum(b, 1e-4)[..., None]; k = np.clip(b / .06, 0, 1)[..., None]; c = e if c is None else c * (1 - k) + e * k
    return cv2.resize(c, (w, h), interpolation=cv2.INTER_LINEAR)
def big(v, k=4): return cv2.resize(v, (v.shape[1] * k, v.shape[0] * k), interpolation=cv2.INTER_LINEAR)
def unmix(f, bg, F):   # how far is each pixel from the empty room towards his own colour, and how well does that explain it?
    v = F - bg; a = np.clip(mean3((f - bg) * v) / np.maximum(mean3(v * v), 60), 0, 1); r = mean3(np.abs(f - bg - a[..., None] * v)); return a, r
def mark(o, m):
    """Black shirt, skin and hair in front of a light room that never changes. The room is known (room.npz), so every edge is unmixed: pixel = a * him + (1 - a) * room,
    once with his nearest dark colour (shirt, hair) and once with his nearest skin colour; the one that explains the pixel better wins. Apple's masks only say where he is."""
    p, g = (cv2.GaussianBlur(m[..., i], (3, 3), 0).astype(np.float32) / 255 for i in (0, 1)); u = np.maximum(p, g); f = o.astype(np.float32); f4 = q4(f); u4 = q4(u)
    # the room as it is lit in this frame
    air = ((cv2.dilate(u4, EL(9)) < .04) & (q4(KNF) > .9)).astype(np.float32); r4 = q4(ROOMF); s = lambda v: cv2.GaussianBlur(cv2.resize(v, (W // 16, H // 16), interpolation=cv2.INTER_AREA), (0, 0), 6); a3 = air[..., None]
    gain = (s(f4 * a3) + .02 * (f4 * a3).sum((0, 1)) / max(air.sum(), 1)) / np.maximum(s(r4 * a3) + .02 * (r4 * a3).sum((0, 1)) / max(air.sum(), 1), 1e-3); bx = cv2.boundingRect((u4 > .06).astype(np.uint8)); x0, y0, x1, y1 = max(bx[0] * 4 - 64, 0) // 16 * 16, max(bx[1] * 4 - 64, 0) // 8 * 8, min(((bx[0] + bx[2]) * 4 + 79) // 16 * 16, W), min((bx[1] + bx[3]) * 4 + 64, H)
    gain = cv2.resize(gain, (W // 4, H // 4), interpolation=cv2.INTER_LINEAR)[y0 // 4:y1 // 4, x0 // 4:x1 // 4]; f, u, u4, f4 = f[y0:y1, x0:x1], u[y0:y1, x0:x1], u4[y0 // 4:y1 // 4, x0 // 4:x1 // 4], f4[y0 // 4:y1 // 4, x0 // 4:x1 // 4]   # only the part of the picture he is in
    bg = ROOMF[y0:y1, x0:x1] * big(gain); dl = max3(np.abs(cv2.GaussianBlur(f, (3, 3), 0) - bg))
    R, G, B = cv2.split(cv2.GaussianBlur(f, (5, 5), 0)); red = (R - G) / np.maximum(R, 30); y = (R + G + B) / 3
    pink = np.clip((red - .165) / .045, 0, 1) * np.clip((B / np.maximum(G, 20) - .77) / .06, 0, 1) * np.clip((y - 80) / 30, 0, 1)   # skin in strong light is as bright as the wall, but pinker than anything in the room
    room = morph(((dl < 13) & (u < .995)).astype(np.uint8), cv2.MORPH_OPEN, EL(5))   # bits of room the masks took for him (between fingers, beside his neck)
    sure = ((u > .9) & (dl > 30)).astype(np.uint8) & (1 - room); sure = erode(sure, EL(11)).astype(np.float32)
    skin = np.clip((red - .2) / .05, 0, 1); bgr = B / np.maximum(G, 20); dark = (1 - skin) * np.maximum(np.clip((120 - y) / 20, 0, 1), np.clip((bgr - .97) / .04, 0, 1))   # hair, and the pale blue shirt: the only thing here with more blue than green
    FD, FS = big(near_colour(f4, q4(sure * dark))), big(near_colour(f4, q4(sure * skin * np.clip((y - 60) / 30, 0, 1))))
    ad, rd_ = unmix(f, bg, FD); as_, rs = unmix(f, bg, FS); k = np.clip(.5 + (cv2.GaussianBlur(rd_, (5, 5), 0) - cv2.GaussianBlur(rs, (5, 5), 0)) / 8, 0, 1)
    hs = np.clip(cv2.GaussianBlur(big(cv2.GaussianBlur(q4(sure * skin), (0, 0), 5)), (0, 0), 3) * 30, 0, 1); hd = np.clip(big(cv2.GaussianBlur(q4(sure * dark), (0, 0), 5)) * 30, 0, 1); k = np.where(hs < .02, 0, np.where(hd < .02, 1, k)).astype(np.float32)   # only colours that are really close by
    a = ad * (1 - k) + as_ * k; a = np.clip((a - .1) / .78, 0, 1)
    full = np.clip((dl - 26) / 30, 0, 1) * cv2.GaussianBlur(erode(((u > .9) & (room == 0)).astype(np.uint8), EL(9)).astype(np.float32), (7, 7), 0); a = np.maximum(a, full)   # inside him
    deep = cv2.GaussianBlur(erode(((u > .9) & (room == 0)).astype(np.uint8), EL(31)).astype(np.float32), (15, 15), 0); a = np.maximum(a, deep)
    a = a * np.clip(cv2.GaussianBlur(cv2.resize(cv2.dilate((u4 > .3).astype(np.uint8), EL(9)).astype(np.float32), (x1 - x0, y1 - y0)), (15, 15), 0) * 1.3, 0, 1)
    # the cream armchair shows over his shoulders when he sits low (he hides it in room.npz): light, not skin, below his chin and not beside skin
    far = 1 - np.clip(big(cv2.GaussianBlur(q4(sure * np.clip((red - .245) / .03, 0, 1)), (0, 0), 2)) * 20, 0, 1); far[:max(590 - y0, 0)] = 0; chair = np.clip((y - 90) / 25, 0, 1) * np.clip((.3 - red) / .04, 0, 1) * far * (1 - pink) * np.clip((.97 - bgr) / .04, 0, 1) * (1 - deep)   # the chair is cream, his shirt is blue
    a = a * (1 - cv2.GaussianBlur(cv2.dilate(chair, EL(5)), (3, 3), 0)); a = a * (1 - far) + cv2.morphologyEx(a.astype(np.float32), cv2.MORPH_OPEN, EL(13)) * far   # and no thin spikes along the shirt
    pale = np.clip((.175 - red) / .03, 0, 1) * np.clip((y - 95) / 20, 0, 1) * np.clip((.92 - bgr) / .03, 0, 1); T = TEX[y0:y1, x0:x1]; a = a * (1 - T) + T * np.clip((cv2.GaussianBlur(u, (5, 5), 0) - .4) / .4, 0, 1) * cv2.morphologyEx(cv2.morphologyEx(a.astype(np.float32), cv2.MORPH_CLOSE, EL(5)), cv2.MORPH_OPEN, EL(13)) * (1 - pale); a = a * (1 - T) + cv2.GaussianBlur(a.astype(np.float32), (5, 5), 0) * T   # door handle and mug: the room itself is busy there, so Apple's mask decides
    core = cv2.erode(cv2.GaussianBlur(m[y0:y1, x0:x1, 1], (3, 3), 0), EL(9)).astype(np.float32) / 255; lit = cv2.morphologyEx((pink > .5).astype(np.uint8), cv2.MORPH_CLOSE, EL(31)) * np.clip((core - .8) / .15, 0, 1) * np.maximum(np.clip((dl - 12) / 8, 0, 1), np.clip((red - .13) / .03, 0, 1))   # shine inside a hand
    swift = np.clip((red - .24) / .05, 0, 1) * np.clip((dl - 20) / 15, 0, 1) * np.clip((u - .2) / .25, 0, 1)   # a hand that flies in before the masks are sure of it
    low = q4(m[y0:y1, x0:x1, 1]); low[-4:] = low[-5]; low = cv2.erode(low, EL(11)) > 242; low[:max(840 - y0, 0) // 4] = False; warm4 = cv2.blur(q4(np.clip((red - .2) / .05, 0, 1) * (y > 70)), (31, 31)); lit = np.maximum(lit, big(low.astype(np.float32) * np.clip((warm4 - .25) / .15, 0, 1)) * np.clip((dl - 4) / 4, .6, 1) * (y > 110))   # a blurred hand dropping in front of his shirt is as pale as the wall for a frame or two, but no wall can show there
    lit = cv2.GaussianBlur(np.maximum(lit, swift).astype(np.float32), (5, 5), 0); a = np.maximum(a, lit)
    a = np.maximum(a, cv2.GaussianBlur(pink * np.clip((cv2.erode(u, EL(5)) - .5) / .4, 0, 1), (3, 3), 0))
    # the lit rim of a hand in front of his shirt: a thin bright line between skin and black cannot be wall when Apple's mask is solid there
    nb = lambda v: cv2.dilate((q4(v) > .3).astype(np.uint8), EL(13)); rim = (nb(sure * dark) & nb(np.maximum(pink, sure * skin)) & (cv2.erode(u4, EL(3)) > .9)).astype(np.float32); rim[:max(480 - y0, 0) // 4] = 0
    if rim.any():   # the chair seen through a real gap between hand and sleeve goes; only then is the lit rim closed
        gap = big(rim) * pale; a = a * (1 - cv2.GaussianBlur(cv2.dilate(gap.astype(np.float32), EL(5)), (3, 3), 0))
        a = np.maximum(a, cv2.morphologyEx(a.astype(np.float32), cv2.MORPH_CLOSE, EL(31)) * cv2.GaussianBlur(big(rim) * np.maximum(np.clip((red - .14) / .03, 0, 1), np.clip((bgr - .9) / .03, 0, 1)), (9, 9), 0))
    cloth = np.clip((bgr - .88) / .04, 0, 1) * np.clip((cv2.GaussianBlur(u, (5, 5), 0) - .45) / .4, 0, 1); cloth[:max(560 - y0, 0)] = 0; a = np.maximum(a, cv2.GaussianBlur(cv2.morphologyEx(cloth.astype(np.float32), cv2.MORPH_OPEN, EL(5)), (3, 3), 0))   # his sleeve in shadow is as grey as the chair, but nothing behind him there is this blue
    # when he shows his hand beside the door, every mask takes the door along: left of his head only skin and blue shirt are his
    zn = np.zeros_like(a); zn[:, :max(700 - x0, 0)] = 1; zn[max(560 - y0, 0):, :max(840 - x0, 0)] = 1
    leak = cv2.erode(((a > .5) & (red < .1) & (bgr < .95) & (y > 95) & (zn > 0)).astype(np.uint8), EL(5)).sum()
    if any(p <= FN.f <= q for p, q in DOOR) or leak > 300 and not any(p <= FN.f <= q for p, q in FIST):   # the door came along. FIST: bright knuckles, the normal rule is cleaner there
        big_ = lambda v, lim: (lambda n, lb, st, _: v * np.array([0] + [float(st[i, 4] > lim) for i in range(1, n)], np.float32)[lb])(*cv2.connectedComponentsWithStats((v > .5).astype(np.uint8)))
        blue = big_(cv2.morphologyEx((np.clip((bgr - .96) / .03, 0, 1) * (y > 40)).astype(np.float32), cv2.MORPH_OPEN, EL(7)), 2500); blue = cv2.GaussianBlur(cv2.dilate(blue, EL(3)), (5, 5), 0)
        wk = np.clip((bgr - .86) / .03, 0, 1) * np.clip((u - .5) / .3, 0, 1); wk[:, :max(600 - x0, 0)] = 0; blue = np.maximum(blue, cv2.GaussianBlur(wk.astype(np.float32), (3, 3), 0))   # his sleeve in shadow, in front of the yellow wall
        hand = big_(cv2.morphologyEx((np.clip((red - .2) / .04, 0, 1) * (y > 35)).astype(np.float32), cv2.MORPH_OPEN, EL(9)), 2500)
        soft = np.clip((cv2.GaussianBlur(as_, (3, 3), 0) - .12) / .75, 0, 1) * np.clip((red - .09) / .06, 0, 1) * cv2.GaussianBlur(cv2.dilate(hand, EL(41)), (15, 15), 0)   # a moving hand is blurred: how much of it is skin is also how solid it is
        soft = np.maximum(soft, cv2.GaussianBlur((np.clip((red - .1) / .03, 0, 1) * np.clip((y - 150) / 20, 0, 1) * np.clip((u - .6) / .3, 0, 1) * cv2.dilate(hand, EL(41))).astype(np.float32), (5, 5), 0)); seam = cv2.morphologyEx((soft > .5).astype(np.uint8), cv2.MORPH_CLOSE, EL(17)) * np.clip((u - .6) / .3, 0, 1) * np.clip((red - .07) / .02, 0, 1); soft = np.maximum(soft, cv2.GaussianBlur(seam.astype(np.float32), (5, 5), 0))   # shine on thumb and knuckles
        own = np.maximum(soft, cv2.GaussianBlur(cv2.erode(hand, EL(9)), (7, 7), 0)).astype(np.float32)
        n, lb, st, _ = cv2.connectedComponentsWithStats((own < .9).astype(np.uint8)); hole = np.array([0] + [float(st[i, 4] < 4000 and st[i, 1] > 0 and st[i, 0] > 0 and st[i, 1] + st[i, 3] < own.shape[0] - 2) for i in range(1, n)], np.float32)[lb]; own = np.maximum(own, cv2.GaussianBlur(cv2.dilate(hole, EL(5)), (3, 3), 0))   # shine inside the hand is never a hole
        cap = np.maximum(np.minimum(a, blue), own)
        a = a * (1 - zn) + cap * zn; deep = deep * (1 - zn) + np.minimum(deep, cv2.erode(cap.astype(np.float32), EL(5))) * zn; T = T * (1 - zn); lit = lit * (1 - zn); k = k * (1 - zn) + np.maximum(k * (own < .05), 0) * zn
    lo = a[max(590 - y0, 0):]; lo[:] = np.clip((lo - .15) / .85, 0, 1)   # no faint film above the shoulders
    n, lb, st, _ = cv2.connectedComponentsWithStats((a > .08).astype(np.uint8)); main = 1 + int(np.argmax(st[1:, 4])) if n > 1 else 0; warm = np.bincount(lb.ravel(), (red * (G > 60)).ravel().astype(np.float64), n) / np.maximum(np.bincount(lb.ravel(), minlength=n), 1)
    small = np.array([False] + [st[i, 4] < 4000 or (i != main and warm[i] < .15) for i in range(1, n)])   # crumbs, and a piece of door taken for a person (no skin in it)
    if small.any(): a = np.where(small[lb] | ((a <= .08) & (cv2.dilate(small[lb].astype(np.uint8), EL(13)) > 0)), 0, a)   # with their faint outline
    hole = (a < .97).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(hole); far_in = np.bincount(lb.ravel(), (cv2.erode(u, EL(11)) > .9).ravel().astype(np.float64), n)
    btn = (st[:, 4] < 1500) & (far_in > .8 * st[:, 4]); btn[0] = False; a = np.maximum(a, cv2.GaussianBlur(cv2.dilate(btn[lb].astype(np.uint8), EL(5)).astype(np.float32), (3, 3), 0)); deep = np.maximum(deep, btn[lb].astype(np.float32))   # his collar button is as cream as the wall: a small hole well inside him is closed
    a_, fill, k = jawline(a.astype(np.float32), k, o[y0:y1, x0:x1], m[y0:y1, x0:x1], u, sure * skin, sure * dark * (y < 105), red, mean3(bg) - y, sure * dark)
    b = a[..., None]; F = FD * (1 - k[..., None]) + FS * k[..., None]; un = np.clip((f - (1 - b) * bg) / np.maximum(b, .25), 0, 255); w = np.clip((b - .35) / .5, 0, 1); w = np.maximum(w, deep[..., None]); un = un * (1 - T[..., None]) + f * T[..., None]; w = np.maximum(w, T[..., None]); s = np.maximum(np.clip((lit - .5) * 2, 0, 1), fill)[..., None]; un = un * (1 - s) + f * s; w = np.maximum(w, s); return a_, un * w + F * (1 - w), (x0, y0, x1, y1)
def jawline(a, k, o, m, u, skin, hair, red, dk_by, dk):   # cheeks, jaw and ears are smooth curves: the video's blocks made a saw-tooth of them, and took the line where collar and jaw touch for wall
    z = cv2.resize((headskin(o, m) > 0).astype(np.uint8), (a.shape[1], a.shape[0]), interpolation=cv2.INTER_LINEAR); z = cv2.GaussianBlur(big(cv2.dilate(q4(z.astype(np.float32)), EL(13))), (0, 0), 6)
    lip = cv2.morphologyEx(a, cv2.MORPH_CLOSE, EL(13)) * np.clip((cv2.GaussianBlur(u, (5, 5), 0) - .85) / .1, 0, 1) * np.clip((dk_by - 14) / 14, 0, 1) * np.clip(z * 2, 0, 1); gap = cv2.dilate(((lip > .5) & (a < .6)).astype(np.float32), EL(9)) * np.clip((lip - .7) / .3, 0, 1)   # collar against jaw: as grey as nothing in the room, but darker than the wall
    su = cv2.erode(cv2.GaussianBlur(u, (5, 5), 0), EL(5)); pal = np.clip((cv2.GaussianBlur(dk_by, (0, 0), 1.5) - 9) / 9, 0, 1) * np.clip((su - .88) / .1, 0, 1) * np.clip(z * 2, 0, 1); gap = np.maximum(gap, np.clip((pal - a) * 3, 0, 1)); lip = np.maximum(lip, pal)   # the pale short hair above his ears
    nr = lambda v: big(cv2.GaussianBlur(q4(v.astype(np.float32)), (0, 0), 4)); s, h = nr(skin), nr(hair); z = np.clip(z * 1.5, 0, 1) * np.clip(s * 25, 0, 1) * np.clip(1.3 - h / np.maximum(s, 1e-3) * 2.5, 0, 1)
    c = np.maximum(a, cv2.morphologyEx(a, cv2.MORPH_CLOSE, EL(9)) * np.clip((cv2.GaussianBlur(u, (5, 5), 0) - .5) / .3, 0, 1))
    c = np.maximum(c, np.clip((red - .13) / .06, 0, 1) * np.clip((cv2.GaussianBlur(u, (5, 5), 0) - .3) / .3, 0, 1)); fill = np.clip((c - a) * 2, 0, 1) * z; lim = cv2.GaussianBlur(cv2.dilate(c, EL(5)), (3, 3), 0); c = np.maximum(np.minimum(np.clip((cv2.GaussianBlur(c, (0, 0), 5) - .5) * 6 + .42, 0, 1), lim), cv2.erode(c, EL(7))); return np.maximum(a * (1 - z) + c * z, lip), cv2.GaussianBlur(np.maximum(fill, gap), (3, 3), 0), k * (1 - z) + np.maximum(k, (lambda p, q: np.clip((p / np.maximum(p + q, 1e-4) - .5) * 4, 0, 1))(*(big(cv2.GaussianBlur(q4(v.astype(np.float32)), (0, 0), 1.8)) for v in (skin, dk)))) * z
def headskin(o, m):
    x = cv2.GaussianBlur(o, (5, 5), 0)[::4, ::4].astype(np.float32); sk = (((x[..., 0] - x[..., 1]) / np.maximum(x[..., 0], 30) > .2) & (m[::4, ::4, 1] > 200)).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(sk, cv2.MORPH_OPEN, EL(9)))
    return (lb == 1 + int(np.argmin(np.where(st[1:, 4] > 3000, st[1:, 1], 9999)))).astype(np.uint8) if n > 1 else 0 * sk
def face(o, m):   # well inside his head everything is his: bright teeth are never wall (0..1, feathered)
    x = cv2.GaussianBlur(o, (5, 5), 0)[::4, ::4].astype(np.float32); sk = (((x[..., 0] - x[..., 1]) / np.maximum(x[..., 0], 30) > .2) & (m[::4, ::4, 1] > 200)).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(sk, cv2.MORPH_OPEN, EL(9))); sk[:] = 0
    if n > 1: i = 1 + int(np.argmin(np.where(st[1:, 4] > 3000, st[1:, 1], 9999))); sk = (lb == i).astype(np.uint8)   # the topmost big piece of skin is the face, not a hand
    z = cv2.erode(cv2.morphologyEx(cv2.copyMakeBorder(sk, 30, 30, 30, 30, cv2.BORDER_CONSTANT), cv2.MORPH_CLOSE, EL(41))[30:-30, 30:-30], EL(15)); return cv2.GaussianBlur(cv2.resize(z.astype(np.float32), (W, H)), (15, 15), 0)[..., None]
def comp(w, o, m, wall, hands=True):
    if w == 'M':
        a, f, (x0, y0, x1, y1) = mark(o, m); f = grade(np.clip(f + .5, 0, 255).astype(np.uint8)); a = a[..., None]; c = np.empty((H, W, 3), np.float32); c[:] = CREAM; c[y0:y1, x0:x1] = f * a + CREAM * (1 - a); z = face(o, m); c = c * (1 - z) + grade(o) * z
        out = cv2.warpAffine(c, np.float32([[.95, 0, 175], [0, .95, H * .05]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=CREAM.tolist())
        return np.clip(out + .5, 0, 255).astype(np.uint8)
    m, v = m; a = m[..., 3].astype(np.float32) / 255; p, g = (cv2.GaussianBlur(v[..., i], (3, 3), 0).astype(np.float32) / 255 for i in (0, 1)); x = cv2.GaussianBlur(o, (5, 5), 0).astype(np.float32)
    # her pale blue knit is too close to the grey wall for the fine matte, but it is bluer than the wall: there Apple's masks decide. Hair, face and fingers keep the fine matte
    if not hasattr(comp, 'br'): w3 = np.load(f'{W0}/wallrgb_J.npy'); comp.br = cv2.resize(w3[..., 2] - w3[..., 0], (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    s4 = lambda v: cv2.resize(v, (W // 4, H // 4), interpolation=cv2.INTER_AREA); up = lambda v, q: cv2.GaussianBlur(cv2.resize(v.astype(np.float32), (W, H)), (q, q), 0); x4 = s4(x); u4 = s4(np.maximum(p, g))
    tint = cv2.GaussianBlur(x4[..., 2] - x4[..., 0] - comp.br, (7, 7), 0); knit = ((tint > 7) & (u4 > .3)).astype(np.uint8); knit[:110] = 0; knit = cv2.morphologyEx(cv2.morphologyEx(knit, cv2.MORPH_CLOSE, EL(9)), cv2.MORPH_OPEN, EL(9))
    skin = (((x4[..., 0] - x4[..., 1]) / np.maximum(x4[..., 0], 30) > .17) & (x4[..., 0] > 80)).astype(np.uint8); skin = cv2.dilate(cv2.morphologyEx(skin, cv2.MORPH_OPEN, EL(5)), EL(5)) & (1 - cv2.erode(knit, EL(3)))
    # the tint alone loses her shoulders when a hand comes near: measured against the wall as it is lit in this frame, the grey wool is always clearly darker
    if not hasattr(comp, 'wl'): comp.wl = s4(np.load(f'{W0}/wallrgb_J.npy').mean(2).astype(np.float32))
    l4 = cv2.GaussianBlur(x4.mean(2), (5, 5), 0); q = l4 / np.maximum(comp.wl, 30); ro = u4 < .02; q = q / (np.median(q[ro]) if ro.sum() > 2000 else 1); sat = (x4.max(2) - x4.min(2)) / np.maximum(x4.max(2), 30)
    bl = cv2.GaussianBlur(x4[..., 2] - x4[..., 0] - comp.br, (5, 5), 0); wool = ((q < .84) & (bl > -1.5) & (l4 > 62) & (sat < .2) & (skin == 0)).astype(np.uint8); wool[:118] = 0; wool = cv2.morphologyEx(wool, cv2.MORPH_OPEN, EL(7)); n, lb, st, _ = cv2.connectedComponentsWithStats(wool)
    by = cv2.dilate((u4 > .9).astype(np.uint8), EL(13))   # a sleeve cut off from her body by her own arm still touches the arm
    wool = np.array([False] + [st[i, 4] > 120 and by[lb == i].any() for i in range(1, n)])[lb].astype(np.uint8); comp.q = q
    soft = ((q < .89) & (bl > -1.5) & (l4 > 62) & (sat < .2) & (skin == 0) & (u4 > .5) & (cv2.dilate(wool, EL(31)) > 0)).astype(np.uint8); soft[:130] = 0; wool |= cv2.morphologyEx(soft, cv2.MORPH_OPEN, EL(5)); knit |= wool
    both0 = cv2.copyMakeBorder(wool | skin, 0, 20, 0, 20, cv2.BORDER_REPLICATE); seam = cv2.morphologyEx(both0, cv2.MORPH_CLOSE, EL(21))[:H // 4, :W // 4] & (q < .88).astype(np.uint8) & cv2.dilate(wool, EL(21)) & cv2.dilate(skin, EL(21)); seam[:118] = 0   # the dark line where arm and sleeve meet
    # a sleeve close to the camera is sometimes missed by every mask: its blue alone finds it, as long as it is one big piece
    sl = cv2.morphologyEx((tint > 8).astype(np.uint8), cv2.MORPH_OPEN, EL(9)); n, lb, st, _ = cv2.connectedComponentsWithStats(sl); sl = np.array([False] + [st[i, 4] > 1500 and st[i, 1] + st[i, 3] > H // 4 - 12 for i in range(1, n)])[lb].astype(np.uint8)
    sl = cv2.morphologyEx(cv2.copyMakeBorder(sl, 0, 12, 0, 12, cv2.BORDER_REPLICATE), cv2.MORPH_CLOSE, EL(17))[:H // 4, :W // 4]; knit |= sl
    thin = cv2.morphologyEx(((tint > 7) & (cv2.erode(s4(g), EL(3)) > .9)).astype(np.uint8), cv2.MORPH_OPEN, EL(3)); thin[:110] = 0; knit |= cv2.morphologyEx(thin, cv2.MORPH_CLOSE, EL(17))   # narrow strips of knit behind a hand, where the masks are sure
    body = np.maximum(np.clip((np.maximum(p, g * .98) - .3) / .5, 0, 1), up(cv2.erode(sl, EL(3)), 9)); a = np.maximum(a, body * up(cv2.dilate(knit, EL(13)), 15) * (1 - up(skin, 9))); near = up(cv2.dilate((u4 > .15).astype(np.uint8), EL(13)), 15); free = 1 - up(cv2.dilate(knit, EL(5)) & (1 - skin), 9)
    hers = up(cv2.erode(cv2.morphologyEx(wool | seam, cv2.MORPH_CLOSE, EL(3)), EL(3)), 7); a = np.maximum(a, hers)
    lo, sp = 4, 7
    for x0, y0, x1, y1 in HANDS['J']:
        d = cv2.GaussianBlur(np.linalg.norm(lab(o[y0:y1, x0:x1]) - wall[y0:y1, x0:x1], axis=2), (7, 7), 0); h = np.clip((d - lo) / sp, 0, 1)
        h *= dilate(morph((h > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8)), np.ones((41, 41), np.uint8))
        a[y0:y1, x0:x1] = np.maximum(a[y0:y1, x0:x1], h * near[y0:y1, x0:x1])
    dw = np.linalg.norm(lab(cv2.GaussianBlur(o, (3, 3), 0)) - wall, axis=2); gap = np.clip((9 - dw) / 4, 0, 1) * up(cv2.dilate(skin, EL(21)) & (1 - cv2.dilate(knit, EL(41))), 15) * free * np.clip((x.mean(2) - 110) / 20, 0, 1) * (1 - np.clip((g - .4) / .4, 0, 1)); a = a * (1 - cv2.GaussianBlur(gap, (5, 5), 0))   # wall left between her fingers
    n, lb, st, _ = cv2.connectedComponentsWithStats((s4(a) > .06).astype(np.uint8)); bad = np.array([False] + [st[i, 4] < 250 for i in range(1, n)])   # loose specks
    if bad[lb].any(): a = a * (1 - up(cv2.dilate(bad[lb].astype(np.uint8), EL(5)), 5))
    # wall seen between her hair, hand and shoulder: every mask but Apple's second one is unsure there, which left the top of the shoulder in a haze
    # the white edge of a cuff sits between hand and knit and is neither: fill it where the second mask is sure, or beside a sleeve that every mask missed
    g4 = s4(g); both = knit | skin; rim = cv2.copyMakeBorder(both, 0, 20, 0, 20, cv2.BORDER_REPLICATE); rim = cv2.morphologyEx(rim, cv2.MORPH_CLOSE, EL(33))[:H // 4, :W // 4] & (1 - cv2.erode(both, EL(3)))
    # a hole shut in between cuff and sleeve is hers; a corner open to the room (thumb and shoulder) is wall
    n, lb, st, _ = cv2.connectedComponentsWithStats((1 - ((g4 > .5).astype(np.uint8) | both)).astype(np.uint8), connectivity=4); dw4 = s4(dw); shut = np.array([False] + [st[i, 4] < 1500 and dw4[lb == i].mean() > 2.2 for i in range(1, n)])[lb].astype(np.uint8)
    cuff = rim & ((g4 > .9).astype(np.uint8) & cv2.dilate(skin, EL(31)) | cv2.dilate(shut, EL(5)) & cv2.dilate(skin, EL(71))) & cv2.dilate(knit, EL(31)); cuff = up(cv2.dilate(cuff, EL(5)), 7); a = np.maximum(a, cuff)
    lum = x.mean(2); pocket = np.clip((.4 - g) / .25, 0, 1) * np.clip((10 - dw) / 4, 0, 1) * np.clip((lum - 120) / 25, 0, 1) * up(cv2.dilate(knit, EL(61)), 31) * (1 - up(cv2.morphologyEx(knit, cv2.MORPH_OPEN, EL(5)), 7)) * (1 - cuff); a = a * (1 - cv2.GaussianBlur(pocket, (3, 3), 0))
    # and where that mask is sure, her white wool and cuffs keep their own colour (they are as grey as the wall); next to hair the wall still has to go
    n, lb, st, _ = cv2.connectedComponentsWithStats((cv2.erode(s4(lum), EL(3)) < 85).astype(np.uint8)); hair = cv2.dilate((lb == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8), EL(7)) if n > 1 else 0 * knit; sure = up(cv2.erode((s4(g) > .95).astype(np.uint8), EL(5)) * (1 - hair), 9); sure = np.maximum(np.maximum(sure, cuff), hers)
    # Day 4: smoothed, the grey knit is never brighter than 150 and the wall never darker than 160; so below her chin anything brighter that is not skin is wall (or the white thing under her elbow)
    pale = np.clip((cv2.GaussianBlur(o.mean(2).astype(np.float32), (0, 0), 2.5) - np.linspace(215, 160, H)[:, None]) / 12, 0, 1) * (1 - up(cv2.dilate(skin, EL(3)), 7)); sm = cv2.GaussianBlur(o.astype(np.float32), (0, 0), 2.5); pale = pale * np.clip((.11 - (sm[..., 0] - sm[..., 2]) / np.maximum(sm[..., 0], 30)) / .03, 0, 1); pale[:470] = 0; pale[470:530] *= np.linspace(0, 1, 60)[:, None].astype(np.float32); a = a * (1 - pale)
    # anything as bright and as colourless as the wall, beside a hand and away from her face, is wall
    bit = ((((q > .93) & (q < 1.1)) | (q > .58) & (bl < -2.5) & (l4 > 85)) & (sat < .13) & (skin == 0)).astype(np.uint8); bit[:118, 258:338] = 0; bit = cv2.morphologyEx(bit & (s4(a) > .3).astype(np.uint8), cv2.MORPH_OPEN, EL(7)) & cv2.dilate(skin, EL(61)) & (1 - wool); qf = cv2.GaussianBlur(o, (3, 3), 0).astype(np.float32).mean(2) / np.maximum(up(comp.wl, 3), 30); a = a * (1 - np.clip((up(cv2.dilate(bit, EL(5)), 17) - .35) / .4, 0, 1) * np.clip((qf - .5) / .2, 0, 1))   # strands of hair in front of it stay
    # the narrow wedge of shaded wall between a raised hand and her shoulder: lighter than the wool, without the colour of skin
    hs = cv2.morphologyEx(skin, cv2.MORPH_OPEN, EL(15)); hs[:118, 225:345] = 0; q1 = cv2.GaussianBlur(lum, (0, 0), 2.5) / np.maximum(up(comp.wl, 3), 30) * float(np.median(q[ro]) / np.median((l4 / np.maximum(comp.wl, 30))[ro]) if ro.sum() > 2000 else 1)
    wedge = np.clip((q1 - .8) / .06, 0, 1) * np.clip((.16 - (sm[..., 0] - sm[..., 2]) / np.maximum(sm[..., 0], 30)) / .05, 0, 1) * np.clip((-.5 - up(bl, 9)) / 2.5, 0, 1) * up(cv2.dilate(hs, EL(45)) & cv2.dilate(wool, EL(31)), 25); wedge[:420] = 0
    a = np.maximum(a, hers) * (1 - cv2.GaussianBlur(wedge.astype(np.float32), (5, 5), 0))
    # where her shoulders nearly always are, brightness alone tells wool from wall (colour smears beside a fast hand)
    qn = x.mean(2) / np.maximum(up(comp.wl, 3), 30) * float(np.median(q[ro]) / np.median((l4 / np.maximum(comp.wl, 30))[ro]) if ro.sum() > 2000 else 1); keep = OFTEN * np.clip((.875 - cv2.GaussianBlur(qn, (0, 0), 2)) / .05, 0, 1); body = np.maximum(TORSO, keep)
    a = np.maximum(a, body); f = unwall(o, a, wall, free * (1 - sure) * (1 - body)); a = a[..., None]; r = f * a + CREAM * (1 - a); over = np.clip((r.min(2, keepdims=True) - 225) / 10, 0, 1); r = r * (1 - over) + CREAM * over   # half-gone wall must not turn whiter than the paper
    return np.clip(r + .5, 0, 255).astype(np.uint8)
FR = -1
DOOR = ((806, 807), (839, 846), (7086, 7090)); FIST = ((7111, 7135),); FN = threading.local(); FN.f = -1
def comp_n(f, *v): FN.f = f; return comp(*v)
def stream(w, f0, hands=True):   # composited frames of source w from frame f0 on
    global FR; held = None
    a, b, n = next(c for c in CH[w] if c[0] <= f0 < c[1]); wall = np.load(f'{W0}/wall_J.npy') if w == 'J' else None
    while True:
        cut = rd(n.replace('/rg/', '/vm/') + '.mkv', 'rgb24', 3, f0 - a) if w == 'M' else zip(rd(n + '.webm', 'rgba', 4, f0 - a, *A), rd(n.replace('/rg/', '/vm/') + '.mkv', 'rgb24', 3, f0 - a))
        with concurrent.futures.ThreadPoolExecutor(TH) as ex:
            q = collections.deque(); src = zip(rd(n + '.mp4', 'rgb24', 3, f0 - a), cut)
            while True:
                while len(q) < TH + 1 and (x := next(src, None)) is not None: q.append(ex.submit(comp_n, f0 + len(q), w, x[0], x[1], wall))
                if not q: break
                o = q.popleft().result(); o = held if w == 'J' and f0 in REPEAT and held is not None else o; held = o; yield f0, o; f0 += 1
        nx = [c for c in CH[w] if c[0] == b]
        if not nx: return
        a, b, n = nx[0]; f0 = a
def measure(cs, every, lab=lab, c=2):
    s = np.zeros((H, W, c), np.float32); k = np.zeros((H, W, 1), np.float32); sel = f"select='not(mod(n\\,{every}))'"
    for n in cs:
        for o, m in zip(rd(n + '.mp4', 'rgb24', 3, vf=sel), rd(n + '.webm', 'rgba', 4, 0, *A, vf=sel)):
            e = (dilate(m[..., 3], np.ones((61, 61), np.uint8)) < 6)[..., None].astype(np.float32); s += lab(o) * e; k += e
    ok = (k > 3).astype(np.float32); s = s / np.maximum(k, 1) * ok; big = lambda x: cv2.blur(cv2.blur(x, (401, 401)), (401, 401))
    return np.where(ok > 0, s, big(s) / np.maximum(big(ok), 1e-3)[..., None])
def wall():
    for w in ['J']: np.save(f'{W0}/wall_{w}.npy', measure([c[2] for c in CH[w]], 30)); np.save(f'{W0}/wallrgb_{w}.npy', measure([c[2] for c in CH[w]], 30, lambda x: x.astype(np.float32), 3)); print(w, 'wall')
def enc(f): return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'h264_videotoolbox', '-b:v', '26M', '-g', '30', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f], stdin=subprocess.PIPE)
def scene(sc):
    e = enc(f"{W0}/plate/{sc['id']}.mp4"); last = None; prev_end = None; done = 0
    for q in sc['pieces']:
        if sc['who'] in (None, 'V'):
            for _ in range(q['n']): e.stdin.write(np.broadcast_to(CREAM.astype(np.uint8), (H, W, 3)).tobytes())
            continue
        f0 = round(q['a'] * 30) + LEAD.get(sc['who'], 0); L = q['b'] * 30 - q['a'] * 30; g = stream(sc['who'], f0); fi, fr = next(g); cut = prev_end is not None and abs(prev_end - q['a']) > .02; held = last
        slow = q['k'] == 'p' and q['n'] > 1.12 * L; before = fr   # a stretched pause: blend neighbouring frames so the slow motion stays smooth
        if q['k'] == 'p' and q['n'] > 2.5 * L:   # a very short silence under a long pause: played forward once, slowing gently to a stop. Never backwards, never another moment (Joy)
            fs = [fr]
            for _, x in g:
                fs.append(x)
                if len(fs) >= round(L): break
            m = len(fs) - 1
            for i in range(q['n']):
                z = m * (1 - np.exp(-i / m))   # starts at real speed
                j = int(z); w = z - j; o = fs[j] if w < .02 or j + 1 == len(fs) else cv2.addWeighted(fs[j], 1 - w, fs[j + 1], w, 0)
                if cut and i < 3: o = cv2.addWeighted(held, 1 - (i + 1) / 4, o, (i + 1) / 4, 0)
                e.stdin.write(o.tobytes()); done += 1
            last = o; prev_end = q['b']; g.close(); continue
        for i in range(q['n']):
            pos = i * L / q['n'] + .001; want = f0 + int(pos) + (1 if slow and int(pos) + 1 < L else 0)
            while fi < want:
                before = fr
                try: fi, fr = next(g)
                except StopIteration: print('SHORT', sc['id'], q); break
            o = cv2.addWeighted(before, 1 - pos % 1, fr, pos % 1, 0) if slow and want > f0 + int(pos) else fr
            if cut and i < 3: t = (i + 1) / 4; o = cv2.addWeighted(held, 1 - t, fr, t, 0)
            e.stdin.write(o.tobytes()); done += 1
            if done % 60 == 0: print('at', sc['id'], done, sc['n'], flush=True)
        last = o; prev_end = q['b']; g.close()
    e.stdin.close(); e.wait(); print('scene', sc['id'], sc['n'], flush=True)
if __name__ == '__main__':
    os.makedirs(f'{W0}/plate', exist_ok=True); L, n = layout()
    if what == 'wall': wall()
    elif what == 'join':
        open(f'{W0}/plate/l.txt', 'w').write(''.join(f"file '{s['id']}.mp4'\n" for s in L)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W0}/plate/l.txt', '-c', 'copy', f'{W0}/plate.mp4'], check=True)
    else: [scene(s) for s in L if s['id'] in what.split(',')]
