"""Joy's real footage, untouched background: picture 250 px lower (the plain wall above is continued by mirroring), brighter warm skin, tiny punch-ins on cuts.
Joy, 28 Dec 2026: no made-up background, it looks like AI.
Usage: tools/fx-venv/bin/python projects/2026-12-it-happens/build.py frame T out.png ... | part A B out.mp4"""
import json, subprocess, sys, numpy as np, cv2
W, H, FPS, DY = 1080, 1920, 30, 250; J = json.load(open("remotion/src/data/itHappens.json")); ZO = [1.0, 1.05]
v8 = np.arange(256) / 255; LUT = np.stack([v8 ** g * 255 for g in (.93, .88, .82)], -1).round().astype(np.uint8)[None]
def look(f, n):
    z = ZO[sum(n / FPS >= c - 1e-3 for c in J["cuts"]) % 2]; f = cv2.LUT(f, LUT)
    top = f[:DY][::-1]; g = np.vstack([top, f[:H - DY]])
    return cv2.warpAffine(g, np.float32([[z, 0, 540 * (1 - z)], [0, z, 930 * (1 - z)]]), (W, H), flags=cv2.INTER_CUBIC) if z != 1 else g
def read(a, n):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, a / FPS - .005):.4f}", "-i", "renders/ih/cut.mp4", "-frames:v", str(n), "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
if sys.argv[1] == "frame":
    for k in range(2, len(sys.argv), 2): n = round(float(sys.argv[k]) * FPS); cv2.imwrite(sys.argv[k + 1], look(next(read(n, 1)), n))
else:
    a, b = int(sys.argv[2]), int(sys.argv[3])
    P = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "h264_videotoolbox", "-b:v", "26M", "-g", "30", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", sys.argv[4]], stdin=subprocess.PIPE)
    for i, f in enumerate(read(a, b - a)): P.stdin.write(look(f, a + i).tobytes())
    P.stdin.close(); P.wait(); print("part", a, b)
