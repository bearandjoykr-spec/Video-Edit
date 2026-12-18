"""부모 버전 표현 reel: steady matte for Joy (same fix as the 혼잣말 and 귀찮아 reels: hands, mouth, mic never blink see-through).
Takes colour from the real cut (main.mp4) and the alpha from the AI matte, then:
  hard threshold (anything the model half-believes is her becomes solid) -> close small gaps -> fill every hole inside
  her silhouette (mouth, teeth, mic) -> 3-frame temporal max so thin fingers never blink out -> soft 2 px edge.
Run (repo root): tools/fx-venv/bin/python projects/2026-12-parent-phrases/fix_matte.py"""
import subprocess
import cv2, numpy as np

R = "remotion/public/parent"
W, H = 1080, 1920; N = W * H
col = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{R}/main.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
mat = subprocess.Popen(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", f"{R}/joy.webm", "-f", "rawvideo", "-pix_fmt", "rgba", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-crf", "20", "-b:v", "0", "-row-mt", "1", "-auto-alt-ref", "0", f"{R}/joy_fixed.webm"], stdin=subprocess.PIPE)
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))

def solid(a):
    s = (a > 40).astype(np.uint8)
    s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, K)
    pad = np.pad(s, 1); flood = pad.copy(); m = np.zeros((H + 4, W + 4), np.uint8)
    cv2.floodFill(flood, m, (0, 0), 1)
    return (pad | (1 - flood))[1:-1, 1:-1].astype(np.uint8)

hist, n = [], 0
while True:
    c = col.stdout.read(N * 3); a = mat.stdout.read(N * 4)
    if len(c) < N * 3 or len(a) < N * 4:
        break
    rgb = np.frombuffer(c, np.uint8).reshape(H, W, 3)
    s = solid(np.frombuffer(a, np.uint8).reshape(H, W, 4)[:, :, 3])
    hist = (hist + [s])[-3:]
    m = np.maximum.reduce(hist) if len(hist) > 1 else s
    alpha = cv2.GaussianBlur(m * 255, (5, 5), 0)
    enc.stdin.write(np.dstack([rgb, alpha]).tobytes()); n += 1
enc.stdin.close(); enc.wait()
print(n, "frames")
