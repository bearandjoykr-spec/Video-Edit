"""Mark (colour evened, a touch smaller, moved right to sit where Joy sits) and Joy on the class cream, cut together by edl.py. Joy's matte = hyperframes; Mark's = person.swift
(Apple Vision), written to workdir/vm by cutout.sh. fx-venv python plate.py workdir wall|<scene id>,...|join"""
import subprocess, sys, os, glob, re, numpy as np, cv2
from edl import layout
W0, what = sys.argv[1:3]; os.environ['ROOM'] = f'{W0}/room.npz'
_r = np.load(os.environ['ROOM']); ROOM, KN = _r['med'], _r['known'].astype(np.float32); W, H = 1920, 1080; CREAM = np.array([0xFB, 0xF7, 0xEE], np.float32)
HANDS = {'J': [(480, 120, 1080, 1080), (1400, 120, 1920, 1080)]}
REPEAT = set()   # single frames that cannot be cut out cleanly: show the frame before again
LEAD = {}   # frames; both files of this day are in sync (lipcheck.py)
CH = {}
for f in glob.glob(f'{W0}/rg/*.mp4'):
    m = re.search(r'/([MJ])_(\d+)_(\d+)\.mp4$', f)
    if m: CH.setdefault(m[1], []).append((int(m[2]), int(m[3]), f[:-4]))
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
    y = np.stack([LUT[o[..., i], i] for i in range(3)], 2); l = mean3(y)[..., None]; return np.clip(l + (y - l) * .92, 0, 255)
KNF = cv2.resize(KN, (W, H)); ROOMF = cv2.resize(ROOM, (W, H))
def unwall(o, a, wall):   # Joy's hair edges still hold a little grey wall: turn just that grey into the cream
    band = cv2.GaussianBlur(dilate((a < .6).astype(np.uint8), np.ones((61, 61), np.uint8)).astype(np.float32), (31, 31), 0)
    if not hasattr(unwall, 'g'): unwall.g = CREAM / np.load(f'{W0}/wallrgb_J.npy')
    near = np.clip((13 - np.linalg.norm(lab(o) - wall, axis=2)) / 6, 0, 1) * band; near = cv2.GaussianBlur(near, (5, 5), 0)[..., None]
    f = o.astype(np.float32); return np.clip(f * (1 + (unwall.g * 1.02 - 1) * near), 0, 255)
ZONE = np.zeros((H, W), np.uint8)   # where the chair back shows behind his shoulders; the chair never moves
for q in (((690, 830), (700, 740), (722, 705), (800, 695), (950, 690), (950, 760), (870, 790), (800, 830)), ((1260, 695), (1385, 705), (1465, 728), (1500, 770), (1510, 830), (1440, 830), (1345, 790), (1260, 765))): cv2.fillPoly(ZONE, [np.int32(q)], 1)
ZONE = cv2.GaussianBlur(ZONE.astype(np.float32), (41, 41), 0); CHAIR = np.zeros((H, W), np.float32); CHAIR[700:, 640:795] = 1; CHAIR[712:, 640:838] = 1; CHAIR[700:, 1335:1482] = 1; CHAIR[708:, 1290:1482] = 1; CHAIR = cv2.GaussianBlur(CHAIR, (21, 21), 0)
EL = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
cv2.setNumThreads(2)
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
def person(o, m):   # person.swift: p = soft person mask, very fine edges; g = the whole of him as one shape (keeps fast, blurred hands that p drops)
    global FAST
    FAST = None; p, g = (cv2.GaussianBlur(m[..., i], (3, 3), 0).astype(np.float32) / 255 for i in (0, 1)); a = np.clip((p - .2) / .72, 0, 1)
    x = cv2.GaussianBlur(o, (5, 5), 0).astype(np.float32); R, G, B = x[..., 0], x[..., 1], x[..., 2]; brown = R - B
    seat = np.zeros((H, W), np.uint8); a = np.maximum(a, np.clip((g - .35) / .5, 0, 1) * ZONE)
    # his empty room, lit as it is now: what differs from it is him
    out = (g < .02) & (KNF > .9); f = cv2.GaussianBlur(o, (7, 7), 0).astype(np.float32); room = ROOMF * np.median(f[out][::40] / np.maximum(ROOMF[out][::40], 1), 0); d = max3(np.abs(f - room))
    him = morph(morph(((d > 20) | (KNF < .5)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((13, 13), np.uint8)), cv2.MORPH_CLOSE, EL(41)); whole = (g > .5).astype(np.uint8)
    deep = erode(whole, EL(41)) & erode(him, EL(15)) & (1 - dilate(seat, np.ones((9, 9), np.uint8))); a = np.maximum(a, cv2.GaussianBlur(deep.astype(np.float32), (15, 15), 0) * (1 - seat))   # well inside him nothing is see-through
    hue = np.full((H, W), 999, np.float32)
    for sx in (-14, -7, 0, 7, 14): e = f - np.roll(room, sx, 1); hue = np.minimum(hue, cv2.blur(max3(np.abs(e - mean3(e)[..., None])), (9, 9)))   # the camera may have shifted a few pixels
      # the door only gets lighter or darker; a hand in front of it changes the colour; his pale sleeve is never this yellow
    bare = morph(((hue < 9) & (d < 60) & (KNF > .5) & (p < .97) & (brown > 28) & (R - G < .6 * brown)).astype(np.uint8), cv2.MORPH_OPEN, EL(11)); bare[760:] = 0; a = a * (1 - cv2.GaussianBlur(dilate(bare, EL(5)).astype(np.float32), (7, 7), 0))
    him = him & morph(morph(((hue > 10) | (p > .6) | (KNF < .5)).astype(np.uint8), cv2.MORPH_OPEN, EL(21)), cv2.MORPH_CLOSE, EL(31)); any_ = np.maximum(g, np.clip((p - .08) / .12, 0, 1))   # either mask has at least an idea of it
    k = morph(((any_ > .5) & (p < .6) & (ZONE < .05) & (him > 0)).astype(np.uint8), cv2.MORPH_OPEN, EL(17)); n, lb, st, _ = cv2.connectedComponentsWithStats(k); k = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 1200]).astype(np.uint8)
    if k.any():
        FAST = cv2.GaussianBlur(dilate(k, EL(41)).astype(np.float32), (31, 31), 0); soft = np.where(KNF > .5, np.clip((hue - 7) / 11, 0, 1), 1).astype(np.float32); soft = np.maximum(soft, cv2.GaussianBlur(erode(him, EL(61)).astype(np.float32), (41, 41), 0))
        a = np.maximum(a, cv2.GaussianBlur(np.clip((any_ - .35) / .5, 0, 1) * him * soft, (11, 11), 0) * FAST); a = a * (1 - FAST) + np.clip((cv2.GaussianBlur(a, (0, 0), 11) - .2) / .6, 0, 1) * FAST   # its edge is blurred anyway: an even, soft line
    return a
def inner(f, a):   # his outline still carries a little yellow wall: take the colour there from just inside him
    w = erode((a > .97).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32); t = 1 - np.clip((cv2.GaussianBlur(a, (7, 7), 0) - .8) / .19, 0, 1)
    if HAND is not None: t = t * (1 - HAND)   # already unmixed from the room in shirt()
    if FAST is not None:   # a hand blurred by speed keeps its own colours; the door lines that show through it are blurred too
        z = cv2.GaussianBlur(dilate(FAST, np.ones((61, 61), np.uint8)), (41, 41), 0); t = t * (1 - z); z = (z * np.clip((max3(np.abs(f - cv2.GaussianBlur(f, (41, 41), 0))) < 40), 0, 1).astype(np.float32)); z = cv2.GaussianBlur(z, (15, 15), 0)[..., None]; f = f * (1 - z) + cv2.GaussianBlur(f, (25, 25), 0) * z
    c, d = f * w[..., None], w; col = None
    for r in (61, 31, 13):   # the nearest solid colour wins
        b = cv2.GaussianBlur(d, (r, r), 0); q = cv2.GaussianBlur(c, (r, r), 0) / np.maximum(b, 1e-4)[..., None]; k = np.clip(b / .04, 0, 1)[..., None]; col = f * (1 - k) + q * k if col is None else col * (1 - k) + q * k
    return f * (1 - t[..., None]) + col * t[..., None]
NECK = range(0)   # hands beside his neck, with bits of wall between them
def hair(o, m, a):   # hair (and the gaps beside his neck) are cut by colour instead: how much of each pixel is the bright wall? Returns the matte, the picture without the wall in it, and where that counts
    p, g = (cv2.GaussianBlur(m[..., i], (3, 3), 0).astype(np.float32) / 255 for i in (0, 1)); f = o.astype(np.float32); x = cv2.GaussianBlur(o, (3, 3), 0).astype(np.float32); R, G, B = x[..., 0], x[..., 1], x[..., 2]; y = mean3(x)
    air = (dilate(np.maximum(p, g), EL(15)) < .05).astype(np.float32); s = cv2.resize(np.dstack([f * air[..., None], air]), (W // 4, H // 4), interpolation=cv2.INTER_AREA); n = cv2.GaussianBlur(s, (0, 0), 14) + cv2.GaussianBlur(s, (0, 0), 60) * .01; wl = cv2.resize(n[..., :3] / np.maximum(n[..., 3:], 1e-6), (W, H)); wy = mean3(wl)
    k = ((p > .9) & (y < 135) & (R - B > 12) & (R - G < .62 * (R - B))).astype(np.uint8); k[560:] = 0; k = morph(k, cv2.MORPH_OPEN, EL(9)); n, lb, st, _ = cv2.connectedComponentsWithStats(k); Z = np.zeros((H, W), np.float32); K = a.copy()
    if n > 1 and st[1:, 4].max() > 8000:
        i = 1 + st[1:, 4].argmax(); h = (lb == i).astype(np.uint8); dark = np.median(y[h > 0]); t = (wy - y) / np.maximum(wy - dark, 30)
        core = cv2.GaussianBlur(erode((np.maximum(p, g) > .5).astype(np.uint8), EL(51)).astype(np.float32), (21, 21), 0); K = np.maximum(np.clip((t - .07) / .42, 0, 1), core) * (dilate((p > .3).astype(np.uint8), EL(15)) > 0)
        low = st[i, 1] + .62 * st[i, 3]; Z = cv2.GaussianBlur(dilate(h, EL(61)).astype(np.float32), (31, 31), 0) * np.clip((low - np.arange(H, dtype=np.float32)[:, None]) / 40, 0, 1); Z *= 1 - np.clip(cv2.GaussianBlur((morph(((R - G > .66 * (R - B)) & (R - G > 24) & (p > .3)).astype(np.uint8), cv2.MORPH_OPEN, EL(25))).astype(np.float32), (31, 31), 0) * 2, 0, 1)   # not where a hand or his forehead is
    if FR in NECK:
        q = np.zeros((H, W), np.uint8); q[520:790, 780:1330] = 1; q &= dilate(((p < .985) & (p > .02)).astype(np.uint8), EL(13)); q = cv2.GaussianBlur(q.astype(np.float32), (9, 9), 0); d = np.abs(x - wl).max(2); K = K * (1 - q) + np.clip((d - 22) / 22, 0, 1) * q; Z = np.maximum(Z, q)
    b = K[..., None]; return a * (1 - Z) + K * Z, np.clip((f - (1 - b) * wl) / np.maximum(b, .12), 0, 255).astype(np.uint8), Z[..., None]
HAND = None
def shirt(o, m, a):   # navy and cream rugby shirt: skin, navy and the brown chair are told apart by colour
    p, g = (cv2.GaussianBlur(m[..., i], (3, 3), 0).astype(np.float32) / 255 for i in (0, 1)); x = cv2.GaussianBlur(o, (3, 3), 0).astype(np.float32); R, G, B = x[..., 0], x[..., 1], x[..., 2]; y = mean3(x); u = np.maximum(p, g)
    global HAND; HAND = None
    red = (R - G) / np.maximum(R, 30); core = morph(((red > .27) & (R > 60) & (u > .3)).astype(np.uint8), cv2.MORPH_OPEN, EL(15)); n, lb, st, _ = cv2.connectedComponentsWithStats(core)
    dark = morph(((y < 100) & (R - B < 24) & (u > .5)).astype(np.uint8), cv2.MORPH_OPEN, EL(7))
    # hair marks the head; the skin under it is his face
    h = morph(((p > .9) & (y < 135) & (R - B > 12) & (red < .25)).astype(np.uint8), cv2.MORPH_OPEN, EL(9)); h[560:] = 0; h = morph(h, cv2.MORPH_CLOSE, EL(61)); nh, lh, sh, _ = cv2.connectedComponentsWithStats(h); face = np.zeros((H, W), np.uint8); hand = np.zeros((H, W), np.uint8); head = np.zeros((H, W), np.uint8)
    if nh > 1: head = dilate((lh == 1 + sh[1:, 4].argmax()).astype(np.uint8), EL(91))
    if nh > 1: l, t, w_, h_ = sh[1 + sh[1:, 4].argmax()][:4]; cv2.ellipse(face, (l + w_ // 2, t + int(h_ * .5) + 160), (w_ // 2 + 40, 300), 0, 0, 360, 1, -1)
    for i in range(1, n):
        c = lb == i
        if st[i, 4] > 700 and (c & (face > 0)).sum() < .3 * st[i, 4] and not (st[i, 4] < 9000 and (c & (head > 0)).sum() > .6 * st[i, 4]): hand[c] = 1
    if hand.any(): hand |= morph(hand, cv2.MORPH_CLOSE, EL(41)) & morph((red > .2).astype(np.uint8), cv2.MORPH_OPEN, EL(5))   # a bright spot in the palm
    # 1. cream cuff in front of the pale door: the masks know it better than its colour
    if dark.any() and hand.any():
        c = dilate(dark & dilate(hand, EL(91)), EL(261)).astype(np.float32); c[:600] = 0; c = cv2.GaussianBlur(c, (31, 31), 0) * (1 - cv2.GaussianBlur(dilate(hand, EL(9)).astype(np.float32), (9, 9), 0)); a = np.maximum(a, np.clip((cv2.GaussianBlur(u, (7, 7), 0) - .35) / .4, 0, 1) * c)
    # 2. chair: whatever brown lies outside the navy shoulder
    k = ((CHAIR > .5) & (ZONE > .04) & (R - B > 16) & (y > 72) & (y < 158) & (red < .26) & (dilate(hand, EL(15)) == 0)).astype(np.uint8); k &= dilate(morph(k, cv2.MORPH_OPEN, EL(11)), EL(25));   # not the thin brown line where cream meets navy
    air = dilate((u < .1).astype(np.uint8), EL(17)); n, lb, st, _ = cv2.connectedComponentsWithStats(k); k = np.isin(lb, [i for i in np.unique(lb[(k > 0) & (air > 0)]) if i]).astype(np.uint8)
    if k.any():
        z = cv2.GaussianBlur((dilate(k, EL(15)) & (dilate(hand, EL(9)) == 0)).astype(np.float32), (9, 9), 0) * CHAIR; q = np.clip((17 - (cv2.GaussianBlur(o, (5, 5), 0).astype(np.float32) @ np.float32([1, 0, -1]))) / 16, 0, 1) * np.clip((175 - y) / 30, 0, 1); q = np.maximum(np.maximum(q, np.clip((y - 158) / 12, 0, 1) * (u > .6)), np.clip((86 - y) / 14, 0, 1) * (u > .6)); q = np.clip((cv2.GaussianBlur(q, (0, 0), 2.4) - .3) / .4, 0, 1); a = a * (1 - z) + np.minimum(a, q) * z
    # 3. bits of door and wall the masks took for him: the same as his empty room once the light is matched
    hs = lambda v: cv2.resize(v, (W // 2, H // 2), interpolation=cv2.INTER_AREA); f2, r2, k2 = hs(o).astype(np.float32), hs(ROOMF), hs(KNF); w = (dilate(hs(u), EL(15)) < .03).astype(np.float32) * (k2 > .9); sm = lambda v: cv2.resize(cv2.GaussianBlur(cv2.resize(v, (W // 16, H // 16), interpolation=cv2.INTER_AREA), (0, 0), 5), (W // 2, H // 2)); w3 = w[..., None]
    L = (sm(f2 * w3) + .02 * (f2 * w3).sum((0, 1)) / max(w.sum(), 1)) / np.maximum(sm(r2 * w3) + .02 * (r2 * w3).sum((0, 1)) / max(w.sum(), 1), 1e-3); dl = max3(np.abs(cv2.GaussianBlur(f2, (5, 5), 0) - cv2.GaussianBlur(r2, (3, 3), 0) * L))
    him = morph(morph((dl > 10).astype(np.uint8), cv2.MORPH_OPEN, EL(5)), cv2.MORPH_CLOSE, EL(17)); near = dilate(hs(((dilate(dark, EL(9)) > 0) & (dilate(hand, EL(61)) > 0)).astype(np.uint8)), EL(91)) & (hs(u) > .5); him |= (morph(cv2.copyMakeBorder((him & (hs(u) > .3)).astype(np.uint8), 60, 60, 60, 60, cv2.BORDER_REPLICATE), cv2.MORPH_CLOSE, EL(71))[60:-60, 60:-60] & near); sure = erode((hs(p) > .95).astype(np.uint8), EL(13)); door = morph(((dl < 10) & (k2 > .9) & (hs(head | face) == 0)).astype(np.uint8), cv2.MORPH_OPEN, EL(9)); door[285:] = 0; sure &= 1 - door; bare = morph(((him == 0) & (k2 > .5) & (sure == 0)).astype(np.uint8), cv2.MORPH_OPEN, EL(5)); n, lb = cv2.connectedComponents(bare); bare = np.isin(lb, [i for i in np.unique(lb[(bare > 0) & (hs(u) < .3)]) if i]).astype(np.uint8); a = a * (1 - cv2.GaussianBlur(cv2.resize(dilate(bare, EL(3)).astype(np.float32), (W, H)), (5, 5), 0))
    a0 = a.copy()
    # 4. hands: skin is far redder than door or wall, so the gaps between the fingers come out clean
    if hand.any():
        t = np.clip(((cv2.GaussianBlur(R, (3, 3), 0) - cv2.GaussianBlur(G, (3, 3), 0)) / np.maximum(R, 30) - .165) / .13, 0, 1); t = np.clip((cv2.GaussianBlur(t, (0, 0), 1.8) - .28) / .44, 0, 1); t = np.maximum(t, cv2.GaussianBlur(erode(morph(hand, cv2.MORPH_CLOSE, EL(9)), EL(9)).astype(np.float32), (5, 5), 0)); own = dilate(dark, EL(41)) | dilate(face, EL(9)); cream = erode((p > .9).astype(np.uint8) & (1 - dilate(cv2.resize(door, (W, H), interpolation=cv2.INTER_NEAREST), EL(5))), EL(31)) & (dilate(hand, EL(5)) == 0); cream[:540] = 0; own |= dilate(cream, EL(31)) | head
        # the room behind is known, so blurred fingers are unmixed exactly: how far is each pixel from the bare room towards his skin colour?
        f = o.astype(np.float32); bg = cv2.resize(cv2.GaussianBlur(r2, (3, 3), 0) * L, (W, H)); solid = erode(hand, EL(9)).astype(np.float32); S = None
        for q in (30, 12, 5):
            b = cv2.GaussianBlur(cv2.resize(solid, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), q); e = cv2.GaussianBlur(cv2.resize(f * solid[..., None], (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), q) / np.maximum(b, 1e-4)[..., None]; k = np.clip(b / .05, 0, 1)[..., None]; S = e if S is None else S * (1 - k) + e * k
        S = cv2.resize(S, (W, H)); v = S - bg; al = cv2.GaussianBlur((mean3((f - bg) * v) * 3 / np.maximum(mean3(v * v) * 3, 300)).astype(np.float32), (5, 5), 0); al = np.clip((al - .17) / .7, 0, 1); rb = cv2.split(bg); rb = (rb[0] - rb[1]) / np.maximum(rb[0], 30); al *= np.clip((red - np.minimum(rb + .025, .12)) / .05, 0, 1); al = np.maximum(cv2.GaussianBlur(al, (5, 5), 0), np.clip((red - .24) / .05, 0, 1) * np.clip((cv2.resize(dl, (W, H)) - 18) / 12, 0, 1))
        kn = erode((KNF > .9).astype(np.uint8), EL(9)).astype(np.float32); core = cv2.GaussianBlur(erode(morph(hand, cv2.MORPH_CLOSE, EL(9)), EL(27)).astype(np.float32), (27, 27), 0); t = np.maximum(t * (1 - kn) + al * kn, core); t = t * cv2.GaussianBlur(dilate(morph((t > .25).astype(np.uint8), cv2.MORPH_OPEN, EL(13)), EL(15)).astype(np.float32), (7, 7), 0)   # nothing as thin as a door line
        fast = morph(morph(((red > rb + .035) & (cv2.resize(dl, (W, H)) > 16) & (kn > 0)).astype(np.uint8), cv2.MORPH_OPEN, EL(11)) & dilate(hand, EL(221)) & (1 - own), cv2.MORPH_OPEN, EL(11))   # fingers too blurred to look like skin
        z = cv2.GaussianBlur((dilate(hand, EL(75)) | dilate(fast, EL(35))).astype(np.float32), (15, 15), 0) * (1 - cv2.GaussianBlur(own.astype(np.float32), (15, 15), 0)); a = a * (1 - z) + t * z
        keep = morph(((u > .9) & (((KNF < .6) & (red < .22)) | ((R - B < 10) & (y < 115) & (cv2.resize(dl, (W, H)) > 34))) & ~((R - B > 14) & (y < 158) & (CHAIR > .3))).astype(np.uint8), cv2.MORPH_OPEN, EL(5)); keep = cv2.dilate(keep, EL(5)); keep[:560] = 0; a = np.maximum(a, a0 * cv2.GaussianBlur(keep.astype(np.float32), (5, 5), 0))   # his shirt seen between the fingers
        HAND = z * kn; far = cv2.GaussianBlur(dilate(hand, EL(181)).astype(np.float32), (31, 31), 0) * (1 - z) * (1 - cv2.GaussianBlur((own | dilate(dark & dilate(hand, EL(91)), EL(261))).astype(np.float32), (15, 15), 0)) * kn; a = a * (1 - far) + np.minimum(a, np.clip((cv2.resize(dl, (W, H)) - 26) / 24, 0, 1)) * far   # a little further out: door the masks took for a blurred hand
        c = z * kn * np.clip((.97 - t) / .1, 0, 1) * (1 - cv2.GaussianBlur(erode(dilate(hand, EL(9)), EL(27)).astype(np.float32), (41, 41), 0)); un = np.clip((f - (1 - t[..., None]) * bg) / np.maximum(t, .3)[..., None], 0, 255); o = (f * (1 - c[..., None]) + un * c[..., None]).astype(np.uint8)
    # 5. the shoulder line is smooth: whatever still sticks out above it in front of the chair is chair
    b = cv2.copyMakeBorder(a, 40, 40, 40, 40, cv2.BORDER_REPLICATE); b = cv2.GaussianBlur(dilate(erode(b, EL(37)), EL(41))[40:-40, 40:-40], (5, 5), 0); z = CHAIR * (1 - cv2.GaussianBlur(dilate(hand, EL(13)).astype(np.float32), (9, 9), 0)); a = a * (1 - z) + np.minimum(a, b) * z
    return a, o
def comp(w, o, m, wall, hands=True):
    if w == 'M':
        a, o = shirt(o, m, person(o, m)); a, o2, Z = hair(o, m, a)
        n, lb, st, _ = cv2.connectedComponentsWithStats((a > .06).astype(np.uint8))   # loose specks
        for i in range(1, n):
            if st[i, 4] < 5000: a[lb == i] = 0
        n, lb, st, _ = cv2.connectedComponentsWithStats((a > .4).astype(np.uint8)); big = 1 + st[1:, 4].argmax() if n > 1 else 0   # crumbs of chair above his shoulder
        bits = [i for i in range(1, n) if i != big and st[i, 4] < 2500 and CHAIR[st[i, 1]:st[i, 1] + st[i, 3], st[i, 0]:st[i, 0] + st[i, 2]].max() > .5]
        if bits: a = a * (1 - cv2.GaussianBlur((dilate(np.isin(lb, bits).astype(np.uint8), EL(15)) & (lb != big)).astype(np.float32), (5, 5), 0))
        f = inner(grade(o), a) * (1 - Z) + grade(o2) * Z; a = a[..., None]
        out = cv2.warpAffine(f * a + CREAM * (1 - a), np.float32([[.95, 0, 175], [0, .95, H * .05]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=CREAM.tolist())
        return np.clip(out + .5, 0, 255).astype(np.uint8)
    a = m[..., 3].astype(np.float32) / 255
    lo, sp = 4, 7
    for x0, y0, x1, y1 in HANDS['J']:
        d = cv2.GaussianBlur(np.linalg.norm(lab(o[y0:y1, x0:x1]) - wall[y0:y1, x0:x1], axis=2), (7, 7), 0); h = np.clip((d - lo) / sp, 0, 1)
        h *= dilate(morph((h > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8)), np.ones((41, 41), np.uint8))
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
