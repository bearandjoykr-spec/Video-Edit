"""Christmas message reel (25 Dec 2026): Joy in a drawn, twinkling Christmas room, Mark's second take as a letter, Joy's goodbye.
Usage (repo root): tools/fx-venv/bin/python projects/2026-12-christmas/build.py [timeline|part A B out.mp4|frame T out.png ...]
-> remotion/src/data/christmas.json, renders/xm/voice.wav, renders/xm/base*.mp4"""
import json, subprocess, sys, numpy as np, cv2, soundfile as sf
RAW, MK, MATTE = "raw-footage/christmas.mp4", "raw-footage/christmas-mark.wav", "renders/xm/matte.webm"
W, H, FPS, DY = 1080, 1920, 30, 170      # DY: Joy sits lower so the title fits above her head inside the safe zone
A, B = (0.0, 8.42), (11.36, 17.70)       # Joy: opening, goodbye (source seconds)
# Mark, second take only: phrases (source seconds) and their words
PH = [[(36.10, 38.40, "Thank you for being | in my life this year.")],
      [(38.90, 40.95, "You made the hard days easier,"), (41.08, 43.05, "and the good days even better.")],
      [(43.74, 45.42, "I don't say it often enough,"), (45.60, 47.45, "but I'm so glad I have you.")],
      [(47.84, 50.45, "Have a warm | and lovely Christmas.")]]
KO = ["올해도 내 곁에 있어 줘서 고마워요.", "당신 덕분에 힘든 날은 견딜 만했고,\n좋은 날은 더 좋았어요.", "자주 말하진 못했지만,\n당신이 있어서 정말 다행이에요.", "따뜻하고 행복한 크리스마스 보내요."]
m0 = A[1] - A[0]; t = m0 + 1.35; clips = [(0, "j", *A)]; lines = []
for ph, ko in zip(PH, KO):
    s = t; words = []; row = 0
    for a, b, txt in ph:
        off = s + a - ph[0][0]; clips.append((off, "m", a, b)); ws = [w for w in txt.split() if w != '|']; br = txt.split().index('|') if '|' in txt else 99; n = np.cumsum([0] + [len(w) + 1.5 for w in ws]); n = n / n[-1]
        words += [dict(w=w, t=round(off + .05 + float(n[i]) * (b - a - .25), 3), r=row + (i >= br)) for i, w in enumerate(ws)]; row += 1
    e = s + ph[-1][1] - ph[0][0]; lines.append(dict(s=round(s, 3), e=round(e, 3), words=words, ko=ko)); t = e + .95
m1 = t + .55; clips.append((m1, "j", *B)); dur = m1 + B[1] - B[0]; N = round(dur * FPS)
json.dump(dict(frames=N, m0=round(m0, 3), m1=round(m1, 3), lines=lines, b0=B[0]), open("remotion/src/data/christmas.json", "w"), ensure_ascii=False)

def voice():
    sr = 48000; ld = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-af", "highpass=f=75", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    S = {"j": ld(RAW), "m": ld(MK)}; y = np.zeros(int(dur * sr) + sr, np.float32); h = sr // 50
    g = {}
    for k, spans in (("j", [A, B]), ("m", [(36.1, 50.4)])):      # one gain per speaker, so Mark's natural softness stays
        c = np.concatenate([S[k][int(a * sr):int(b * sr)] for a, b in spans]); r = np.sqrt([np.mean(c[i:i + h] ** 2) for i in range(0, len(c) - h, h)]); g[k] = .10 / np.sqrt(np.mean(r[r > r.max() * .15] ** 2))
    for at, k, a, b in clips:
        c = S[k][int(a * sr):int(b * sr)] * g[k]; n = int(.03 * sr); c[:n] *= np.linspace(0, 1, n); c[-n:] *= np.linspace(1, 0, n); p = int(at * sr); y[p:p + len(c)] += c
    sf.write("renders/xm/voice.wav", y[:int(dur * sr)], sr); print("dur", round(dur, 2), "frames", N, "m0", m0, "m1", round(m1, 2), [(l["s"], l["e"]) for l in lines])

# ---- the room (BGR floats): warm evening wall, soft out-of-focus tree on the left, fairy lights
rng = np.random.default_rng(25)
def room():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.sqrt(((xx - 720) / 900) ** 2 + ((yy - 760) / 1250) ** 2)[..., None]; k = np.clip(1 - d * .72, 0, 1)
    im = np.array([66, 88, 128], np.float32) * (1 - k) + np.array([150, 184, 224], np.float32) * k
    lay = im.copy(); cx, top = 175, 95; pts = []
    for i in range(15000):       # needles
        v = rng.random() ** .62; y = top + v * 1950; tier = (v * 6.5) % 1; w = (60 + v * 520) * (.72 + .28 * tier); x = cx + rng.normal() * w * .5
        if abs(x - cx) > w: continue
        sh = rng.uniform(.55, 1.25) * (1.1 - .35 * abs(x - cx) / w); c = (46 * sh, 84 * sh, 38 * sh); an = np.pi / 2 + (x - cx) / w * 1.0 + rng.normal() * .35; L = rng.uniform(26, 62)
        cv2.line(lay, (int(x), int(y)), (int(x + np.cos(an) * L), int(y + np.sin(an) * L)), c, int(rng.integers(4, 9)), cv2.LINE_AA)
    for i in range(34):          # baubles
        v = rng.random() ** .6 * .93 + .05; y = top + v * 1700; w = 40 + v * 430; x = cx + rng.uniform(-.85, .85) * w; r = int(rng.uniform(24, 40)); c = [(40, 34, 196), (70, 168, 232), (222, 232, 244)][i % 3]
        cv2.circle(lay, (int(x), int(y)), r, c, -1, cv2.LINE_AA); cv2.circle(lay, (int(x - r * .3), int(y - r * .35)), int(r * .28), (240, 244, 255), -1, cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 11); L = []
    for i in range(80):          # tree lights
        v = rng.random() ** .6 * .95 + .03; w = 36 + v * 470; L.append((cx + rng.uniform(-.95, .95) * w, top + v * 1700, rng.uniform(11, 25), (120, 205, 255) if i % 5 else (110, 130, 255)))
    for a, b, sag, n in ((330, 1120, 110, 11), (560, 1130, 250, 9)):      # strings on the wall
        for u in np.linspace(.04, .98, n): L.append((a + (b - a) * u, 60 + sag * 4 * u * (1 - u) + (30 if sag > 200 else 0), rng.uniform(13, 20), (140, 215, 255)))
    star = (cx, top - 8, 40, (150, 225, 255)); L.append(star)
    disc = []
    for x, y, r, c in L:
        R = int(r * 4.2); g = np.mgrid[-R:R + 1, -R:R + 1]; q = np.sqrt(g[0] ** 2 + g[1] ** 2) / r; a = np.clip((1.05 - q) * 7, 0, 1) * .62 * (.8 + .2 * np.clip(q, 0, 1) ** 3) + .30 * np.exp(-(q / 1.9) ** 2)
        disc.append((int(x), int(y), R, a[..., None].astype(np.float32) * np.array(c, np.float32) / 255, rng.uniform(0, 6.28), rng.uniform(1.2, 2.8)))
    return lay, disc
ROOM, DISC = room()
def bg(x):
    im = ROOM.copy()
    for cx, cy, R, a, ph, sp in DISC:
        k = .78 + .30 * np.sin(x * sp + ph); x0, x1, y0, y1 = max(0, cx - R), min(W, cx + R + 1), max(0, cy - R), min(H, cy + R + 1)
        if x0 >= x1 or y0 >= y1: continue
        s = a[y0 - cy + R:y1 - cy + R, x0 - cx + R:x1 - cx + R] * k; z = im[y0:y1, x0:x1]; im[y0:y1, x0:x1] = 255 - (255 - z) * (1 - np.clip(s, 0, 1))      # screen
    return im
def rd(f, a, n, gray):
    q = ["ffmpeg", "-v", "error", *(["-c:v", "libvpx-vp9"] if gray else []), "-ss", f"{max(0, a / FPS - .005):.4f}", "-i", f, "-frames:v", str(n), "-vf", ("alphaextract," if gray else "") + f"scale={W}:{H}", "-pix_fmt", "gray" if gray else "bgr24", "-f", "rawvideo", "-"]
    z = np.frombuffer(subprocess.run(q, capture_output=True).stdout, np.uint8); return z.reshape(-1, H, W) if gray else z.reshape(-1, H, W, 3)
cache = {}
def src(i):
    i = min(i, 530); b = i // 40
    if b not in cache: cache.clear(); cache[b] = (rd(RAW, b * 40, 40, False), rd(MATTE, b * 40, 40, True))
    v, m = cache[b]; j = min(i - b * 40, len(v) - 1, len(m) - 1); return v[j], m[j]
v8 = np.arange(256) / 255; LUT = np.stack([(v8 ** g * 255) for g in (.93, .90, .84)], -1).round().astype(np.uint8)[None]      # bright, warm skin
FADE = .45
gy, gx = np.mgrid[0:H, 0:W].astype(np.float32); BAS = np.stack([np.ones_like(gx), gx / W, gy / H, (gx / W) ** 2, (gy / H) ** 2, gx * gy / W / H], -1)
def cut(f, m):      # clean edge: the bare wall is fitted per frame, then removed from half-transparent pixels, from between waving fingers and round the sweater
    m = m.astype(np.float32) / 255; s = (slice(0, None, 16), slice(0, None, 16)); far = cv2.dilate(m[::4, ::4], np.ones((21, 21)))[::4, ::4] < .02; X = BAS[s][far]; Y = f[s][far].astype(np.float32)
    plate = BAS @ np.linalg.lstsq(X, Y, rcond=None)[0].astype(np.float32); I = f.astype(np.float32); lum = I.max(2)
    m = np.maximum(m, np.clip((92 - lum) / 24, 0, 1))      # the black mic is hers, never a hole
    J = cv2.bilateralFilter(I, 7, 14, 5); q = plate * (J.mean(2) / plate.mean(2))[..., None]      # the wall at this pixel's brightness, so soft shadows still count as wall
    chroma = np.abs(J - q).max(2); key = np.maximum(np.clip((chroma - KA) / KB, 0, 1), np.clip((92 - lum) / 24, 0, 1))
    w = np.clip((KX - gx) / 30, 0, 1) * (gy > 480); near = cv2.dilate(m[::4, ::4], np.ones((141, 141))); near = cv2.resize(near, (W, H)); m = m * (1 - w) + w * key * (near > .5)      # left of KX the colour key alone decides: the matte loses her waving hand
    m = np.clip((cv2.GaussianBlur(m, (0, 0), 1.5) - .42) / .54, 0, 1); a = np.maximum(m, .25)[..., None]; F = np.where(m[..., None] < .995, (I - (1 - m[..., None]) * plate) / a, I); return np.clip(F, 0, 255), m
KA, KB, KX = 8, 13, 405      # left of here is only hand, sleeve and hair, so the wall-colour key is safe there
def joy(n):      # -> (source frame, opacity)
    x = n / FPS
    if x < m0 + FADE: return round((A[0] + x) * FPS), float(np.clip((m0 + FADE - x) / FADE, 0, 1))
    if x > m1 - FADE: return round((B[0] + x - m1) * FPS), float(np.clip((x - m1 + FADE) / FADE, 0, 1))
    return None, 0
def frame(n):
    im = bg(n / FPS); i, o = joy(n)
    if o <= 0: return im.clip(0, 255).astype(np.uint8)
    f, m = cut(*src(i)); f = cv2.LUT(f.astype(np.uint8), LUT)[:H - DY].astype(np.float32); m = m[:H - DY]
    z = im[DY:]; soft = cv2.GaussianBlur(m, (0, 0), 14); rim = (np.clip(m - cv2.GaussianBlur(m, (0, 0), 9) * .98, 0, 1) * .22)[..., None]      # a little warm light wraps round her edges
    sh = z * (1 - .22 * soft[..., None]); f = f * (1 - rim) + np.array([120, 175, 235], np.float32) * rim * .9
    a = (m * o)[..., None]; im[DY:] = f * a + (sh * o + z * (1 - o)) * (1 - a); return im.clip(0, 255).astype(np.uint8)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "timeline": voice()
    elif mode == "frame":
        for k in range(2, len(sys.argv), 2): cv2.imwrite(sys.argv[k + 1], frame(round(float(sys.argv[k]) * FPS)))
    else:
        a, b = int(sys.argv[2]), int(sys.argv[3])
        P = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "h264_videotoolbox", "-b:v", "26M", "-g", "30", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", sys.argv[4]], stdin=subprocess.PIPE)
        for n in range(a, b): P.stdin.write(frame(n).tobytes())
        P.stdin.close(); P.wait(); print("part", a, b)
