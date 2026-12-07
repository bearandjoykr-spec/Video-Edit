"""Clean subject matte for 성인 영유 모집 3 (Joy, 7 Dec: "마이크가 번쩍거려", "뒤에 지나가는 사람들 안 보이게", "손을 움직일 때 뒤에 배경이
너무 잘 보여, 제대로 본 떠줘").
The AI matte (hyperframes, CoreML, --quality best) counts the beige sofa and bits of the hallway as "her" whenever her hand moves over
them, and drops the black mic on some frames. The camera does not move, so:
 0. a clean background plate is built per shot (Mark's hook, Joy's part): the median of the original frames where the AI says "background";
 1. a pixel stays "her" only if it differs from the plate: by 42 where the AI is unsure (motion blur), by 24 where it is sure
    (so the static sofa drops but her hand over the sofa stays); sofa, wall and passers-by drop out;
 1b. the sofa Joy sits on (always inside the AI matte): static, sofa-coloured pixels on the lower sides that still match the
    all-frame median are removed, so her hand passing over it stays;
 2. mic: dark pixels next to her that also differ from the plate are added, enclosed holes are filled, only the largest shape is kept;
 3. hard edge pulled in 1 px, eased with a 1 px blur; inside the mic area alpha is steadied with the neighbouring frames.
Colour comes from the original cut (main.mp4). In: remotion/public/adult3/{main.mp4,matte_best.webm} → matte_filled.webm.
Run (repo root): tools/fx-venv/bin/python projects/2026-12-adult-recruit3/fill_matte.py"""
import json, subprocess, os, numpy as np, cv2
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")); D = f"{R}/remotion/public/adult3"
SRC = f"{D}/matte_best.webm"; W, H = 1080, 1920; w, h = W // 2, H // 2
HKF = int(round(json.load(open(f"{R}/remotion/src/adult3.json"))["hook"] * 30))
K = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
rgb_cmd = ["ffmpeg", "-v", "error", "-i", f"{D}/main.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
alp_cmd = ["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", SRC, "-vf", "alphaextract", "-f", "rawvideo", "-pix_fmt", "gray", "-"]

# 0. background plates (half resolution)
rgb = subprocess.Popen(rgb_cmd, stdout=subprocess.PIPE); alp = subprocess.Popen(alp_cmd, stdout=subprocess.PIPE)
samp = {0: [], 1: []}; allj = []; i = 0
while True:
    a = alp.stdout.read(W * H); c = rgb.stdout.read(W * H * 3)
    if len(a) < W * H or len(c) < W * H * 3: break
    shot = 0 if i < HKF else 1
    if i % (2 if shot == 0 else 3) == 0:
        a = cv2.resize(np.frombuffer(a, np.uint8).reshape(H, W), (w, h)); c = cv2.resize(np.frombuffer(c, np.uint8).reshape(H, W, 3), (w, h))
        free = cv2.erode((a < 30).astype(np.uint8), K(6)) > 0               # clearly background, away from her edge
        if shot == 1: allj.append(c.copy())
        f = c.astype(np.float32); f[~free] = np.nan; samp[shot].append(f.astype(np.float16))
    i += 1
plates = {}
for shot, fr in samp.items():
    st = np.stack(fr); plate = np.full((h, w, 3), np.nan, np.float32)
    for y in range(0, h, 60): plate[y:y + 60] = np.nanmedian(st[:, y:y + 60].astype(np.float32), axis=0)
    seen = np.mean(~np.isnan(st[..., 0]), axis=0)
    plate[seen < .12] = np.nan                                             # rarely uncovered: unknown, trust the AI there
    plates[shot] = plate; del st
# the sofa Joy sits on: the AI always counts it as "her", so it is found as static, sofa-coloured pixels on the lower sides
st = np.stack(allj); sofa_plate = np.median(st, axis=0).astype(np.float32); sofa_sd = st.std(axis=0).mean(axis=2); del st, allj
lab = cv2.cvtColor(sofa_plate.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
ref = lab[h * 13 // 20:h * 19 // 20, :w // 30].reshape(-1, 3).mean(0)                 # bottom-left corner: pure sofa
yy, xx = np.mgrid[0:h, 0:w]
sofa_zone = (np.linalg.norm(lab - ref, axis=2) < 24) & (yy > h * .55) & ((xx < w * .3) | (xx > w * .72))
print("sofa zone px:", int(sofa_zone.sum()))
print("plates built:", {k: len(v) for k, v in samp.items()})

def clean(a, c, shot):
    solid = (a > 128).astype(np.uint8)
    plate = plates[shot]; ch = cv2.resize(c, (w, h)).astype(np.float32)
    d = np.sqrt(np.sum((ch - plate) ** 2, axis=2)); d[np.isnan(d)] = 999
    ah = cv2.resize(a, (w, h))
    thr = np.where(ah >= 235, 24, 42)                                      # confident pixels: only near-exact plate matches (the static sofa) drop
    differs = cv2.resize((d > thr).astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST)
    differs = cv2.morphologyEx(differs, cv2.MORPH_OPEN, K(2))
    m = solid & differs                                                    # 1. sofa / hallway / passers-by out
    if shot == 1:                                                          # the static sofa (unless her hand is over it)
        ds = np.linalg.norm(ch - sofa_plate, axis=2)
        sofa = cv2.resize((sofa_zone & (ds < 30)).astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST)
        m = m & (1 - cv2.dilate(sofa, K(2)))
    v = cv2.cvtColor(c, cv2.COLOR_RGB2HSV)[:, :, 2]
    dark = ((v < 70) & (cv2.dilate(m, K(18)) > 0) & (differs > 0)).astype(np.uint8)   # 2. the black mic
    m = cv2.morphologyEx(m | dark, cv2.MORPH_CLOSE, K(5))
    ff = np.pad(m, 1); cv2.floodFill(ff, np.zeros((H + 4, W + 4), np.uint8), (0, 0), 1)   # from every edge: background cut off by her arm
    holes = (1 - ff[1:-1, 1:-1]).astype(np.uint8)                                         # at the frame edge is not a hole
    nh, hl, hs, _ = cv2.connectedComponentsWithStats(holes)
    small = np.isin(hl, [j for j in range(1, nh) if hs[j, 4] < 7000])                     # mic-sized holes only; a gap between
    m = m | small.astype(np.uint8)                                                         # her hand and hair stays open
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 2: m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    return cv2.erode(m, K(1)), (dark & (1 - solid))

rgb = subprocess.Popen(rgb_cmd, stdout=subprocess.PIPE); alp = subprocess.Popen(alp_cmd, stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "10M", "-row-mt", "1", "-deadline", "realtime", "-cpu-used", "8", f"{D}/matte_filled.webm"], stdin=subprocess.PIPE)
k = 0
def read():
    global k
    a = alp.stdout.read(W * H); c = rgb.stdout.read(W * H * 3)
    if len(a) < W * H or len(c) < W * H * 3: return None
    a = np.frombuffer(a, np.uint8).reshape(H, W); c = np.frombuffer(c, np.uint8).reshape(H, W, 3)
    m, mic = clean(a, c, 0 if k < HKF else 1); k += 1; return c, m, mic

buf = [read(), read()]; prev = None; n = 0
while buf[0] is not None:
    c, m, mic = buf[0]; nxt = buf[1]
    f = m.astype(np.float32); zone = cv2.dilate(mic, K(25)) > 0               # 3. steady mic
    if zone.any():
        nb = [x[1].astype(np.float32) for x in (prev, nxt) if x is not None]
        if nb: f[zone] = np.maximum(f[zone], np.mean([f] + nb, axis=0)[zone] >= .34)
    alpha = cv2.GaussianBlur((f * 255).astype(np.uint8), (0, 0), 1.0)
    enc.stdin.write(np.dstack([c, alpha]).tobytes()); n += 1
    prev = buf[0]; buf = [buf[1], read() if buf[1] is not None else None]
enc.stdin.close(); enc.wait()
print(n, "frames ->", f"{D}/matte_filled.webm")
