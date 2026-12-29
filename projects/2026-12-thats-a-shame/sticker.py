"""Joy cut out with a white sticker outline, 930x1654, transparent -> renders/sh/k{i}.webm (4 parallel parts), joined to remotion/public/sh/joy.webm
The AI matte misses parts of the coat, so warm pixels (coat, skin; the wall is cool grey) are added back, holes are filled and narrow side notches closed.
Usage: tools/fx-venv/bin/python projects/2026-12-thats-a-shame/sticker.py [part 0-3]   |   sticker.py test 20 600 ... -> renders/sh/st_<frame>.png"""
import subprocess, sys, numpy as np, cv2
O = "renders/sh/"; w, h = 930, 1654; N = 845; CROP = "crop=1026:1824:54:40"   # crop the left edge, where the wall shows beside the sleeve
el = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
K, P = el(25), 40

def reader(src, a, b, fmt, pre=(), vf=""):
    return subprocess.Popen(["ffmpeg", "-v", "error", *pre, "-i", src, "-vf", f"trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,{vf}{CROP},scale={w}:{h}:flags=lanczos", "-pix_fmt", fmt, "-f", "rawvideo", "-"], stdout=subprocess.PIPE)

def cut(f, A):
    A = A.astype(np.float32) / 255; m = (A > .5).astype(np.uint8)
    lab = cv2.cvtColor(cv2.GaussianBlur(f, (0, 0), 3), cv2.COLOR_BGR2LAB)
    warm = cv2.morphologyEx(((lab[..., 2] >= 134) & (lab[..., 0] < 235)).astype(np.uint8), cv2.MORPH_OPEN, el(15))
    new = cv2.morphologyEx(m | warm, cv2.MORPH_CLOSE, el(9))
    n, L, S, _ = cv2.connectedComponentsWithStats(new); new = (L == 1 + np.argmax(S[1:, 4])).astype(np.uint8)
    n, L, S, _ = cv2.connectedComponentsWithStats(1 - new, connectivity=4)       # holes: everything not reaching the frame edge
    for k in range(1, n):
        if S[k, 0] > 0 and S[k, 1] > 0 and S[k, 0] + S[k, 2] < w and S[k, 1] + S[k, 3] < h: new[L == k] = 1
    f = f.copy()
    for flip in (0, 1):                                                           # narrow notch beside a sleeve: mirror the knit outwards
        M, F = (new[:, ::-1], f[:, ::-1]) if flip else (new, f); e = M[:, :6].any(1)
        y0 = max(int(np.argmax(e)) if e.any() else h, 760)
        if y0 >= h: continue
        g = np.argmax(M[y0:], axis=1)
        if 0 < g.max() <= 46:
            for y, d in enumerate(g):
                if d: d = int(d); s = min(d + 10, w // 4); F[y0 + y, :s] = F[y0 + y, 2 * s - 1:s - 1:-1]; M[y0 + y, :s] = 1
    add = cv2.GaussianBlur((new & (1 - m)).astype(np.float32), (0, 0), 1.5); edge = cv2.GaussianBlur(new.astype(np.float32), (0, 0), 1.5)
    A = np.where(cv2.dilate(new & (1 - m), el(9)) > 0, np.maximum(A, edge), A) * new
    A = np.where(cv2.erode(new, el(15)) > 0, 1, A)                                  # the inside is always solid
    q = cv2.copyMakeBorder(new * 255, P, P, P, P, cv2.BORDER_REPLICATE)           # no outline along the frame edge
    s = np.clip((cv2.GaussianBlur(cv2.dilate(q, K), (0, 0), 2.2)[P:-P, P:-P].astype(np.float32) / 255 - .3) / .4, 0, 1)
    return np.dstack([f * A[..., None] + 255 * (1 - A[..., None]), np.maximum(s, A) * 255]).clip(0, 255).astype(np.uint8)

def frames(m, a, b):
    r1 = reader("remotion/public/sh/base.mp4", m * N + a, m * N + b, "bgr24"); r2 = reader(f"{O}m{m}.webm", a, b, "gray", ["-c:v", "libvpx-vp9"], "alphaextract,")
    while len(d := r1.stdout.read(w * h * 3)) == w * h * 3:
        A = r2.stdout.read(w * h)
        if len(A) < w * h: break
        yield cut(np.frombuffer(d, np.uint8).reshape(h, w, 3), np.frombuffer(A, np.uint8).reshape(h, w))

if __name__ == "__main__":
    if sys.argv[1:2] == ["test"]:
        for x in map(int, sys.argv[2:]): cv2.imwrite(f"{O}st_{x}.png", next(frames(x // N, x % N, x % N + 1)))
        sys.exit()
    if len(sys.argv) < 2:
        ps = [subprocess.Popen([sys.executable, __file__, str(i)]) for i in range(4)]; assert not any([p.wait() for p in ps])
        open(O + "k.txt", "w").write("".join(f"file k{i}.webm\n" for i in range(4)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", O + "k.txt", "-c", "copy", "remotion/public/sh/joy.webm"], check=True); sys.exit()
    i = int(sys.argv[1]); a, b = [(0, 423), (423, 845)][i % 2]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "18", "-deadline", "realtime", "-cpu-used", "6", "-row-mt", "1", "-g", "30", "-auto-alt-ref", "0", "-colorspace", "bt709", f"{O}k{i}.webm"], stdin=subprocess.PIPE)
    c = 0
    for o in frames(i // 2, a, b): p.stdin.write(o.tobytes()); c += 1
    p.stdin.close(); assert p.wait() == 0 and c == b - a, c
