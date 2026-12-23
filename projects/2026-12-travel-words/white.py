"""White background for one take (method of 2026-12-smalltalk-cards/white.py). Usage: white.py L|R [second out.png] ; renders/tw/<X>1080.mp4 + <X>_matte.webm -> <X>_white.mp4"""
import subprocess, sys, numpy as np, cv2
X = sys.argv[1]; D = "renders/tw"; W, H = 1080, 1920; PART = sys.argv[2:3] == ['part']; only = float(sys.argv[2]) if len(sys.argv) > 2 and not PART else None
SRC, MAT = f"{D}/{X}1080.mp4", f"{D}/{X}_matte.webm"
rd = lambda args, ch: subprocess.Popen(["ffmpeg", "-v", "error", *args, "-f", "rawvideo", "-"], stdout=subprocess.PIPE, bufsize=W * H * ch * 2)
ss = ["-ss", str(only)] if only is not None else (["-ss", f"{max(0, int(sys.argv[3]) / 30 - .005):.4f}"] if PART else []); END = int(sys.argv[4]) - int(sys.argv[3]) if PART else 10 ** 9
V = rd([*ss, "-i", SRC, "-pix_fmt", "bgr24"], 3); M = rd([*ss, "-c:v", "libvpx-vp9", "-i", MAT, "-vf", f"alphaextract,scale={W}:{H}:flags=bicubic", "-pix_fmt", "gray"], 1)
E = None if only is not None else subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "h264_videotoolbox", "-b:v", "24M", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-pix_fmt", "yuv420p", "-g", "15", sys.argv[5] if PART else f"{D}/{X}_white.mp4"], stdin=subprocess.PIPE)
_r = lambda src, pre, pix, ch: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *pre, "-i", src, "-vf", ("alphaextract," if ch == 1 else "") + "fps=3,scale=135:240:flags=area", "-pix_fmt", pix, "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 240, 135, ch)
_v, _a = _r(SRC, [], "bgr24", 3).astype(np.float32), _r(MAT, ["-c:v", "libvpx-vp9"], "gray", 1)[..., 0]
_n = min(len(_v), len(_a)); _v, _a = _v[:_n], np.stack([cv2.dilate(x, np.ones((7, 7))) < 8 for x in _a[:_n]])
_lum = np.where(_a, _v.mean(3), -1); _k = np.argsort(_lum, 0)[-min(8, _n)]; _p = np.take_along_axis(_v, _k[None, ..., None], 0)[0]; _m = (np.take_along_axis(_lum, _k[None], 0)[0] > 0).astype(np.float32)[..., None]
_f = lambda sg: (cv2.GaussianBlur(_p * _m, (0, 0), sg), cv2.GaussianBlur(_m, (0, 0), sg)[..., None])
(n1, d1), (n2, d2) = _f(5), _f(30); plate = cv2.resize((n1 + .05 * n2 / (d2 + 1e-4)) / (d1 + .05), (W, H)); n = 0
GAIN = np.array({"L": [1.07, 1.02, 1.06], "R": [1.05, 1.04, 1.03]}[X], np.float32)   # bgr: take the green wall cast off the pink take so the two match
while n < END:
    b = V.stdout.read(W * H * 3); a = M.stdout.read(W * H)
    if len(b) < W * H * 3 or len(a) < W * H: break
    im = np.frombuffer(b, np.uint8).reshape(H, W, 3); al = np.frombuffer(a, np.uint8).reshape(H, W)
    u = im.astype(np.float32) * 255 / np.maximum(plate, 60); lift = np.clip(u * 1.04, 0, 255)
    g = cv2.GaussianBlur(u, (0, 0), 1.0); dark = np.clip((255 - g.min(2) - 30) / 40, 0, 1); warm = np.clip((g[..., 2] - g[..., 0] - 9) / 16, 0, 1)
    df = np.maximum(dark, warm); df[1300:] = 0; df[:250] = 0; df[:, 820:] = 0          # the matte misses the mic and moving fingers; right of 820 is only her wall shadow
    sm = cv2.morphologyEx((df > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7)))
    nc, lb, st, _ = cv2.connectedComponentsWithStats(sm); keep = np.isin(lb, [i for i in range(1, nc) if st[i, 4] > 2500]).astype(np.uint8)
    inv = 1 - keep; nc, lb, st, _ = cv2.connectedComponentsWithStats(inv, connectivity=4)
    keep[np.isin(lb, [i for i in range(1, nc) if st[i, 4] < 1500])] = 1
    near = cv2.dilate(keep, np.ones((5, 5))); sd = cv2.GaussianBlur(np.maximum(df * near, keep), (0, 0), 1.8)
    wall = np.clip((40 - (255 - g.min(2))) / 14, 0, 1) * np.clip((14 - (g[..., 2] - g[..., 0])) / 6, 0, 1); wall[:, 420:] = 0; wall[:480] = 0; wall[1000:] = 0; wall = cv2.GaussianBlur(wall, (0, 0), 1.6)
    A = np.maximum(al.astype(np.float32) / 255 * (1 - wall), sd * (1 - wall))
    solid = np.maximum(cv2.erode(al, np.ones((13, 13))), cv2.erode(keep * 255, np.ones((5, 5)))); core = cv2.GaussianBlur(solid, (0, 0), 2.5).astype(np.float32) / 255 * (1 - wall)
    c = core[..., None]; fg = np.minimum(im * GAIN + 2, 255) * c + lift * (1 - c); o = A[..., None] * fg + (1 - A[..., None]) * 255
    o = np.clip(o, 0, 255).astype(np.uint8)
    if E is None: cv2.imwrite(sys.argv[3], o); break
    E.stdin.write(o.tobytes()); n += 1
V.kill(); M.kill()
if E: E.stdin.close(); E.wait(); print(X, n, "frames")
