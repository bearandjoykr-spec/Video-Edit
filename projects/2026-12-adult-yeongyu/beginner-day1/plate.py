"""Mark (mirrored, evened colour) and Joy on the class cream, cut together by edl.py. Matte = hyperframes; fast blurred hands are
added back by colour difference from the empty wall (Mark: only in WAVES, with a wall measured in that clip, as his camera moved). fx-venv python plate.py workdir wall|<scene id>|join"""
import subprocess, sys, os, glob, re, numpy as np, cv2
from edl import layout
W0, what = sys.argv[1:3]; W, H = 1920, 1080; CREAM = np.array([0xFB, 0xF7, 0xEE], np.float32)
HANDS = {'J': [(560, 120, 1080, 1080), (1400, 120, 1920, 1080)], "M": [(300, 40, 1170, 690)]}; GAP = (1480, 600, 1760, 760)
WAVES = {'28'}   # his fast goodbye wave; the matte alone is cleaner everywhere else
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
    g = [1.0, 1.045, 1.09]; x = np.arange(256) / 255
    return np.stack([np.clip((x * k) ** .86, 0, 1) * 255 for k in g], 1).astype(np.float32)
LUT = grade_lut()
def grade(o):   # Mark's room light is yellow and dim; bring him near Joy's daylight
    y = np.stack([LUT[o[..., i], i] for i in range(3)], 2); l = y.mean(2, keepdims=True); return np.clip(l + (y - l) * .9, 0, 255)
def comp(w, o, m, wall, hands=True):
    a = m[..., 3].astype(np.float32) / 255
    if w == 'J':
        x0, y0, x1, y1 = GAP; r = o[y0:y1, x0:x1]; g = ((r.min(2) > 165) & (r.max(2).astype(int) - r.min(2) < 26)).astype(np.uint8)
        g = cv2.dilate(cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), np.ones((3, 3), np.uint8)).astype(np.float32)
        a[y0:y1, x0:x1] *= 1 - cv2.GaussianBlur(g, (5, 5), 0)
    else:   # drop loose specks (his door handle)
        a = np.clip((a - .1) / .9, 0, 1)
        n, lb, st, _ = cv2.connectedComponentsWithStats((a > .06).astype(np.uint8))
        for i in range(1, n):
            if st[i, 4] < 7000 or (st[i, 4] < 60000 and a[lb == i].mean() < .45): a[lb == i] = 0
    lo, sp = (4, 7) if w == 'J' else (7, 6)
    for x0, y0, x1, y1 in HANDS[w] if hands else []:
        d = cv2.GaussianBlur(np.linalg.norm(lab(o[y0:y1, x0:x1]) - wall[y0:y1, x0:x1], axis=2), (7, 7), 0); h = np.clip((d - lo) / sp, 0, 1)
        h *= cv2.dilate(cv2.morphologyEx((h > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8)), np.ones((41, 41), np.uint8))
        if w == 'M':   # soft edge so the box never shows
            yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0]; h *= np.clip((x1 - x0 - xx) / 50, 0, 1) * np.clip((y1 - y0 - yy) / 50, 0, 1)
        a[y0:y1, x0:x1] = np.maximum(a[y0:y1, x0:x1], h)
    a = a[..., None]; f = grade(o) if w == 'M' else o; out = f * a + CREAM * (1 - a)
    if w == 'M': out = cv2.warpAffine(out, np.float32([[1, 0, 45], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_CONSTANT, borderValue=CREAM.tolist())
    return (out + .5).astype(np.uint8)
def stream(w, f0, hands=True):   # composited frames of source w from frame f0 on
    a, b, n = next(c for c in CH[w] if c[0] <= f0 < c[1]); wall = local_wall(n) if w == 'M' and hands else np.load(f'{W0}/wall_{w}.npy')
    while True:
        for o, m in zip(rd(n + '.mp4', 'rgb24', 3, f0 - a), rd(n + '.webm', 'rgba', 4, f0 - a, *A)): yield f0, comp(w, o, m, wall, hands and not (w == 'M' and f0 > 16323)); f0 += 1
        nx = [c for c in CH[w] if c[0] == b]
        if not nx: return
        a, b, n = nx[0]; f0 = a
def measure(cs, every):
    s = np.zeros((H, W, 2), np.float32); k = np.zeros((H, W, 1), np.float32); sel = f"select='not(mod(n\\,{every}))'"
    for n in cs:
        for o, m in zip(rd(n + '.mp4', 'rgb24', 3, vf=sel), rd(n + '.webm', 'rgba', 4, 0, *A, vf=sel)):
            e = (cv2.dilate(m[..., 3], np.ones((61, 61), np.uint8)) < 6)[..., None].astype(np.float32); s += lab(o) * e; k += e
    ok = (k > 3).astype(np.float32); s = s / np.maximum(k, 1) * ok; big = lambda x: cv2.blur(cv2.blur(x, (401, 401)), (401, 401))
    return np.where(ok > 0, s, big(s) / np.maximum(big(ok), 1e-3)[..., None])
def local_wall(n): return measure([n], 8)
def wall():
    for w in CH: np.save(f'{W0}/wall_{w}.npy', measure([c[2] for c in CH[w]], 30)); print(w, 'wall')
def enc(f): return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'h264_videotoolbox', '-b:v', '26M', '-g', '30', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f], stdin=subprocess.PIPE)
def scene(sc):   # Mark's clips sit one frame behind his sound (measured against the original), hence the + 1
    e = enc(f"{W0}/plate/{sc['id']}.mp4"); last = None; prev_end = None
    for q in sc['pieces']:
        if sc['who'] is None:
            for _ in range(q['n']): e.stdin.write(np.broadcast_to(CREAM.astype(np.uint8), (H, W, 3)).tobytes())
            continue
        f0 = round(q['a'] * 30) + (sc['who'] == 'M'); L = q['b'] * 30 - q['a'] * 30; g = stream(sc['who'], f0, sc['who'] == 'J' or sc['id'] in WAVES); fi, fr = next(g); cut = prev_end is not None and abs(prev_end - q['a']) > .02; held = last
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
