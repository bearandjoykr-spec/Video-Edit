"""Mark only, whole video, wall colour removed from between the hair strands -> renders/ym/k{0-7}.webm, joined to remotion/public/ym/mark.webm
Near the edge of the AI matte, pixels as bright as the wall behind become see-through and the rest lose the wall's tint; skin (red) is protected.
Usage: tools/fx-venv/bin/python projects/2026-12-yeongyu-mark/cutout.py 0-7   |   cutout.py test 150 394 ... -> renders/ym/ct.png"""
import subprocess, sys, numpy as np, cv2
O = "renders/ym/"; W, H, N = 1080, 1920, 1834
def rd(src, a, b, fmt, pre=(), vf="null"):
    return subprocess.Popen(["ffmpeg", "-v", "error", *pre, "-i", src, "-vf", f"trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,{vf}", "-pix_fmt", fmt, "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
LOST = [(1034, 1047, 1032, 1049), (1180, 1204, 1177, 1206)]                              # his hand on his chest: the AI drops the right shoulder; borrow it from good frames either side
def cut(f, A):
    A = A.astype(np.float32) / 255; y = np.arange(H, dtype=np.float32)[:, None]
    g = cv2.GaussianBlur(f, (0, 0), 3); wall = ((cv2.cvtColor(g, cv2.COLOR_BGR2GRAY) > 150) & (cv2.cvtColor(g, cv2.COLOR_BGR2LAB)[..., 1] < 140)).astype(np.uint8)   # low down the AI misses sleeves: there, all but the bright wall is Mark
    body = 1 - cv2.dilate(cv2.morphologyEx(wall, cv2.MORPH_OPEN, np.ones((9, 9))), np.ones((5, 5))); w = np.interp(y, [1300, 1340], [0, 1]).astype(np.float32)
    A = A * (1 - w) + cv2.GaussianBlur(body.astype(np.float32), (0, 0), 1.5) * w; F = f.astype(np.float32); s = 4
    out = (cv2.dilate(A, np.ones((25, 25))) < .02).astype(np.float32); out[1300:] = 0                      # surely wall
    d = lambda x: cv2.resize(x, (W // s, H // s), interpolation=cv2.INTER_AREA); o = d(out); num = d(F * out[..., None])
    B = 0; wt = 0
    for g, k in ((8, 1), (25, .02), (80, .0004)): B = B + k * cv2.GaussianBlur(num, (0, 0), g); wt = wt + k * cv2.GaussianBlur(o, (0, 0), g)
    B = cv2.resize(B / (wt[..., None] + 1e-6), (W, H))                                        # wall colour carried in under the hair
    L = lambda x: x @ np.array([.114, .587, .299], np.float32); r = L(F) / np.maximum(L(B), 1)
    key = np.clip((.93 - r) / .27, 0, 1)
    lab = cv2.cvtColor(cv2.GaussianBlur(f, (0, 0), 2), cv2.COLOR_BGR2LAB); skin = np.clip((lab[..., 1].astype(np.float32) - 141) / 6, 0, 1)
    dist = cv2.distanceTransform((A > .5).astype(np.uint8), cv2.DIST_L2, 5)
    reach = np.interp(y, [760, 900], [95, 9]).astype(np.float32)                           # deep in the hair, thin along face and coat
    band = np.clip((reach - dist) / (reach * .3), 0, 1)
    low = np.interp(y, [840, 900], [0, 1]).astype(np.float32)                                # coat: no keying, just a 4 px trim, and no orange chair behind the shoulders
    chair = ((lab[..., 2] > 153) & (lab[..., 1] < 143) & (dist < 34) & (y < 1250)).astype(np.float32); chair = cv2.GaussianBlur(cv2.dilate(chair, np.ones((5, 5))), (0, 0), 1.5) * low
    trim = cv2.GaussianBlur(np.clip((dist - 3) / 2, 0, 1), (0, 0), 1) * (1 - chair); key = key * (1 - low) + low
    k = key * (1 - skin) + np.clip(dist / 3, 0, 1) * skin; a = A * (1 - band * (1 - k)); a = a * (1 - low) + np.minimum(a, trim) * low
    C = (F - (1 - a[..., None]) * B) / np.maximum(a[..., None], .25); m = (band * (1 - skin) * (1 - low))[..., None]; C = F * (1 - m) + C * m
    return np.dstack([C, a * 255]).clip(0, 255).astype(np.uint8)
def frames(a, b):
    r1 = rd("remotion/public/ym/main.mp4", a, b, "bgr24"); r2 = rd("renders/ym/ai.webm", a, b, "gray", ["-c:v", "libvpx-vp9"], "alphaextract")
    ref = {k: np.frombuffer(rd(O + "ai.webm", k, k + 1, "gray", ["-c:v", "libvpx-vp9"], "alphaextract").stdout.read(W * H), np.uint8).reshape(H, W).astype(np.float32) for lo, hi, *R in LOST if a <= hi and b > lo for k in R}
    n = a - 1
    while len(q := r1.stdout.read(W * H * 3)) == W * H * 3:
        n += 1; A = np.frombuffer(r2.stdout.read(W * H), np.uint8).reshape(H, W)
        for lo, hi, p, e in LOST:
            if lo <= n <= hi: t = (n - p) / (e - p); M = np.clip((ref[p] * (1 - t) + ref[e] * t - 64) * 2, 0, 255); M[:850] = 0; M[:945, :830] = 0; M[:, :640] = 0; A = np.maximum(A, M).astype(np.uint8)
        yield cut(np.frombuffer(q, np.uint8).reshape(H, W, 3), A)
if sys.argv[1] == "test":
    T = []
    for n in map(int, sys.argv[2:]):
        x = next(frames(n, n + 1)).astype(np.float32); a = x[..., 3:] / 255; T.append((x[..., :3] * a + np.array([230, 204, 174]) * (1 - a))[200:])
    cv2.imwrite(O + "ct.png", np.hstack(T).astype(np.uint8))
else:
    i = int(sys.argv[1]); a, b = N * i // 8, N * (i + 1) // 8
    e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuva420p", "-c:v", "libvpx-vp9", "-crf", "16", "-b:v", "0", "-cpu-used", "6", "-deadline", "realtime", "-row-mt", "1", "-auto-alt-ref", "0", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", f"{O}k{i}.webm"], stdin=subprocess.PIPE)
    for x in frames(a, b): e.stdin.write(x.tobytes())
    e.stdin.close(); e.wait()
