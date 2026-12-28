"""Put a cut-out clip of Joy (webm with alpha) on the class cream.
The matte drops fast, blurred hands, so beside her head they are added back by colour difference from the empty wall
(chroma only, so shadows stay out). Wall colour left in the gap by the right shoulder is cleared.
fx-venv python composite.py original.mp4 matte.webm out.mp4"""
import subprocess, sys, numpy as np, cv2
org, src, out = sys.argv[1:4]; W, H = 1920, 1080; CREAM = np.array([0xFB, 0xF7, 0xEE], np.float32)
HANDS = [(560, 120, 1080, 1080), (1400, 120, 1920, 1080)]; GAP = (1480, 600, 1760, 760)
def rd(f, fmt, *pre): return subprocess.Popen(["ffmpeg", "-v", "error", *pre, "-i", f, "-f", "rawvideo", "-pix_fmt", fmt, "-"], stdout=subprocess.PIPE)
def frames(p, c):
    while len(b := p.stdout.read(W * H * c)) == W * H * c: yield np.frombuffer(b, np.uint8).reshape(H, W, c)
def lab(x): return cv2.cvtColor(x, cv2.COLOR_RGB2LAB)[..., 1:].astype(np.float32)
A = ("-c:v", "libvpx-vp9")
s = np.zeros((H, W, 2), np.float32); k = np.zeros((H, W, 1), np.float32)   # empty-wall colour, from frames where she isn't there
for i, (o, m) in enumerate(zip(frames(rd(org, "rgb24"), 3), frames(rd(src, "rgba", *A), 4))):
    if i % 6 == 0:
        e = (cv2.dilate(m[..., 3], np.ones((21, 21), np.uint8)) < 6)[..., None].astype(np.float32); s += lab(o) * e; k += e
ok = (k > 5).astype(np.float32); s = s / np.maximum(k, 1) * ok; big = lambda x: cv2.blur(cv2.blur(x, (401, 401)), (401, 401))
wall = np.where(ok > 0, s, big(s) / np.maximum(big(ok), 1e-3)[..., None])   # fill the part she always covers from the wall around it
w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "h264_videotoolbox", "-b:v", "40M", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE)
n = 0
for o, m in zip(frames(rd(org, "rgb24"), 3), frames(rd(src, "rgba", *A), 4)):
    a = m[..., 3].astype(np.float32) / 255
    x0, y0, x1, y1 = GAP; r = o[y0:y1, x0:x1]; g = ((r.min(2) > 165) & (r.max(2).astype(int) - r.min(2) < 26)).astype(np.uint8)
    g = cv2.dilate(cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), np.ones((3, 3), np.uint8)).astype(np.float32)
    a[y0:y1, x0:x1] *= 1 - cv2.GaussianBlur(g, (5, 5), 0)
    for x0, y0, x1, y1 in HANDS:
        d = cv2.GaussianBlur(np.linalg.norm(lab(o[y0:y1, x0:x1]) - wall[y0:y1, x0:x1], axis=2), (7, 7), 0)
        h = np.clip((d - 4) / 7, 0, 1)
        h *= cv2.dilate(cv2.morphologyEx((h > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8)), np.ones((41, 41), np.uint8))
        a[y0:y1, x0:x1] = np.maximum(a[y0:y1, x0:x1], h)
    a = a[..., None]; w.stdin.write((o * a + CREAM * (1 - a) + .5).astype(np.uint8).tobytes()); n += 1
w.stdin.close(); w.wait(); print(out, n, "frames")
