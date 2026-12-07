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
samp = {0: [], 1: []}; allj = []; allja = []; i = 0
while True:
    a = alp.stdout.read(W * H); c = rgb.stdout.read(W * H * 3)
    if len(a) < W * H or len(c) < W * H * 3: break
    shot = 0 if i < HKF else 1
    if i % (2 if shot == 0 else 3) == 0:
        a = cv2.resize(np.frombuffer(a, np.uint8).reshape(H, W), (w, h)); c = cv2.resize(np.frombuffer(c, np.uint8).reshape(H, W, 3), (w, h))
        bg = (a < 30).astype(np.uint8)                                     # clearly background, away from her edge, and connected
        ff = np.pad(1 - bg, 1); cv2.floodFill(ff, np.zeros((h + 4, w + 4), np.uint8), (0, 0), 2)   # to the frame edge (the AI's
        bg = (ff[1:-1, 1:-1] == 2).astype(np.uint8)                        # mic hole is enclosed, so the mic never becomes "background")
        free = cv2.erode(bg, K(6)) > 0
        if shot == 1: allj.append(c.copy()); allja.append(a.copy())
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
# Joy's own outline (Joy, 7 Dec: people walking behind her hair on the right still showed): where she usually is, plus 45 px.
# Her gesturing hand moves on the left and low, so those areas stay open; elsewhere nothing outside the outline is kept.
env = (np.median(np.stack(allja), axis=0) > 128).astype(np.uint8); del allja
env = cv2.dilate(env, K(22))
env[int(h * .62):, :] = 1; env[:, :int(w * .45)] = 1
ENV = cv2.GaussianBlur(cv2.resize(env, (W, H), interpolation=cv2.INTER_NEAREST).astype(np.float32), (0, 0), 3)
print("sofa zone px:", int(sofa_zone.sum()))
print("plates built:", {k: len(v) for k, v in samp.items()})

# full-resolution plates: B (colour behind her) and where it is known
PB = {sh: cv2.resize(np.nan_to_num(pl), (W, H)) for sh, pl in plates.items()}
PK = {sh: cv2.resize((~np.isnan(pl[..., 0])).astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0 for sh, pl in plates.items()}
if True:
    SOFA_P = cv2.resize(sofa_plate, (W, H)); SOFA_Z = cv2.resize(sofa_zone.astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0

PREV = None
def clean(a, c, shot):
    """Soft matte (Joy, 7 Dec: hands moving still showed the hallway; the mic flashed white). The AI's own soft alpha is kept so a
    blurred moving hand stays a blurred hand, and the hallway colour mixed into those pixels is taken out with the plate:
    F = (C - (1 - a) * B) / a. The sofa is removed, the dark mic and every dark hole are made solid, only the speaker is kept."""
    af = a.astype(np.float32) / 255; cf = c.astype(np.float32)
    global PREV
    still = np.ones((H, W), bool) if PREV is None else np.abs(cf - PREV).sum(axis=2) < 24
    PREV = cf
    if shot == 1:                                                          # the static sofa she sits on (a moving hand is never still)
        sofa = (SOFA_Z & still & (np.linalg.norm(cf - SOFA_P, axis=2) < 30)).astype(np.uint8)
        sofa = cv2.morphologyEx(sofa, cv2.MORPH_OPEN, K(6))               # whole sofa areas only, no speckles on a blurred hand
        af *= 1 - cv2.GaussianBlur(cv2.dilate(sofa, K(2)).astype(np.float32), (0, 0), 1.5)
    solid = (af > .5).astype(np.uint8)
    v = cv2.cvtColor(c, cv2.COLOR_RGB2HSV)[:, :, 2]
    dark = ((v < 75) & (cv2.dilate(solid, K(18)) > 0)).astype(np.uint8)  # the black mic (and her dark hair/cardigan)
    m = cv2.morphologyEx(solid | dark, cv2.MORPH_CLOSE, K(5))
    ff = np.pad(m, 1); cv2.floodFill(ff, np.zeros((H + 4, W + 4), np.uint8), (0, 0), 1)
    holes = (1 - ff[1:-1, 1:-1]).astype(np.uint8)
    nh, hl, hs, _ = cv2.connectedComponentsWithStats(holes); fill = np.zeros_like(holes)
    for j in range(1, nh):                                                 # holes that are not the empty background (the mic, its
        if hs[j, 4] >= 30000: continue                                     # fluffy grey edge) are filled; a gap that shows the wall
        r = hl == j                                                        # between hand and hair matches the plate and stays open
        kn = PK[shot][r]
        bgl = kn.mean() > .5 and np.linalg.norm(cf[r][kn[...]] - PB[shot][r][kn], axis=1).mean() < 35
        if hs[j, 4] < 1500 or not bgl: fill[r] = 1
    m = m | fill
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    keep = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8) if n > 2 else m
    micfill = ((dark & (1 - solid)) | fill) * cv2.erode(keep, K(15))       # the mic and its fluffy 1-2 px rim (deep inside her shape)
    micfill = cv2.dilate(micfill, K(4)) * cv2.erode(keep, K(8))
    af = np.maximum(af, ((dark | fill) * keep | micfill).astype(np.float32)) * (cv2.dilate(keep, K(12)) > 0)
    # hallway leaks (Joy, 7 Dec, 4th: holes in her moving sleeve). The AI shape is the base: her brown cardigan matches the brown
    # pillar, so only BRIGHT pixels (white hallway, wall, people's light clothes) that match the empty background are taken out.
    hsv = cv2.cvtColor(c, cv2.COLOR_RGB2HSV)
    d = cv2.GaussianBlur(np.linalg.norm(cf - PB[shot], axis=2), (0, 0), 1.5)
    leak = (PK[shot] & (d < 30) & (hsv[..., 2] > 140) & (hsv[..., 1] < 70)).astype(np.uint8)
    leak = cv2.morphologyEx(leak, cv2.MORPH_OPEN, K(2)) * (1 - ((dark | fill) * keep | micfill))
    af *= 1 - cv2.GaussianBlur(leak.astype(np.float32), (0, 0), 1.0)
    # the brown pillar in a gap between hand and hair: removed only while it is still (a moving sleeve never is), whole areas only
    stbg = (still & PK[shot] & (d < 20)).astype(np.uint8) * keep
    stbg = cv2.morphologyEx(stbg, cv2.MORPH_OPEN, K(4))
    nb_, lb_, sb_, _ = cv2.connectedComponentsWithStats(stbg)
    stbg = np.isin(lb_, [j for j in range(1, nb_) if sb_[j, 4] > 400]) & (micfill == 0) & ((dark | fill) == 0)
    af[stbg] = 0
    af = np.maximum(cv2.erode(af, K(1)), ((dark | fill) * keep | micfill).astype(np.float32))   # no white rim round her hair
    if shot == 1: af *= ENV
    af[af < .06] = 0
    # take the hallway colour out of soft (motion-blurred) pixels
    F = cf.copy(); soft = (af > 0) & (af < .98) & PK[shot]
    ae = np.maximum(af[soft], .6)[:, None]
    F[soft] = np.clip((cf[soft] - (1 - ae) * PB[shot][soft]) / ae, 0, 255)
    return F.astype(np.uint8), af, (dark & (1 - solid))

rgb = subprocess.Popen(rgb_cmd, stdout=subprocess.PIPE); alp = subprocess.Popen(alp_cmd, stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "10M", "-row-mt", "1", "-deadline", "realtime", "-cpu-used", "8", f"{D}/matte_filled.webm"], stdin=subprocess.PIPE)
k = 0
def read():
    global k
    a = alp.stdout.read(W * H); c = rgb.stdout.read(W * H * 3)
    if len(a) < W * H or len(c) < W * H * 3: return None
    a = np.frombuffer(a, np.uint8).reshape(H, W); c = np.frombuffer(c, np.uint8).reshape(H, W, 3)
    F, af, mic = clean(a, c, 0 if k < HKF else 1); k += 1; return F, af, mic

buf = [read(), read()]; prev = None; n = 0
while buf[0] is not None:
    F, af, mic = buf[0]; nxt = buf[1]
    zone = cv2.dilate(mic, K(25)) > 0                                       # steady mic: solid if solid in a neighbouring frame too
    if zone.any():
        nb = [(x[1] > .5).astype(np.float32) for x in (prev, nxt) if x is not None]
        if nb: af[zone] = np.maximum(af[zone], (np.mean([(af > .5).astype(np.float32)] + nb, axis=0)[zone] >= .34).astype(np.float32))
    enc.stdin.write(np.dstack([F, (af * 255).astype(np.uint8)]).tobytes()); n += 1
    prev = buf[0]; buf = [buf[1], read() if buf[1] is not None else None]
enc.stdin.close(); enc.wait()
print(n, "frames ->", f"{D}/matte_filled.webm")
