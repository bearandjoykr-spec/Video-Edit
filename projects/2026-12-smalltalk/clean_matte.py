"""Small-talk reel: steady Mark's matte (owner, 13 Dec 2026: "fix all the glitches in and around Mark").
1) Fill holes inside his silhouette (the mic, hands and collar went half-transparent on some frames; DAY 35 fill_matte.py).
2) Temporal smoothing of the alpha: each frame's alpha is the median of the previous, current and next frame (kills one-frame
   pops on the edge and stray background specks), then specks smaller than 1,500 px are dropped.
usage (repo root): python3 projects/2026-12-smalltalk/clean_matte.py raw-footage/smalltalk/mark-matte.webm raw-footage/smalltalk/mark-matte-clean.webm"""
import subprocess, sys
import cv2, numpy as np

src, out = sys.argv[1:3]
W, H = 1080, 1920; FS = W * H * 4
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-c:v", "libvpx-vp9", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgba", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-crf", "18", "-b:v", "0", "-row-mt", "1", "-auto-alt-ref", "0", out], stdin=subprocess.PIPE)

def fill(a):
    solid = (a > 100).astype(np.uint8)
    solid = cv2.morphologyEx(solid, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    pad = np.pad(solid, 1); flood = pad.copy(); m = np.zeros((H + 4, W + 4), np.uint8)
    cv2.floodFill(flood, m, (0, 0), 1)
    inside = (pad | (1 - flood))[1:-1, 1:-1].astype(np.uint8)
    inside = cv2.erode(inside, np.ones((5, 5), np.uint8)).astype(bool)
    a = a.copy(); a[inside] = 255
    # drop specks: keep only components of at least 1,500 px
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 60).astype(np.uint8))
    small = np.isin(lab, [i for i in range(1, n) if st[i, 4] < 1500])
    a[small] = 0
    return a

def read():
    b = dec.stdout.read(FS)
    return None if len(b) < FS else np.frombuffer(b, np.uint8).reshape(H, W, 4).copy()

prev = read(); cur = read(); n = 0
prev_a = fill(prev[:, :, 3]); cur_a = fill(cur[:, :, 3]) if cur is not None else None
first = prev.copy(); first[:, :, 3] = prev_a; enc.stdin.write(first.tobytes()); n += 1
while cur is not None:
    nxt = read()
    nxt_a = fill(nxt[:, :, 3]) if nxt is not None else cur_a
    a = np.median(np.stack([prev_a, cur_a, nxt_a]), axis=0).astype(np.uint8)
    f = cur.copy(); f[:, :, 3] = a; enc.stdin.write(f.tobytes()); n += 1
    prev_a, cur, cur_a = cur_a, nxt, nxt_a
enc.stdin.close(); enc.wait(); dec.wait()
print(f"{n} frames cleaned")
