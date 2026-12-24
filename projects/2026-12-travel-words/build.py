"""Joy's split-screen travel-words reel (23 Dec 2026). Pink Joy (left) says the Konglish, knit Joy (right) the English, then Mark's example.
Usage (repo root): tools/fx-venv/bin/python projects/2026-12-travel-words/build.py [timeline|video|frame T out.png]
-> remotion/src/data/travelWords.json, remotion/public/tw/base.mp4 (both on one white), renders/tw/voice.wav"""
import json, subprocess, sys, os, numpy as np, cv2, soundfile as sf
RAW, MK, MK2 = "raw-footage/travel-words.mp4", "raw-footage/travel-words-mark.wav", "raw-footage/travel-words-mark2.m4a"; R0 = 48.5; FPS = 30
KO = [(4.51, 5.80), (10.29, 11.42), (15.32, 16.33), (19.37, 20.36), (23.54, 25.03), (27.85, 30.88), (33.63, 34.82)]
EN = [(49.44, 49.86), (51.19, 51.98), (53.09, 53.86), (54.87, 55.45), (56.45, 57.76), (58.72, 59.30), (60.40, 61.06)]
MARK = [(4.42, 6.86), (8.99, 11.24), (13.36, 15.25), (17.52, 19.02), (21.03, 22.90), (25.22, 26.31), (28.43, 29.84)]   # sentences only: "one", "two"... are cut
SAY = [(1.97, 2.90), (3.32, 4.70), (5.11, 6.10), (6.53, 7.50), (7.98, 10.01), (10.29, 11.13), (11.38, 12.41)]   # Mark's single words (24 Dec) for the repeat-after-me part
HOOK, OUT = (0.50, 3.98), (39.10, 47.45)
refl = lambda x, a, b: a if b <= a else a + (lambda m: m if m <= b - a else 2 * (b - a) - m)((x - a) % (2 * (b - a)))
seg, clips, t = [], [], 0.0      # seg: [t0, t1, L(src0, lo, hi), R(src0, lo, hi)] ; clips: [t, file, a, b]
V = (61.25, 62.15)               # knit Joy listening with a V sign
tri = lambda d, w: w * (1 - np.cos(np.pi * d / max(w, .05))) / 2 if w > 0 else 0
LO0 = 49.36
def hold(x, lo, a, hi):     # listening: before lo or after hi she only sways inside a silent stretch, at about half speed; never back over a spoken word
    if lo == LO0 and x < lo: return 50.12 + tri((lo - x) * .55, .6)      # 48.98-49.25 has a broken cut-out (her sweater vanishes as the hand comes up): show her listening with the finger already up
    return lo + tri((lo - x) * .6, min(.3, hi - lo)) if x < lo else hi - tri((x - hi) * .55, hi - a) if x > hi else x
d = HOOK[1] - HOOK[0]; seg.append([0, d, (HOOK[0], .3, 4.0, 4.2), (V[0], V[0], *V)]); clips.append((0, "v", *HOOK)); t = d; items = []
for i in range(7):
    k, w, m = KO[i], EN[i], MARK[i]; k0 = k[0] - .10; ld = k[1] + .08 - k0; ws = t + ld + .06; we = ws + w[1] - w[0]; ms = we + .20; me = ms + m[1] - m[0]; end = me + .32
    nk = (KO[i + 1][0] if i < 6 else OUT[0]) - .75; lo = LO0 if i == 0 else EN[i - 1][1] + .10; hi = (EN[i + 1][0] - .34) if i < 6 else 62.1
    seg.append([t, end, (k0, k0, k[1] + .3, nk), (w[0] - (ws - t), lo, w[1] + .2, hi)]); clips += [(t, "v", k0, k[1] + .06), (ws, "v", *w), (ms, "m", *m)]
    items.append(dict(s=round(t, 3), word=round(t + (.8 if i == 5 else .4), 3), en=round(ws, 3), mark=round(ms, 3), me=round(me, 3), e=round(end, 3))); t = end
prac = []      # repeat after Mark: Mark says the word, then knit Joy says it with the viewer
for i in range(7):
    k, w, m = KO[i], EN[i], SAY[i]; ms = t + (1.75 if i == 0 else .12); me = ms + m[1] - m[0]; ws = me + .28; we = ws + w[1] - w[0]; end = max(we + .5, ws + (m[1] - m[0]) + .35)
    nk = (KO[i + 1][0] if i < 6 else OUT[0]) - .75; lo = LO0 if i == 0 else EN[i - 1][1] + .10; hi = (EN[i + 1][0] - .34) if i < 6 else 62.1
    seg.append([t, end, (k[1] + .3, k[1] + .3, k[1] + .3, nk), (w[0] - (ws - t), lo if i == 0 else max(lo, w[0] - .75), w[1] + .2, hi)]); clips += [(ms, "n", *m), (ws, "v", *w, .62)]
    prac.append(dict(s=round(t, 3), mark=round(ms, 3), me=round(me, 3), say=round(ws, 3), e=round(end, 3))); t = end
d = OUT[1] - OUT[0]; seg.append([t, t + d + .5, (OUT[0], 38.6, 47.7, 48.3), (V[0], V[0], *V)]); clips.append((t, "v", *OUT)); out = t; dur = t + d + .5; N = round(dur * FPS)
json.dump(dict(frames=N, hookEnd=items[0]["s"], items=items, practice=prac, out=round(out, 3), o0=OUT[0]), open("remotion/src/data/travelWords.json", "w"))
mode = sys.argv[1] if len(sys.argv) > 1 else "all"
if mode != "frame":
    sr = 48000; load = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-af", "highpass=f=80", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    A = {"v": load(RAW), "m": load(MK), "n": load(MK2)}; y = np.zeros(int(dur * sr) + sr, np.float32)
    for at, f, a, b, *vol in clips:
        c = A[f][int(a * sr):int(b * sr)].copy(); h = sr // 50; r = np.sqrt([np.mean(c[i:i + h] ** 2) for i in range(0, len(c) - h, h)]); act = r[r > r.max() * .15]
        c *= (vol[0] if vol else 1) * .10 / np.sqrt(np.mean(act ** 2)); n = int(.012 * sr); c[:n] *= np.linspace(0, 1, n); c[-2 * n:] *= np.linspace(1, 0, 2 * n); p = int(at * sr); y[p:p + len(c)] += c   # every line at the same loudness
    sf.write("renders/tw/voice.wav", y[:int(dur * sr)], sr); print("dur", round(dur, 2), "frames", N, items)
if mode == "timeline": sys.exit()
PK = 14
W, H, S = 1080, 1920, .64; pw, ph = int(W * S) // 2 * 2, int(H * S) // 2 * 2; LX, RX, TOP = -44, W - pw + 34, H - ph
# knit Joy's take is greener and darker than the pink one (Joy, 24 Dec): lift her skin to match; curves keep pure white white and leave dark hair alone
def curve(g): v = np.arange(256) / 255; w = np.clip((v - .10) / .32, 0, 1); w = w * w * (3 - 2 * w); return ((v + w * (v ** g - v)) * 255).round().astype(np.uint8)
GRADE = np.stack([curve(g) for g in (.80, .83, .69)], -1)[None]      # B, G, R
class Src:      # random access inside a short window, decoded once
    def __init__(s, x, gray=False): s.f, s.gray, s.c = x, gray, {}
    def get(s, i):
        if i not in s.c:
            if len(s.c) > 420: s.c = {}
            a = max(0, i - 20); ch = 1 if s.gray else 3
            q = ["ffmpeg", "-v", "error", *(["-c:v", "libvpx-vp9"] if s.gray else []), "-ss", f"{max(0, a / FPS - .005):.4f}", "-i", s.f, "-frames:v", "90", "-vf", ("alphaextract," if s.gray else "") + f"scale={pw}:{ph}:flags=lanczos", "-pix_fmt", "gray" if s.gray else "bgr24", "-f", "rawvideo", "-"]
            z = np.frombuffer(subprocess.run(q, capture_output=True).stdout, np.uint8); z = z.reshape(-1, ph, pw, ch) if ch == 3 else z.reshape(-1, ph, pw)
            for k, fr in enumerate(z): s.c.setdefault(a + k, fr)
            if i not in s.c: return s.c[max(s.c)]
        return s.c[i]
L, Rv, Ra = Src("renders/tw/L_white.mp4"), Src("renders/tw/R_white.mp4"), Src("renders/tw/R_matte.webm", True)
def frame(n):
    x = n / FPS; g = next((s for s in seg if s[0] <= x < s[1]), seg[-1]); l = hold(g[2][0] + x - g[0], *g[2][1:]); r = hold(g[3][0] + x - g[0], *g[3][1:]) - R0
    if x >= out:      # the ending: only pink Joy, in the middle (Joy)
        c = np.full((H, W, 3), 255, np.uint8); a = L.get(round(l * FPS)); cx = 172; c[TOP:, cx:cx + pw] = a[:, :W - cx]
        y0 = 1775; z = c[y0:, 560:].astype(np.float32); g = cv2.GaussianBlur(z, (0, 0), 5); pink = ((g[..., 2] - g[..., 1]) > PK).astype(np.uint8)   # her grey wall shadow beside the sweater -> white
        pink = cv2.morphologyEx(cv2.copyMakeBorder(pink, 0, 60, 0, 0, cv2.BORDER_REPLICATE), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))[:-60]
        e = np.array([(np.where(r)[0].max() if r.any() else 0) for r in pink], np.float32); yy = np.arange(len(e)); q = np.polyfit(yy, e, 1); e = np.polyval(q, yy)      # one smooth hem line
        k = np.clip((e[:, None] - np.arange(z.shape[1])[None]) / 5 + .5, 0, 1); el = np.clip((yy - 0) / 12, 0, 1)[:, None]; k = (1 - el + el * k)[..., None]
        c[y0:, 560:] = np.clip(z * k + 255 * (1 - k), 0, 255); return c
    c = np.full((H, W, 3), 255, np.uint8); a = L.get(round(l * FPS)); c[TOP:, :LX + pw] = a[:, -LX:]
    i = round(r * FPS); b = cv2.LUT(Rv.get(i), GRADE.reshape(1, 256, 3)).astype(np.float32); m = Ra.get(i).astype(np.float32) / 255; m = np.maximum(m, np.clip((255 - b.min(2) - 12) / 40, 0, 1))[..., None]
    vis = W - RX; bg = c[TOP:, RX:].astype(np.float32); c[TOP:, RX:] = np.clip(np.minimum(b[:, :vis], 255) * m[:, :vis] + bg * (1 - m[:, :vis]), 0, 255); return c
if mode == "frame":
    for k in range(2, len(sys.argv), 2): cv2.imwrite(sys.argv[k + 1], frame(round(float(sys.argv[k]) * FPS)))
    sys.exit()
P = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "h264_videotoolbox", "-b:v", "24M", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-pix_fmt", "yuv420p", "-g", "15", "remotion/public/tw/base.mp4"], stdin=subprocess.PIPE)
for n in range(N): P.stdin.write(frame(n).tobytes())
P.stdin.close(); P.wait(); print("base", N)
