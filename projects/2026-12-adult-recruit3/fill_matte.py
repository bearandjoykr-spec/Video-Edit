"""Fill holes in the subject matte (Joy, 7 Dec: classroom background). The AI matte cuts the black mic in front of Joy's mouth out,
so the classroom showed through her face. Every transparent area that does not touch the frame edge is filled, and the colour
comes from the original cut (main.mp4), so nothing is repainted. In: remotion/public/adult3/{main.mp4,matte.webm} → matte_filled.webm.
Run (repo root): tools/fx-venv/bin/python projects/2026-12-adult-recruit3/fill_matte.py"""
import subprocess, numpy as np, cv2, os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")); D = f"{R}/remotion/public/adult3"
W, H = 1080, 1920
rgb = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{D}/main.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
alp = subprocess.Popen(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", f"{D}/matte.webm", "-vf", "alphaextract", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "8M", "-row-mt", "1", "-deadline", "realtime", "-cpu-used", "8", f"{D}/matte_filled.webm"], stdin=subprocess.PIPE)
n = filled = 0
while True:
    a = alp.stdout.read(W * H); c = rgb.stdout.read(W * H * 3)
    if len(a) < W * H or len(c) < W * H * 3: break
    a = np.frombuffer(a, np.uint8).reshape(H, W).copy(); c = np.frombuffer(c, np.uint8).reshape(H, W, 3)
    solid = (a > 100).astype(np.uint8)
    bg = np.zeros((H + 2, W + 2), np.uint8); outside = (1 - solid).copy()
    for x, y in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)] + [(x, H - 1) for x in range(0, W, 40)] + [(x, 0) for x in range(0, W, 40)] + [(0, y) for y in range(0, H, 40)] + [(W - 1, y) for y in range(0, H, 40)]:
        if outside[y, x] == 1: cv2.floodFill(outside, bg, (x, y), 2)
    holes = (outside == 1)
    if holes.any():
        holes = cv2.dilate(holes.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
        a[holes] = 255; filled += 1
    enc.stdin.write(np.dstack([c, a]).tobytes()); n += 1
enc.stdin.close(); enc.wait()
print(n, "frames,", filled, "with holes filled")
