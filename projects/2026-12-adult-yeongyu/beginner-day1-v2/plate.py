"""Mark (colour evened, a touch smaller, moved right to sit where Joy sits) and Joy on the class cream, cut together by edl.py. Matte = hyperframes.
The brown chair corners behind Mark's shoulders are removed by colour. fx-venv python plate.py workdir wall|<scene id>,...|join"""
import subprocess, sys, os, glob, re, numpy as np, cv2
from edl import layout
W0, what = sys.argv[1:3]; os.environ['ROOM'] = f'{W0}/room.npz'
from fill import fill; W, H = 1920, 1080; CREAM = np.array([0xFB, 0xF7, 0xEE], np.float32)
HANDS = {'J': [(480, 120, 1080, 1080), (1400, 120, 1920, 1080)]}
REPEAT = {('M', 9377)}   # one blurred frame of his thumb that cannot be cut out cleanly: show the frame before it again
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
def unwall(o, a, wall):   # Joy's hair edges still hold a little grey wall: turn just that grey into the cream
    band = cv2.GaussianBlur(cv2.dilate((a < .6).astype(np.uint8), np.ones((61, 61), np.uint8)).astype(np.float32), (31, 31), 0)
    if not hasattr(unwall, 'g'): unwall.g = CREAM / np.load(f'{W0}/wallrgb_J.npy')
    near = np.clip((13 - np.linalg.norm(lab(o) - wall, axis=2)) / 6, 0, 1) * band; near = cv2.GaussianBlur(near, (5, 5), 0)[..., None]
    f = o.astype(np.float32); return np.clip(f * (1 + (unwall.g * 1.02 - 1) * near), 0, 255)
def comp(w, o, m, wall, hands=True):
    a = m[..., 3].astype(np.float32) / 255
    if w == 'M':
        a, _ = fill(o, np.clip((a - .08) / .9, 0, 1).astype(np.float32))
        for x0, x1 in ((680, 880), (1320, 1510)):   # the chair never moves; only its brown corners go, not the shirt
            x = cv2.GaussianBlur(o[690:800, x0:x1], (5, 5), 0).astype(np.int16); s = a[690:800, x0:x1]; R, G, B = x[..., 0], x[..., 1], x[..., 2]
            br = ((R + G + B < 450) & (R - B > 34) & (R - G < (G - B) * 1.35 + 4) & (s > .03)).astype(np.uint8); outside = cv2.dilate((s < .04).astype(np.uint8), np.ones((9, 9), np.uint8))
            n, lb, st, _ = cv2.connectedComponentsWithStats(br); k = np.zeros(s.shape, np.uint8)
            for i in range(1, n):
                if st[i, 4] > 25 and (outside[lb == i] > 0).sum() > 5: k[lb == i] = 1
            if k.any(): s *= 1 - np.clip(cv2.GaussianBlur(cv2.dilate(k, np.ones((7, 7), np.uint8)).astype(np.float32), (5, 5), 0), 0, 1)
        n, lb, st, _ = cv2.connectedComponentsWithStats((a > .06).astype(np.uint8))   # loose specks
        for i in range(1, n):
            if st[i, 4] < 5000: a[lb == i] = 0
    lo, sp = 4, 7
    for x0, y0, x1, y1 in HANDS['J'] if w == 'J' else []:
        d = cv2.GaussianBlur(np.linalg.norm(lab(o[y0:y1, x0:x1]) - wall[y0:y1, x0:x1], axis=2), (7, 7), 0); h = np.clip((d - lo) / sp, 0, 1)
        h *= cv2.dilate(cv2.morphologyEx((h > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8)), np.ones((41, 41), np.uint8))
        a[y0:y1, x0:x1] = np.maximum(a[y0:y1, x0:x1], h)
    a = a[..., None]; f = grade(o) if w == 'M' else unwall(o, a[..., 0], wall); out = f * a + CREAM * (1 - a)
    if w == 'M': out = cv2.warpAffine(out, np.float32([[.95, 0, 175], [0, .95, H * .05]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=CREAM.tolist())
    return np.clip(out + .5, 0, 255).astype(np.uint8)
def stream(w, f0, hands=True):   # composited frames of source w from frame f0 on
    a, b, n = next(c for c in CH[w] if c[0] <= f0 < c[1]); wall = np.load(f'{W0}/wall_J.npy') if w == 'J' else None
    while True:
        for o, m in zip(rd(n + '.mp4', 'rgb24', 3, f0 - a), rd(n + '.webm', 'rgba', 4, f0 - a, *A)):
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
        f0 = round(q['a'] * 30); L = q['b'] * 30 - q['a'] * 30; g = stream(sc['who'], f0); fi, fr = next(g); cut = prev_end is not None and abs(prev_end - q['a']) > .02; held = last
        for i in range(q['n']):
            want = f0 + int(i * L / q['n'] + .001)
            while fi < want:
                try: fi, fr = next(g)
                except StopIteration: print('SHORT', sc['id'], q); break
            o = fr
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
