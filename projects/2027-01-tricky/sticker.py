"""Mark cut out with a white sticker outline, 930x1654, kept frames only -> renders/tr/k{0,1,2}.webm -> remotion/public/tr/mark.webm
tools/fx-venv/bin/python projects/2027-01-tricky/sticker.py [part 0-2 | test FRAME ...]   (source frames)"""
import subprocess, sys, numpy as np, cv2
sys.path.insert(0, "projects/2027-01-tricky"); from build import K as CUTS, RAW
O, w, h, N, P = "renders/j2/", 930, 1654, 340, 40
el = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
def reader(src, fmt, vf="", pre=()): return subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", *pre, "-i", src, "-vf", f"{vf}scale={w}:{h}:flags=lanczos", "-pix_fmt", fmt, "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
def cut(f, A):
    A = A.astype(np.float32) / 255; m = (A > .5).astype(np.uint8)
    n, L, S, _ = cv2.connectedComponentsWithStats(m); m = (L == 1 + np.argmax(S[1:, 4])).astype(np.uint8)
    n, L, S, _ = cv2.connectedComponentsWithStats(1 - m, connectivity=4)
    for k in range(1, n):
        if S[k, 0] > 0 and S[k, 1] > 0 and S[k, 0] + S[k, 2] < w and S[k, 1] + S[k, 3] < h: m[L == k] = 1
    A = np.where(cv2.erode(m, el(11)) > 0, 1, A * cv2.dilate(m, el(5)))
    q = cv2.copyMakeBorder(m * 255, P, P, P, P, cv2.BORDER_REPLICATE)
    s = np.clip((cv2.GaussianBlur(cv2.dilate(q, el(25)), (0, 0), 2.2)[P:-P, P:-P].astype(np.float32) / 255 - .3) / .4, 0, 1)
    return np.dstack([f * A[..., None] + 255 * (1 - A[..., None]), np.maximum(s, A) * 255]).clip(0, 255).astype(np.uint8)
def frames(i):
    a, b = reader(f"{O}s{i}.mp4", "bgr24"), reader(f"{O}m{i}.webm", "gray", "alphaextract,", ["-c:v", "libvpx-vp9"]); n = i * N
    while len(d := a.stdout.read(w * h * 3)) == w * h * 3 and len(x := b.stdout.read(w * h)) == w * h:
        yield n, np.frombuffer(d, np.uint8).reshape(h, w, 3), np.frombuffer(x, np.uint8).reshape(h, w); n += 1
keep = lambda n: any(a <= n < b for a, b in CUTS)
if __name__ == "__main__":
    if len(sys.argv) < 2:
        ps = [subprocess.Popen([sys.executable, __file__, str(i)]) for i in range(3)]; assert not any([p.wait() for p in ps])
        open("renders/tr/k.txt", "w").write("".join(f"file k{i}.webm\n" for i in range(3)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "renders/tr/k.txt", "-c", "copy", "remotion/public/tr/mark.webm"], check=True); sys.exit()
    i = int(sys.argv[1]); c = 0
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "18", "-deadline", "realtime", "-cpu-used", "6", "-row-mt", "1", "-g", "30", "-auto-alt-ref", "0", "-colorspace", "bt709", f"renders/tr/k{i}.webm"], stdin=subprocess.PIPE)
    for n, f, A in frames(i):
        if keep(n):
            o = cut(f, A); p.stdin.write(o.tobytes()); c += 1
            if n % 45 == 0: cv2.imwrite(f"renders/tr/t{n:04d}.png", (o[..., :3] * (o[..., 3:] / 255.) + np.array([200, 60, 200]) * (1 - o[..., 3:] / 255.)).astype(np.uint8))
    p.stdin.close(); assert p.wait() == 0; print(i, c)
