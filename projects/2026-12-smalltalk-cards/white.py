"""Pure white background: lift the wall to white (divide by a smooth wall plate), keep Joy's own pixels inside the matte. main.mp4 + matte.webm -> white.mp4 (with voice)"""
import subprocess, numpy as np, cv2, sys
D = "remotion/public/stc"; W, H = 1080, 1920; only = float(sys.argv[1]) if len(sys.argv) > 1 else None
rd = lambda args, ch: subprocess.Popen(["ffmpeg", "-v", "error", *args, "-f", "rawvideo", "-"], stdout=subprocess.PIPE, bufsize=W * H * ch * 2)
ss = ["-ss", str(only)] if only is not None else []
V = rd([*ss, "-i", f"{D}/main.mp4", "-pix_fmt", "bgr24"], 3); M = rd([*ss, "-c:v", "libvpx-vp9", "-i", f"{D}/matte.webm", "-vf", "alphaextract", "-pix_fmt", "gray"], 1)
E = None if only is not None else subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", f"{D}/main.mp4", "-map", "0:v", "-map", "1:a", "-c:v", "h264_videotoolbox", "-b:v", "24M", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-pix_fmt", "yuv420p", "-g", "15", "-c:a", "copy", f"{D}/white.mp4"], stdin=subprocess.PIPE)
# static wall plate: brightest wall seen at each spot over the whole clip (the tripod does not move), so a hand the matte missed never counts as wall
_r = lambda src, pre, pix, ch: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *pre, "-i", f"{D}/{src}", "-vf", ("alphaextract," if ch == 1 else "") + "fps=3,scale=135:240:flags=area", "-pix_fmt", pix, "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 240, 135, ch)
_v, _a = _r("main.mp4", [], "bgr24", 3).astype(np.float32), _r("matte.webm", ["-c:v", "libvpx-vp9"], "gray", 1)[..., 0]
_n = min(len(_v), len(_a)); _v, _a = _v[:_n], np.stack([cv2.dilate(x, np.ones((7, 7))) < 8 for x in _a[:_n]])
_lum = np.where(_a, _v.mean(3), -1); _k = np.argsort(_lum, 0)[-8]; _p = np.take_along_axis(_v, _k[None, ..., None], 0)[0]; _m = (np.take_along_axis(_lum, _k[None], 0)[0] > 0).astype(np.float32)[..., None]
_f = lambda sg: (cv2.GaussianBlur(_p * _m, (0, 0), sg), cv2.GaussianBlur(_m, (0, 0), sg)[..., None])
(n1, d1), (n2, d2) = _f(5), _f(30); plate = cv2.resize((n1 + .05 * n2 / (d2 + 1e-4)) / (d1 + .05), (W, H)); n = 0
while True:
    b = V.stdout.read(W * H * 3); a = M.stdout.read(W * H)
    if len(b) < W * H * 3 or len(a) < W * H: break
    im = np.frombuffer(b, np.uint8).reshape(H, W, 3); al = np.frombuffer(a, np.uint8).reshape(H, W)
    u = im.astype(np.float32) * 255 / np.maximum(plate, 60); lift = np.clip(u * 1.04, 0, 255)
    # the matte misses the mic and moving fingers. After dividing by the wall, wall = neutral white; skin stays warm (r > b) even when bright, the mic stays dark
    g = cv2.GaussianBlur(u, (0, 0), 1.0); dark = np.clip((255 - g.min(2) - 30) / 40, 0, 1); warm = np.clip((g[..., 2] - g[..., 0] - 9) / 16, 0, 1)
    df = np.maximum(dark, warm); df[1200:] = 0; df[:250] = 0
    sm = cv2.morphologyEx((df > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7)))
    nc, lb, st, _ = cv2.connectedComponentsWithStats(sm); keep = np.isin(lb, [i for i in range(1, nc) if st[i, 4] > 2500]).astype(np.uint8)
    inv = 1 - keep; nc, lb, st, _ = cv2.connectedComponentsWithStats(inv, connectivity=4)            # pin-holes inside the palm or mic
    keep[np.isin(lb, [i for i in range(1, nc) if st[i, 4] < 1500])] = 1
    near = cv2.dilate(keep, np.ones((5, 5))); sd = cv2.GaussianBlur(np.maximum(df * near, keep), (0, 0), 1.8)
    # wall seen between fingers although the matte says "person": neutral and white
    wall = np.clip((40 - (255 - g.min(2))) / 14, 0, 1) * np.clip((14 - (g[..., 2] - g[..., 0])) / 6, 0, 1); wall[:, 420:] = 0; wall[:480] = 0; wall[1300:] = 0; wall = cv2.GaussianBlur(wall, (0, 0), 1.6)
    A = np.maximum(al.astype(np.float32) / 255 * (1 - wall), sd * (1 - wall))
    solid = np.maximum(cv2.erode(al, np.ones((13, 13))), cv2.erode(keep * 255, np.ones((5, 5)))); core = cv2.GaussianBlur(solid, (0, 0), 2.5).astype(np.float32) / 255 * (1 - wall)
    c = core[..., None]; fg = im * c + lift * (1 - c); o = A[..., None] * fg + (1 - A[..., None]) * 255
    o = np.clip(o * 1.05 + 2, 0, 255).astype(np.uint8)  # a touch brighter so she sits in the white
    if E is None: cv2.imwrite(sys.argv[2], o); break
    E.stdin.write(o.tobytes()); n += 1
if E: E.stdin.close(); E.wait(); print(n, "frames")
