"""Mark (colour evened, a touch smaller, moved right to sit where Joy sits) and Joy on the class cream, cut together by edl.py. Joy's matte = hyperframes; Mark's = person.swift
(Apple Vision), written to workdir/vm by cutout.sh. fx-venv python plate.py workdir wall|<scene id>,...|join"""
import subprocess, sys, os, glob, re, numpy as np, cv2
from edl import layout
W0, what = sys.argv[1:3]; os.environ['ROOM'] = f'{W0}/room.npz'
from fill import ROOM, KN; W, H = 1920, 1080; CREAM = np.array([0xFB, 0xF7, 0xEE], np.float32)
HANDS = {'J': [(480, 120, 1080, 1080), (1400, 120, 1920, 1080)]}
REPEAT = {('M', 3230), ('M', 3248)}   # single frames that cannot be cut out cleanly: show the frame before again
LEAD = {}   # frames; both files of this day are in sync (lipcheck.py)
CH = {}
for f in glob.glob(f'{W0}/rg/*.webm'):
    m = re.search(r'/([MJ])_(\d+)_(\d+)\.webm$', f)
    if m: CH.setdefault(m[1], []).append((int(m[2]), int(m[3]), f[:-5]))
for w in CH: CH[w].sort()
def rd(f, fmt, c, n0=0, *pre, vf=None):
    v = f"trim=start_frame={n0}" + (',' + vf if vf else '')
    q = subprocess.Popen(['ffmpeg', '-v', 'error', *pre, '-i', f, '-vf', v, '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', fmt, '-'], stdout=subprocess.PIPE)
    try:
        while len(b := q.stdout.read(W * H * c)) == W * H * c: yield np.frombuffer(b, np.uint8).reshape(H, W, c)
    finally: q.kill(); q.wait()
def lab(x): return cv2.cvtColor(x, cv2.COLOR_RGB2LAB)[..., 1:].astype(np.float32)
A = ('-c:v', 'libvpx-vp9')
def grade_lut():
    g = [.98, 1.06, 1.14]; x = np.arange(256) / 255
    return np.stack([np.clip((x * k) ** .78, 0, 1) * 255 for k in g], 1).astype(np.float32)
LUT = grade_lut()
def grade(o):   # Mark's room light is yellow and dim; bring him near Joy's daylight
    y = np.stack([LUT[o[..., i], i] for i in range(3)], 2); l = y.mean(2, keepdims=True); return np.clip(l + (y - l) * .92, 0, 255)
KNF = cv2.resize(KN, (W, H)); ROOMF = cv2.resize(ROOM, (W, H))
def unwall(o, a, wall):   # Joy's hair edges still hold a little grey wall: turn just that grey into the cream
    band = cv2.GaussianBlur(cv2.dilate((a < .6).astype(np.uint8), np.ones((61, 61), np.uint8)).astype(np.float32), (31, 31), 0)
    if not hasattr(unwall, 'g'): unwall.g = CREAM / np.load(f'{W0}/wallrgb_J.npy')
    near = np.clip((13 - np.linalg.norm(lab(o) - wall, axis=2)) / 6, 0, 1) * band; near = cv2.GaussianBlur(near, (5, 5), 0)[..., None]
    f = o.astype(np.float32); return np.clip(f * (1 + (unwall.g * 1.02 - 1) * near), 0, 255)
# moments of this recording that need a hand (source frames of Mark's file)
MUG = range(6355, 6700); TEA = range(6506, 6521); CHAIR = range(11305, 11392)
def mug(o, a):   # his teal mug is not a person: the matte drops parts of it
    x = cv2.GaussianBlur(o, (5, 5), 0).astype(np.int16); R, G, B = x[..., 0], x[..., 1], x[..., 2]; t = ((G - R > 14) & (B - R > 14) & (R < 110)).astype(np.uint8); t[:560] = 0; t[:, :860] = 0
    t = cv2.morphologyEx(t, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(t)
    if n < 2 or st[1:, 4].max() < 1500: return a
    t = lb == 1 + st[1:, 4].argmax(); q = t.copy(); near = cv2.dilate(t.astype(np.uint8), np.ones((61, 61), np.uint8)) > 0; skin = (R - G > 28); shirt = (B >= R - 6) & (R > 120)
    n, lb, st, _ = cv2.connectedComponentsWithStats((near & ~skin & ~shirt & ((R - B > 12) & (R > 90)) & (a > .5)).astype(np.uint8))   # tea and pale rim, where the matte still has them
    for i in range(1, n):
        if st[i, 4] > 400: q |= lb == i
    p = cv2.convexHull(np.argwhere(q)[:, ::-1].astype(np.int32)); h = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(h, p, 1)
    if FR in TEA:   # the tea itself, missing for a few frames; behind it there is only his sleeve
        l, u, w_, _ = cv2.boundingRect(p); cv2.ellipse(h, (l + w_ // 2, u + 4), (w_ // 2 + 8, 62), 0, 0, 360, 1, -1)
        if FR > 6509: h[u + 14:, max(0, l - 14):] = 1
        c = cv2.morphologyEx(cv2.copyMakeBorder(((h > 0) | (a > .5)).astype(np.uint8), 80, 80, 80, 80, cv2.BORDER_REPLICATE), cv2.MORPH_CLOSE, EL(71))[80:-80, 80:-80]; h[max(0, u - 90):, max(0, l - 40):] |= c[max(0, u - 90):, max(0, l - 40):]   # no gap between sleeve and rim
    return np.maximum(a, cv2.GaussianBlur(h.astype(np.float32), (5, 5), 0))
def chair(o, a):   # the dark chair back beside his elbow when he leans over
    y0, x0, x1 = 830, 1440, 1660; x = cv2.GaussianBlur(o[y0:, x0:x1], (7, 7), 0).astype(np.int16); k = cv2.morphologyEx(((x[..., 0] - x[..., 2] > 26) & (x.mean(2) < 90)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(k); q = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 400 and st[i, 1] + st[i, 3] > H - y0 - 30]).astype(np.uint8)   # it always reaches the bottom of the picture
    q = cv2.dilate(cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)), np.ones((11, 11), np.uint8)); a[y0:, x0:x1] *= 1 - cv2.GaussianBlur(q.astype(np.float32), (7, 7), 0); return a
ZONE = np.zeros((H, W), np.uint8)   # where the chair back shows behind his shoulders; the chair never moves
for q in (((690, 830), (700, 740), (722, 705), (800, 695), (950, 690), (950, 760), (870, 790), (800, 830)), ((1260, 695), (1385, 705), (1465, 728), (1500, 770), (1510, 830), (1440, 830), (1345, 790), (1260, 765))): cv2.fillPoly(ZONE, [np.int32(q)], 1)
ZONE = cv2.GaussianBlur(ZONE.astype(np.float32), (41, 41), 0)
EL = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
def person(o, m):   # person.swift: p = soft person mask, very fine edges; g = the whole of him as one shape (keeps fast, blurred hands that p drops)
    global FAST
    FAST = None; p, g = (cv2.GaussianBlur(m[..., i], (3, 3), 0).astype(np.float32) / 255 for i in (0, 1)); a = np.clip((p - .2) / .72, 0, 1)
    x = cv2.GaussianBlur(o, (5, 5), 0).astype(np.float32); R, G, B = x[..., 0], x[..., 1], x[..., 2]; brown = R - B; mug = ((G - R > 14) & (B - R > 14) & (R < 110)).sum() > 3000
    # the chair behind his shoulders: brown, less pink than skin, and p is never quite sure of it
    a = a * (1 - ZONE) + np.minimum(np.clip((a - .55) / .4, 0, 1), cv2.GaussianBlur(np.clip((cv2.dilate(g, np.ones((5, 5), np.uint8)) - .3) / .5, 0, 1), (5, 5), 0)) * ZONE; seat = np.zeros((H, W), np.uint8)
    k = cv2.morphologyEx(((R < 180) & (brown > 26) & (R - G < .66 * brown) & (ZONE > .05) & (g > .1) & (p < .985)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(k); skin = cv2.morphologyEx(((R - G > .625 * brown) & (R - G > 22) & (g > .3)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); air = cv2.dilate((p < .08).astype(np.uint8), np.ones((9, 9), np.uint8))
    for i in range(1, n):
        c = lb == i
        if st[i, 4] > 30 and not mug and air[c].any() and ((R - G)[c] / brown[c]).mean() < .612:
            l, u, w_, h_, _ = st[i]; q = np.s_[max(0, u - 9):u + h_ + 9, max(0, l - 9):l + w_ + 9]; ring = cv2.dilate(c[q].astype(np.uint8), np.ones((13, 13), np.uint8)) > 0
            if skin[q][ring & ~c[q]].mean() < (.3 if l < 1100 else .15) or st[i, 4] > 2000: seat[c] = 1   # a small bit beside a hand is the hand's own blur
    if seat.any(): seat = cv2.dilate(seat, np.ones((7, 7), np.uint8)) & (brown > 15).astype(np.uint8); a = a * (1 - np.clip(cv2.GaussianBlur(seat.astype(np.float32), (3, 3), 0), 0, 1))
    # his empty room, lit as it is now: what differs from it is him
    out = (g < .02) & (KNF > .9); f = cv2.GaussianBlur(o, (7, 7), 0).astype(np.float32); room = ROOMF * np.median(f[out][::40] / np.maximum(ROOMF[out][::40], 1), 0); d = np.abs(f - room).max(2)
    him = cv2.morphologyEx(cv2.morphologyEx(((d > 20) | (KNF < .5)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((13, 13), np.uint8)), cv2.MORPH_CLOSE, EL(41)); whole = (g > .5).astype(np.uint8)
    deep = cv2.erode(whole, EL(41)) & cv2.erode(him, EL(15)) & (1 - cv2.dilate(seat, np.ones((9, 9), np.uint8))); a = np.maximum(a, cv2.GaussianBlur(deep.astype(np.float32), (15, 15), 0) * (1 - seat))   # well inside him nothing is see-through
    hue = np.full((H, W), 999, np.float32)
    for sx in (-14, -7, 0, 7, 14): e = f - np.roll(room, sx, 1); hue = np.minimum(hue, cv2.blur(np.abs(e - e.mean(2, keepdims=True)).max(2), (9, 9)))   # the camera may have shifted a few pixels
      # the door only gets lighter or darker; a hand in front of it changes the colour; his pale sleeve is never this yellow
    bare = cv2.morphologyEx(((hue < 9) & (d < 60) & (KNF > .5) & (p < .97) & (brown > 28) & (R - G < .6 * brown)).astype(np.uint8), cv2.MORPH_OPEN, EL(11)); bare[760:] = 0; a = a * (1 - cv2.GaussianBlur(cv2.dilate(bare, EL(5)).astype(np.float32), (7, 7), 0))
    him = him & cv2.morphologyEx(cv2.morphologyEx(((hue > 10) | (p > .6) | (KNF < .5)).astype(np.uint8), cv2.MORPH_OPEN, EL(21)), cv2.MORPH_CLOSE, EL(31)); any_ = np.maximum(g, np.clip((p - .08) / .12, 0, 1))   # either mask has at least an idea of it
    k = cv2.morphologyEx(((any_ > .5) & (p < .6) & (ZONE < .05) & (him > 0)).astype(np.uint8), cv2.MORPH_OPEN, EL(17)); n, lb, st, _ = cv2.connectedComponentsWithStats(k); k = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 1200]).astype(np.uint8)
    if k.any():
        FAST = cv2.GaussianBlur(cv2.dilate(k, EL(41)).astype(np.float32), (31, 31), 0); soft = np.where(KNF > .5, np.clip((hue - 7) / 11, 0, 1), 1).astype(np.float32); soft = np.maximum(soft, cv2.GaussianBlur(cv2.erode(him, EL(61)).astype(np.float32), (41, 41), 0))
        a = np.maximum(a, cv2.GaussianBlur(np.clip((any_ - .35) / .5, 0, 1) * him * soft, (11, 11), 0) * FAST); a = a * (1 - FAST) + np.clip((cv2.GaussianBlur(a, (0, 0), 11) - .2) / .6, 0, 1) * FAST   # its edge is blurred anyway: an even, soft line
    return a
def inner(f, a):   # his outline still carries a little yellow wall: take the colour there from just inside him
    w = cv2.erode((a > .97).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32); t = 1 - np.clip((cv2.GaussianBlur(a, (7, 7), 0) - .8) / .19, 0, 1)
    if FAST is not None:   # a hand blurred by speed keeps its own colours; the door lines that show through it are blurred too
        z = cv2.GaussianBlur(cv2.dilate(FAST, np.ones((61, 61), np.uint8)), (41, 41), 0); t = t * (1 - z); z = (z * np.clip((np.abs(f - cv2.GaussianBlur(f, (41, 41), 0)).max(2) < 40), 0, 1).astype(np.float32)); z = cv2.GaussianBlur(z, (15, 15), 0)[..., None]; f = f * (1 - z) + cv2.GaussianBlur(f, (25, 25), 0) * z
    c, d = f * w[..., None], w; col = None
    for r in (61, 31, 13):   # the nearest solid colour wins
        b = cv2.GaussianBlur(d, (r, r), 0); q = cv2.GaussianBlur(c, (r, r), 0) / np.maximum(b, 1e-4)[..., None]; k = np.clip(b / .04, 0, 1)[..., None]; col = f * (1 - k) + q * k if col is None else col * (1 - k) + q * k
    return f * (1 - t[..., None]) + col * t[..., None]
ARM = range(11325, 11445)   # he reaches right across to wipe the words away
def arm(o, a):   # the dark slit of his open cuff runs down the outside of the sleeve and looks like a bad edge: cut just inside it. Also the bit of chair in the crook of his elbow
    x = cv2.GaussianBlur(o, (3, 3), 0).astype(np.int16); y = x.mean(2); dk = ((y < 122) & (x[..., 2] >= x[..., 0] - 12) & (a > .3)).astype(np.uint8); dk[:, 620:] = 0
    wide = cv2.dilate(cv2.morphologyEx((y < 85).astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 45), np.uint8)), np.ones((31, 61), np.uint8)); dk &= 1 - wide   # the watch strap stays
    on = a > .5; first = np.where(on.any(1), on.argmax(1), W); cut = np.full(H, -1.); ends = np.full(H, -1.)
    for r in range(300, H):
        l = first[r]
        if l > 560: continue
        q = np.flatnonzero(dk[r, l:l + 60])
        if len(q) and q[0] < 40: e = q[int(np.argmax(np.append(np.diff(q) > 4, True)))]; ends[r] = e if e < 56 else -1
    r = np.flatnonzero(ends >= 0)
    for i in r:   # steady line: the middle of its neighbours
        n = r[abs(r - i) < 45]
        if len(n) > 30: cut[i] = np.median((first + ends)[n] - np.polyval(np.polyfit(n, first[n], 1), n)) + np.polyval(np.polyfit(n, first[n], 1), i) + 7
    r = np.flatnonzero(cut > 0)
    if len(r) > 40:
        line = np.interp(np.arange(H), r, cut[r]); line = cv2.GaussianBlur(line.astype(np.float32)[:, None], (1, 41), 0)[:, 0]; lo, hi = r[0] - 25, r[-1] + 130; k = np.clip(np.minimum((np.arange(H) - lo) / 25, (hi - np.arange(H)) / 130), 0, 1); k = k * k * (3 - 2 * k); line = first * (1 - k) + line * k - 60 * (k <= 0)
        a = a * np.where(np.arange(W)[None] < 700, np.clip((np.arange(W, dtype=np.float32)[None] - line[:, None]) / 3 + .5, 0, 1), 1).astype(np.float32)
    if FR >= 11395:
        c = ((y < 60) & (x[..., 0] - x[..., 2] > 4)).astype(np.uint8); c[:930] = 0; c[:, :665] = 0; c[:, 820:] = 0; n, lb, st, _ = cv2.connectedComponentsWithStats(c); c = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 60]).astype(np.uint8); a = a * (1 - cv2.GaussianBlur(cv2.dilate(c, EL(7)).astype(np.float32), (7, 7), 0))
    if FR >= 11384: z = np.clip((680 - np.arange(W, dtype=np.float32)[None]) / 60, 0, 1); a = a * (1 - z) + np.clip((cv2.GaussianBlur(a, (0, 0), 8) - .25) / .5, 0, 1) * z   # moving fast: an even, soft edge
    return a
NECK = range(6612, 6662)   # hands beside his neck, with bits of wall between them
def hair(o, m, a):   # hair (and the gaps beside his neck) are cut by colour instead: how much of each pixel is the bright wall? Returns the matte, the picture without the wall in it, and where that counts
    p, g = (cv2.GaussianBlur(m[..., i], (3, 3), 0).astype(np.float32) / 255 for i in (0, 1)); f = o.astype(np.float32); x = cv2.GaussianBlur(o, (3, 3), 0).astype(np.float32); R, G, B = x[..., 0], x[..., 1], x[..., 2]; y = x.mean(2)
    air = (cv2.dilate(np.maximum(p, g), EL(15)) < .05).astype(np.float32); s = cv2.resize(np.dstack([f * air[..., None], air]), (W // 4, H // 4), interpolation=cv2.INTER_AREA); n = cv2.GaussianBlur(s, (0, 0), 14) + cv2.GaussianBlur(s, (0, 0), 60) * .01; wl = cv2.resize(n[..., :3] / np.maximum(n[..., 3:], 1e-6), (W, H)); wy = wl.mean(2)
    k = ((p > .9) & (y < 135) & (R - B > 12) & (R - G < .62 * (R - B))).astype(np.uint8); k[560:] = 0; k = cv2.morphologyEx(k, cv2.MORPH_OPEN, EL(9)); n, lb, st, _ = cv2.connectedComponentsWithStats(k); Z = np.zeros((H, W), np.float32); K = a.copy()
    if n > 1 and st[1:, 4].max() > 8000:
        i = 1 + st[1:, 4].argmax(); h = (lb == i).astype(np.uint8); dark = np.median(y[h > 0]); t = (wy - y) / np.maximum(wy - dark, 30)
        core = cv2.GaussianBlur(cv2.erode((np.maximum(p, g) > .5).astype(np.uint8), EL(51)).astype(np.float32), (21, 21), 0); K = np.maximum(np.clip((t - .07) / .42, 0, 1), core) * (cv2.dilate((p > .3).astype(np.uint8), EL(15)) > 0)
        low = st[i, 1] + .62 * st[i, 3]; Z = cv2.GaussianBlur(cv2.dilate(h, EL(61)).astype(np.float32), (31, 31), 0) * np.clip((low - np.arange(H, dtype=np.float32)[:, None]) / 40, 0, 1); Z *= 1 - np.clip(cv2.GaussianBlur((cv2.morphologyEx(((R - G > .66 * (R - B)) & (R - G > 24) & (p > .3)).astype(np.uint8), cv2.MORPH_OPEN, EL(25))).astype(np.float32), (31, 31), 0) * 2, 0, 1)   # not where a hand or his forehead is
    if FR in NECK:
        q = np.zeros((H, W), np.uint8); q[520:790, 780:1330] = 1; q &= cv2.dilate(((p < .985) & (p > .02)).astype(np.uint8), EL(13)); q = cv2.GaussianBlur(q.astype(np.float32), (9, 9), 0); d = np.abs(x - wl).max(2); K = K * (1 - q) + np.clip((d - 22) / 22, 0, 1) * q; Z = np.maximum(Z, q)
    b = K[..., None]; return a * (1 - Z) + K * Z, np.clip((f - (1 - b) * wl) / np.maximum(b, .12), 0, 255).astype(np.uint8), Z[..., None]
def comp(w, o, m, wall, hands=True):
    if w == 'M':
        a, o2, Z = hair(o, m, person(o, m))
        if FR in CHAIR: a = chair(o, a)
        if FR in ARM: a = arm(o, a)
        if FR in range(3234, 3276):   # a bit of door between his wrist and shoulder
            x = cv2.GaussianBlur(o, (5, 5), 0).astype(np.int16)[720:900, 580:780]; k = cv2.morphologyEx(((x[..., 0] - x[..., 2] > 26) & (x[..., 0] - x[..., 1] < .6 * (x[..., 0] - x[..., 2])) & (x.mean(2) > 115)).astype(np.uint8), cv2.MORPH_OPEN, EL(5)); a[720:900, 580:780] *= 1 - cv2.GaussianBlur(cv2.dilate(k, EL(7)).astype(np.float32), (5, 5), 0)
        if FR in MUG: a = mug(o, a)
        n, lb, st, _ = cv2.connectedComponentsWithStats((a > .06).astype(np.uint8))   # loose specks
        for i in range(1, n):
            if st[i, 4] < 5000: a[lb == i] = 0
        f = inner(grade(o), a) * (1 - Z) + grade(o2) * Z; a = a[..., None]
        out = cv2.warpAffine(f * a + CREAM * (1 - a), np.float32([[.95, 0, 175], [0, .95, H * .05]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=CREAM.tolist())
        return np.clip(out + .5, 0, 255).astype(np.uint8)
    a = m[..., 3].astype(np.float32) / 255
    lo, sp = 4, 7
    for x0, y0, x1, y1 in HANDS['J']:
        d = cv2.GaussianBlur(np.linalg.norm(lab(o[y0:y1, x0:x1]) - wall[y0:y1, x0:x1], axis=2), (7, 7), 0); h = np.clip((d - lo) / sp, 0, 1)
        h *= cv2.dilate(cv2.morphologyEx((h > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8)), np.ones((41, 41), np.uint8))
        a[y0:y1, x0:x1] = np.maximum(a[y0:y1, x0:x1], h)
    f = unwall(o, a, wall); a = a[..., None]; return np.clip(f * a + CREAM * (1 - a) + .5, 0, 255).astype(np.uint8)
FR = -1
def stream(w, f0, hands=True):   # composited frames of source w from frame f0 on
    global FR
    a, b, n = next(c for c in CH[w] if c[0] <= f0 < c[1]); wall = np.load(f'{W0}/wall_J.npy') if w == 'J' else None
    while True:
        cut = rd(n.replace('/rg/', '/vm/') + '.mkv', 'rgb24', 3, f0 - a) if w == 'M' else rd(n + '.webm', 'rgba', 4, f0 - a, *A)
        for o, m in zip(rd(n + '.mp4', 'rgb24', 3, f0 - a), cut):
            FR = f0 if w == 'M' else -1
            if (w, f0) not in REPEAT: keep = comp(w, o, m, wall)
            yield f0, keep; f0 += 1
        nx = [c for c in CH[w] if c[0] == b]
        if not nx: return
        a, b, n = nx[0]; f0 = a
def measure(cs, every, lab=lab, c=2):
    s = np.zeros((H, W, c), np.float32); k = np.zeros((H, W, 1), np.float32); sel = f"select='not(mod(n\\,{every}))'"
    for n in cs:
        for o, m in zip(rd(n + '.mp4', 'rgb24', 3, vf=sel), rd(n + '.webm', 'rgba', 4, 0, *A, vf=sel)):
            e = (cv2.dilate(m[..., 3], np.ones((61, 61), np.uint8)) < 6)[..., None].astype(np.float32); s += lab(o) * e; k += e
    ok = (k > 3).astype(np.float32); s = s / np.maximum(k, 1) * ok; big = lambda x: cv2.blur(cv2.blur(x, (401, 401)), (401, 401))
    return np.where(ok > 0, s, big(s) / np.maximum(big(ok), 1e-3)[..., None])
def wall():
    for w in ['J']: np.save(f'{W0}/wall_{w}.npy', measure([c[2] for c in CH[w]], 30)); np.save(f'{W0}/wallrgb_{w}.npy', measure([c[2] for c in CH[w]], 30, lambda x: x.astype(np.float32), 3)); print(w, 'wall')
def enc(f): return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'h264_videotoolbox', '-b:v', '26M', '-g', '30', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f], stdin=subprocess.PIPE)
def scene(sc):
    e = enc(f"{W0}/plate/{sc['id']}.mp4"); last = None; prev_end = None
    for q in sc['pieces']:
        if sc['who'] in (None, 'V'):
            for _ in range(q['n']): e.stdin.write(np.broadcast_to(CREAM.astype(np.uint8), (H, W, 3)).tobytes())
            continue
        f0 = round(q['a'] * 30) + LEAD.get(sc['who'], 0); L = q['b'] * 30 - q['a'] * 30; g = stream(sc['who'], f0); fi, fr = next(g); cut = prev_end is not None and abs(prev_end - q['a']) > .02; held = last
        slow = q['k'] == 'p' and q['n'] > 1.12 * L; before = fr   # a stretched pause: blend neighbouring frames so the slow motion stays smooth
        for i in range(q['n']):
            pos = i * L / q['n'] + .001; want = f0 + int(pos) + (1 if slow and int(pos) + 1 < L else 0)
            while fi < want:
                before = fr
                try: fi, fr = next(g)
                except StopIteration: print('SHORT', sc['id'], q); break
            o = cv2.addWeighted(before, 1 - pos % 1, fr, pos % 1, 0) if slow and want > f0 + int(pos) else fr
            if cut and i < 3: t = (i + 1) / 4; o = cv2.addWeighted(held, 1 - t, fr, t, 0)
            e.stdin.write(o.tobytes())
        last = o; prev_end = q['b']; g.close()
    e.stdin.close(); e.wait(); print('scene', sc['id'], sc['n'], flush=True)
if __name__ == '__main__':
    os.makedirs(f'{W0}/plate', exist_ok=True); L, n = layout()
    if what == 'wall': wall()
    elif what == 'join':
        open(f'{W0}/plate/l.txt', 'w').write(''.join(f"file '{s['id']}.mp4'\n" for s in L)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W0}/plate/l.txt', '-c', 'copy', f'{W0}/plate.mp4'], check=True)
    else: [scene(s) for s in L if s['id'] in what.split(',')]
