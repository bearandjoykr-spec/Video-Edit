"""Mark (colour evened, a touch smaller, moved right to sit where Joy sits) and Joy on the class cream, cut together by edl.py. Matte = hyperframes.
The brown chair corners behind Mark's shoulders are removed by colour. fx-venv python plate.py workdir wall|<scene id>,...|join"""
import subprocess, sys, os, glob, re, numpy as np, cv2
from scipy.ndimage import median_filter
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
from edl import layout
W0, what = sys.argv[1:3]; os.environ['ROOM'] = f'{W0}/room.npz'
from fill import fill, ROOM, KN; W, H = 1920, 1080; CREAM = np.array([0xFB, 0xF7, 0xEE], np.float32)
HANDS = {'J': [(480, 120, 1080, 1080), (1400, 120, 1920, 1080)]}
REPEAT = set()   # single frames (blurred thumb, hole at the wrist) that cannot be cut out cleanly: show the frame before again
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
def smooth_line(y, lam=4e3, inner=.88):   # smooth curve that hugs the cloth: bumps outwards (leftover chair or wall) count for little
    n = len(y); D = diags([1, -2, 1], [0, 1, 2], shape=(n - 2, n), dtype=float); P = lam * (D.T @ D); w = np.ones(n)
    for _ in range(8): z = spsolve((diags(w) + P).tocsc(), w * y); w = np.where(y > z, inner, 1 - inner)
    return z
def shoulders(o, a):   # redraw both shoulder lines, where the chair corners and the yellow wall leave small steps
    k = np.clip((np.arange(H) - 600) / 60, 0, 1).astype(np.float32)[:, None]; a = a * (1 - k) + np.clip((a - .3) / .6, 0, 1) * k   # trim the yellow rim on the shirt
    top, bot = 580, 900
    for x0, x1 in ((600, 960), (1230, 1600)):
        s = a[top:bot, x0:x1]; on = s > .5; headless = ~on[:4].any(0)
        solid = cv2.erode(on.astype(np.uint8), np.ones((24, 1), np.uint8), anchor=(0, 0), borderValue=1) > 0; on = solid   # chair crumbs are thin; cloth and hands are not
        y = on.argmax(0)
        skin = np.ones(len(y), bool)
        for dy in (8, 26): c = o[np.clip(y + top + dy, 0, H - 1), np.arange(x0, x1)].astype(int); skin &= (c[:, 0] - c[:, 1] > 28) & (c[:, 0] - c[:, 2] > 42)
        ok = on.any(0) & (y > 3) & headless & ~cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 1), np.uint8)).astype(bool).ravel()
        y = y.astype(float); idx = np.arange(len(y)); st = 0
        for i in range(1, len(y) + 1):   # chair or wall crumbs sitting on the cloth stick up from the line: bridge over them
            if i == len(y) or ok[i] != ok[i - 1]:
                if ok[st] and i - st > 60:
                    v = y[st:i]; up = v < median_filter(v, 121, mode='nearest') - 4; up = cv2.dilate(up.astype(np.uint8), np.ones((9, 1), np.uint8)).ravel() > 0
                    if 0 < up.sum() < .6 * len(v): v[up] = np.interp(idx[st:i][up], idx[st:i][~up], v[~up])
                st = i
        j = np.abs(np.diff(y, prepend=y[0])) > 14; best = (0, 0); st = 0
        for i in range(len(y) + 1):
            if i == len(y) or not ok[i] or (j[i] and i > st):
                if i - st > best[1] - best[0]: best = (st, i)
                st = i if i < len(y) and ok[i] else i + 1
        l, r = best
        if r - l < 70: continue
        y = y[l:r].astype(float); z = np.maximum(smooth_line(y), y - 1) + 1; e = np.clip(np.minimum(np.arange(r - l), np.arange(r - l)[::-1]) / 14, 0, 1); z = y * (1 - e) + z * e
        g = np.arange(bot - top)[:, None]; ramp = np.clip((g - z) / 1.8 + .5, 0, 1); near = (g < z + 5)
        s[:, l:r] = np.where(near, np.where(e > .02, ramp, s[:, l:r]), s[:, l:r])
    return a
BODY = cv2.erode((KN < .5).astype(np.uint8), np.ones((9, 9), np.uint8)); BODY[:350] = 0; BODY = cv2.GaussianBlur(cv2.resize(BODY, (W, H)).astype(np.float32), (9, 9), 0)   # the middle of his shirt, never empty in any shot: always solid, also around the little logo
def cuff(o, a, HD):   # his pale sleeve in front of the white door, under a raised hand: the matte loses it for whole frames, but the door is yellowish and the cloth is not
    y0, x1 = 640, 780; hand = HD[600:, :x1 - 80]
    if hand.sum() < 9000 or HD[480:660, :x1 - 80].sum() < 3000: return a   # only for a hand that is up
    near = cv2.GaussianBlur(cv2.resize(cv2.dilate(cv2.resize(HD, (480, 270), interpolation=cv2.INTER_NEAREST), np.ones((75, 61), np.uint8)), (W, H)).astype(np.float32), (41, 41), 0)[y0:, :x1] * np.clip(np.arange(H - y0) / 30, 0, 1)[:, None]
    near *= np.clip((x1 - np.arange(x1)) / 60, 0, 1); x = cv2.GaussianBlur(o[y0:, :x1], (5, 5), 0).astype(np.float32); rb = x[..., 0] - x[..., 2]; s = a[y0:, :x1].copy()
    door = ((rb > 33) & (rb < 74) & (x.mean(2) > 95) & (HD[y0:, :x1] == 0)).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(door); st[0, 4] = 0; door = (st[:, 4] > 2500)[lb].astype(np.uint8); cloth = cv2.medianBlur((rb < 31).astype(np.uint8), 15)
    n, lb, st, _ = cv2.connectedComponentsWithStats(cloth | (s > .6).astype(np.uint8)); cloth &= np.isin(lb, [i for i in range(1, n) if st[i, 4] > 4000]).astype(np.uint8)
    soft = lambda m: cv2.GaussianBlur(m.astype(np.float32), (5, 5), 0); q = np.maximum(s, soft(cloth)); q *= 1 - soft(cv2.medianBlur(door, 9)) * (1 - soft(cloth)); s = s * (1 - near) + q * near
    n, lb, st, _ = cv2.connectedComponentsWithStats((s < .8).astype(np.uint8))   # the wristband's orange clasp, the cuff button: small closed holes
    for i in range(1, n):
        l, u, w_, h_, ar = st[i]
        if l > 0 and u > 0 and l + w_ < x1 and (ar < 900 or ar < 5000 and u + h_ < H - y0 and door[lb == i].mean() < .5): s = np.maximum(s, soft(cv2.dilate((lb == i).astype(np.uint8), np.ones((5, 5), np.uint8))))
    a = a.copy(); a[y0:, :x1] = s; return a
KNF = cv2.resize(KN, (W, H)); ROOMF = cv2.resize(ROOM, (W, H))
def bare_wall(o, a):   # patches between fingers or beside his neck that are simply the empty wall
    out = (a < .02) & (KNF > .9); f = cv2.GaussianBlur(o, (5, 5), 0).astype(np.float32); u = f[out][::40] / np.maximum(ROOMF[out][::40], 1); room = ROOMF * np.median(u, 0)
    off = cv2.blur((f - room) * out[..., None], (161, 161)) / np.maximum(cv2.blur(out.astype(np.float32), (161, 161)), .05)[..., None]; room = room + np.clip(off, -14, 14)   # his arms shade the wall a little
    d = np.abs(f - room).max(2); m = ((d < 10) & (KNF > .9) & (a > .02) & (ROOMF[..., 0] - ROOMF[..., 2] > 50)).astype(np.uint8)   # the yellow wall only: the white door is too close to the shirt
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))   # and only real patches, never a nibble at an edge
    n, lb, st, _ = cv2.connectedComponentsWithStats(m); keep = np.zeros(n, np.uint8); keep[1:] = st[1:, 4] > 700; open_ = np.zeros(n, bool); open_[np.unique(lb[cv2.dilate((a < .3).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0])] = True; m = (keep * open_)[lb].astype(np.uint8)   # never a hole inside a blurred hand
    return a * (1 - cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(np.float32), (7, 7), 0)) if m.any() else a
def fingers(o, a):   # blurred fingers are part wall: take the yellow wall (known from his empty room) out of their edges
    x = o.astype(np.int16); R, G, B = x[..., 0], x[..., 1], x[..., 2]; hand = ((R - G > 30) & (R - B > 45) & (R > 80) & (a > .5)).astype(np.uint8); hand[:760, 670:1150] = 0   # not his face or neck
    s = cv2.morphologyEx(cv2.resize(hand, (480, 270), interpolation=cv2.INTER_AREA), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    if s.sum() < 60: return 0
    small = lambda m, k: cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    free = cv2.resize((a < .05).astype(np.uint8), (480, 270), interpolation=cv2.INTER_AREA); band = small(s, 23) & small(free, 17) & (cv2.resize(KN.astype(np.uint8), (480, 270), interpolation=cv2.INTER_NEAREST) > 0); band[:190, 167:288] = 0
    band = np.clip(cv2.resize(cv2.GaussianBlur(band.astype(np.float32), (5, 5), 0), (W, H)) * 1.3, 0, 1)
    room = cv2.resize(ROOM, (W, H)); out = (a < .02) & (cv2.resize(KN, (W, H)) > .9); near = out & (band > 0); f = o.astype(np.float32); use = near if near.sum() > 3000 else out
    room = room * np.median(f[use][::20] / np.maximum(room[use][::20], 1), 0)
    shirt = cv2.morphologyEx(cv2.resize(((R - B < 14) & (a > .6)).astype(np.uint8), (480, 270), interpolation=cv2.INTER_AREA), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    band = band * (1 - cv2.resize(cv2.GaussianBlur(small(shirt, 11).astype(np.float32), (5, 5), 0), (W, H)))   # where finger and shirt blur together their mix looks like wall: leave it
    d = np.abs(cv2.GaussianBlur(f - room, (5, 5), 0)).max(2); rg = lambda c: (c[..., 0] - c[..., 1]) / np.maximum(c[..., 0], 1); sf = cv2.GaussianBlur(f, (5, 5), 0)
    k = np.maximum(np.clip((d - 14) / 26, 0, 1), np.clip((rg(sf) - rg(room) - .015) / .09, 0, 1)); k = cv2.GaussianBlur(k.astype(np.float32), (7, 7), 0)   # only what has both the wall's colour and its brightness goes
    g = grade(np.clip(room, 0, 255).astype(np.uint8)); soft = CREAM * (g.mean(2, keepdims=True) / CREAM.mean() * .62 + .38)   # same tint as the page, only a little lighter, so nothing flashes white
    return ((1 - k) * band * a)[..., None] * (soft - g)   # swap the wall's share of the colour
def unwall(o, a, wall):   # Joy's hair edges still hold a little grey wall: turn just that grey into the cream
    band = cv2.GaussianBlur(cv2.dilate((a < .6).astype(np.uint8), np.ones((61, 61), np.uint8)).astype(np.float32), (31, 31), 0)
    if not hasattr(unwall, 'g'): unwall.g = CREAM / np.load(f'{W0}/wallrgb_J.npy')
    near = np.clip((13 - np.linalg.norm(lab(o) - wall, axis=2)) / 6, 0, 1) * band; near = cv2.GaussianBlur(near, (5, 5), 0)[..., None]
    f = o.astype(np.float32); return np.clip(f * (1 + (unwall.g * 1.02 - 1) * near), 0, 255)
# moments of this recording that need a hand (source frames of Mark's file)
MUG = range(6355, 6700); TEA = range(6506, 6521); NOCUFF = range(1317, 1323); STRAP = range(10078, 10106); CHAIR = range(11305, 11392); WAVE = range(11385, 11441)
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
        l, u, w_, _ = cv2.boundingRect(p); cv2.ellipse(h, (l + w_ // 2, u + 4), (w_ // 2 + 8, 48), 0, 0, 360, 1, -1)
        if FR > 6509: h[u + 14:, max(0, l - 14):] = 1
    return np.maximum(a, cv2.GaussianBlur(h.astype(np.float32), (5, 5), 0))
_c = np.load(f'{W0}/chairmap.npz'); SEAT = []   # the chair never moves: its place and colours come from chairmap.py
BACK = (((700, 815), (706, 770), (722, 735), (740, 722), (800, 714), (870, 708), (940, 704), (940, 735), (870, 760), (800, 800), (740, 815)),
        ((1270, 712), (1345, 719), (1385, 724), (1425, 734), (1450, 741), (1465, 752), (1480, 775), (1497, 822), (1440, 815), (1385, 790), (1345, 770), (1270, 745)))
for q, (x0, x1, y0, y1) in zip(BACK, ((690, 950, 690, 830), (1260, 1510, 690, 830))):
    c = cv2.dilate(cv2.fillPoly(np.zeros((y1 - y0, x1 - x0), np.uint8), [np.int32(q) - [x0, y0]], 1), np.ones((9, 9), np.uint8))
    n, m = (_c[z][y0 - 670:y1 - 670, x0 - 620:x1 - 620] for z in ('count', 'med')); w = ((n >= 12) & (c > 0)).astype(np.float32); b = cv2.blur(w, (61, 61))[..., None]
    SEAT.append((x0, x1, y0, y1, c, np.where(b > .01, cv2.blur(m * w[..., None], (61, 61)) / np.maximum(b, .01), np.median(m[w > 0], 0))))
def seat(o, a):
    a = a.copy()
    for x0, x1, y0, y1, zone, med in SEAT:
        x = cv2.GaussianBlur(o[y0:y1, x0:x1], (5, 5), 0).astype(np.float32); s = a[y0:y1, x0:x1]; R, G, B = x[..., 0], x[..., 1], x[..., 2]; d = np.abs(x - med).max(2)
        skin = ((R - G > 14) & (R - G > .6 * (R - B))).astype(np.uint8)   # skin is pinker than the chair, however dark it gets
        n, lb, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)))
        for i in range(1, n):
            if st[i, 4] < 700 and (R - G)[lb == i].mean() < 40: lb[lb == i] = 0   # small and dull: a fold of the chair
        skin &= cv2.dilate((lb > 0).astype(np.uint8), np.ones((5, 5), np.uint8))
        shirt = (R - B < 22).astype(np.uint8); k = cv2.morphologyEx(((d < 34) & (skin == 0) & (shirt == 0)).astype(np.uint8) & zone, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        big = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); by = cv2.dilate(big, np.ones((9, 9), np.uint8)); far = cv2.dilate(big, np.ones((31, 31), np.uint8)) == 0
        if ((G - R > 14) & (B - R > 14) & (R < 110)).sum() > 60: continue   # his mug is there, not the chair
        LIT = (R < 198) & (R - B > 34) & (skin == 0); open_ = (s < .3) | ((R > 195) & (R - B > 50))   # the lit top of the chair; the wall it always touches
        k |= cv2.morphologyEx((LIT | (far & (R < 150) & (R - B > 14))).astype(np.uint8) & zone, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))   # with no hand near, whatever is not shirt is chair
        n, lb, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)))
        for i in range(1, n):
            c = (lb == i).astype(np.uint8); ring = (cv2.dilate(c, np.ones((11, 11), np.uint8)) > 0) & (c == 0)   # a patch with a hand all round it, or a few pixels at its edge, is the hand
            if open_[ring].mean() < .15 or (st[i, 4] < 260 and by[c > 0].any()) or ((skin > 0) & (s > .5))[ring].mean() > .45: k[c > 0] = 0
        if k.sum() < 40: continue
        k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)) & zone & (1 - skin) & (1 - shirt); k = cv2.dilate(k, np.ones((5, 5), np.uint8)) & (1 - skin); s *= 1 - np.clip(cv2.GaussianBlur(k.astype(np.float32), (3, 3), 0), 0, 1)
        hand = cv2.dilate(cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), np.ones((13, 13), np.uint8)); on = (s > .06).astype(np.uint8)   # thin slivers along its outline
        body = cv2.dilate(cv2.morphologyEx(cv2.copyMakeBorder(on, 20, 20, 20, 20, cv2.BORDER_REPLICATE), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))), np.ones((5, 5), np.uint8))[20:-20, 20:-20]
        s[(body == 0) & (zone > 0) & (hand == 0)] = 0
    return a
def face(o, a):   # small closed holes in his face (once, his teeth), unless the yellow wall shows through
    y0, y1, x0, x1 = 100, 700, 760, 1240; s = a[y0:y1, x0:x1]; n, lb, st, _ = cv2.connectedComponentsWithStats((s < .9).astype(np.uint8)); x = o[y0:y1, x0:x1].astype(np.int16)
    for i in range(1, n):
        l, u, w_, h_, ar = st[i]
        if l > 0 and u > 0 and l + w_ < x1 - x0 and u + h_ < y1 - y0 and ar < 4000 and np.median((x[..., 0] - x[..., 2])[lb == i]) < 65: s[cv2.dilate((lb == i).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0] = 1
    return a
def strap(a):   # closed holes at the wristband
    s = a[560:, :800]; n, lb, st, _ = cv2.connectedComponentsWithStats((s < .8).astype(np.uint8)); s = s.copy()
    for i in range(1, n):
        if st[i, 0] > 0 and st[i, 1] > 0 and st[i, 0] + st[i, 2] < 800 and st[i, 4] < 12000: s = np.maximum(s, cv2.GaussianBlur(cv2.dilate((lb == i).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32), (5, 5), 0))
    a = a.copy(); a[560:, :800] = s; return a
def chair(o, a):   # the dark chair back beside his elbow when he leans over
    y0, x0, x1 = 900, 1440, 1640; x = cv2.GaussianBlur(o[y0:, x0:x1], (7, 7), 0).astype(np.int16); k = cv2.morphologyEx(((x[..., 0] - x[..., 2] > 26) & (x.mean(2) < 90)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(k); q = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 400 and st[i, 1] + st[i, 3] > H - y0 - 30]).astype(np.uint8)   # it always reaches the bottom of the picture
    q = cv2.dilate(cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)), np.ones((11, 11), np.uint8)); a[y0:, x0:x1] *= 1 - cv2.GaussianBlur(q.astype(np.float32), (7, 7), 0); return a
def wave(o, a):   # he waves so fast that the matte drops hand and forearm for whole frames: whatever differs from his empty room is him
    x1 = 760; f = cv2.GaussianBlur(o, (7, 7), 0).astype(np.float32); out = (a < .02) & (KNF > .9); out[:, :x1] = False; room = ROOMF * np.median(f[out][::40] / np.maximum(ROOMF[out][::40], 1), 0)
    d = np.abs(f[:, :x1] - room[:, :x1]); g = f[:, :x1].mean(2) - room[:, :x1].mean(2); c = np.abs((f[:, :x1] - room[:, :x1]) - g[..., None]).max(2)   # colour change counts more than a shadow
    m = ((c > 11) | (d.max(2) > 42)).astype(np.uint8); m[KNF[:, :x1] < .5] = 0; m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)), cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 9000]).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(1 - m)
    for i in range(1, n):
        if st[i, 4] < 5000: m[lb == i] = 1
    m = cv2.erode(m, np.ones((5, 5), np.uint8)); a = a.copy(); a[:, :x1] = np.maximum(a[:, :x1], cv2.GaussianBlur(m.astype(np.float32), (7, 7), 0) * np.clip((x1 - np.arange(x1)) / 30, 0, 1)); return a
def comp(w, o, m, wall, hands=True):
    a = m[..., 3].astype(np.float32) / 255
    if w == 'M':
        a, _ = fill(o, np.clip((a - .08) / .9, 0, 1).astype(np.float32))
        h = cv2.resize(o, (960, 540), interpolation=cv2.INTER_AREA).astype(np.int16); h = cv2.morphologyEx(((h[..., 0] - h[..., 1] > 34) & (h[..., 0] > 95)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
        n, lb, st, _ = cv2.connectedComponentsWithStats(h); big = np.zeros(n, np.uint8); big[1:] = st[1:, 4] > 3500   # hands are large; the brown chair corner alone is not
        HD = cv2.resize(cv2.dilate(big[lb], np.ones((23, 23), np.uint8)), (W, H), interpolation=cv2.INTER_NEAREST)
        if FR not in NOCUFF: a = cuff(o, a, HD)
        a = seat(o, a)
        a = bare_wall(o, a); a = shoulders(o, face(o, a))
        if FR in STRAP: a = strap(a)
        if FR in WAVE: a = wave(o, a)
        if FR in MUG: a = mug(o, a)
        n, lb, st, _ = cv2.connectedComponentsWithStats((a > .06).astype(np.uint8))   # loose specks
        for i in range(1, n):
            if st[i, 4] < 5000: a[lb == i] = 0
    lo, sp = 4, 7
    for x0, y0, x1, y1 in HANDS['J'] if w == 'J' else []:
        d = cv2.GaussianBlur(np.linalg.norm(lab(o[y0:y1, x0:x1]) - wall[y0:y1, x0:x1], axis=2), (7, 7), 0); h = np.clip((d - lo) / sp, 0, 1)
        h *= cv2.dilate(cv2.morphologyEx((h > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8)), np.ones((41, 41), np.uint8))
        a[y0:y1, x0:x1] = np.maximum(a[y0:y1, x0:x1], h)
    if w == 'M': a = np.maximum(a, BODY)
    if w == 'M' and FR in CHAIR: a = chair(o, a)
    extra = fingers(o, a) if w == 'M' else 0
    a = a[..., None]; f = grade(o) if w == 'M' else unwall(o, a[..., 0], wall); out = f * a + CREAM * (1 - a) + extra
    if w == 'M': out = cv2.warpAffine(out, np.float32([[.95, 0, 175], [0, .95, H * .05]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=CREAM.tolist())
    return np.clip(out + .5, 0, 255).astype(np.uint8)
FR = -1
def stream(w, f0, hands=True):   # composited frames of source w from frame f0 on
    global FR
    a, b, n = next(c for c in CH[w] if c[0] <= f0 < c[1]); wall = np.load(f'{W0}/wall_J.npy') if w == 'J' else None
    while True:
        for o, m in zip(rd(n + '.mp4', 'rgb24', 3, f0 - a), rd(n + '.webm', 'rgba', 4, f0 - a, *A)):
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
            if cut and i < 7: t = (i + 1) / 8; o = cv2.addWeighted(held, 1 - t, fr, t, 0)
            e.stdin.write(o.tobytes())
        last = o; prev_end = q['b']; g.close()
    e.stdin.close(); e.wait(); print('scene', sc['id'], sc['n'], flush=True)
if __name__ == '__main__':
    os.makedirs(f'{W0}/plate', exist_ok=True); L, n = layout()
    if what == 'wall': wall()
    elif what == 'join':
        open(f'{W0}/plate/l.txt', 'w').write(''.join(f"file '{s['id']}.mp4'\n" for s in L)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W0}/plate/l.txt', '-c', 'copy', f'{W0}/plate.mp4'], check=True)
    else: [scene(s) for s in L if s['id'] in what.split(',')]
