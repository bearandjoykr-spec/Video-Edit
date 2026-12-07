"""Clean subject matte for 성인 영유 모집 3 (Joy, 7 Dec: "마이크가 너무 번쩍거려, 뒤에 지나가는 사람들 안 보이게, 내 모습 제대로 본 떠줘").
The AI matte (hyperframes, CoreML, --quality best) drops the black mic in front of the mouth on some frames and not others (flicker), and
its soft edges let the hallway behind (people walking past) show through. Per frame:
 1. mic: dark pixels (the black foam mic, her hair, her cardigan) next to the subject are made solid, and every enclosed hole is filled;
 2. only the largest shape (the speaker) is kept;
 3. the edge is pulled in 2 px, hardened (no half-transparent hallway) and eased with a 1 px blur; alpha is averaged with the neighbouring frames
    inside the mic area only, so nothing blinks.
Colour comes from the original cut (main.mp4). In: remotion/public/adult3/{main.mp4,matte_best.webm} → matte_filled.webm.
Run (repo root): tools/fx-venv/bin/python projects/2026-12-adult-recruit3/fill_matte.py [matte.webm]"""
import subprocess, sys, os, numpy as np, cv2
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")); D = f"{R}/remotion/public/adult3"
SRC = sys.argv[1] if len(sys.argv) > 1 else f"{D}/matte_best.webm"
W, H = 1080, 1920
rgb = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{D}/main.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
alp = subprocess.Popen(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", SRC, "-vf", "alphaextract", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "10M", "-row-mt", "1", "-deadline", "realtime", "-cpu-used", "8", f"{D}/matte_filled.webm"], stdin=subprocess.PIPE)
K = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))

def clean(a, c):
    solid = (a > 128).astype(np.uint8)
    # 1. dark pixels hugging the subject (mic foam is near-black; the hallway is bright)
    v = cv2.cvtColor(c, cv2.COLOR_RGB2HSV)[:, :, 2]
    near = cv2.dilate(solid, K(18)); dark = ((v < 70) & (near > 0)).astype(np.uint8)
    m = solid | dark
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, K(6))
    # enclosed holes
    ff = m.copy(); msk = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff, msk, (0, 0), 1)
    m = m | (1 - ff)
    # 2. keep the speaker only
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 2: m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    m = cv2.erode(m, K(2))                                            # no light rim from the hallway around her hair
    return m, (dark & (1 - solid))

frames = []
def read():
    a = alp.stdout.read(W * H); c = rgb.stdout.read(W * H * 3)
    if len(a) < W * H or len(c) < W * H * 3: return None
    a = np.frombuffer(a, np.uint8).reshape(H, W); c = np.frombuffer(c, np.uint8).reshape(H, W, 3)
    m, mic = clean(a, c); return c, m, mic

buf = [read(), read()]; prev = None; n = 0
while buf[0] is not None:
    c, m, mic = buf[0]; nxt = buf[1]
    # 3. steady the mic area across neighbouring frames, then a hard edge eased by a 1 px blur
    f = m.astype(np.float32)
    zone = cv2.dilate(mic, K(25)) > 0
    if zone.any():
        nb = [x[1].astype(np.float32) for x in (prev, nxt) if x is not None]
        if nb: f[zone] = np.maximum(f[zone], np.mean([f] + nb, axis=0)[zone] >= .34)
    alpha = cv2.GaussianBlur((f * 255).astype(np.uint8), (0, 0), 1.0)
    enc.stdin.write(np.dstack([c, alpha]).tobytes()); n += 1
    prev = buf[0]; buf = [buf[1], read() if buf[1] is not None else None]
enc.stdin.close(); enc.wait()
print(n, "frames ->", f"{D}/matte_filled.webm")
