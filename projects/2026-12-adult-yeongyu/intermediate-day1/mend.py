"""Seven moments where plate.py's chair step also bit the shirt: put the shirt back from an earlier plate.
   python mend.py WORK   (reads WORK/plate_old and WORK/plate, writes WORK/mended)
   The pictures stay in YUV all the way through, so the colours cannot shift."""
import os, subprocess, sys
import cv2, numpy as np
from concurrent.futures import ProcessPoolExecutor
W = sys.argv[1]; os.makedirs(f'{W}/mended', exist_ok=True); S = 1920 * 1080 * 3 // 2
AT = {'m8': [(1125, 1156)], 'm7': [(612, 648)], 'm6': [(978, 998)], 'm5': [(478, 510)], 'm4': [(268, 288), (638, 656)], 'm3': [(16, 36)]}
def read(p): return subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE)
def mend(i):
    A, B = read(f'{W}/plate_old/{i}.mp4'), read(f'{W}/plate/{i}.mp4'); n = c = 0
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', '1920x1080', '-r', '30', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-i', '-',
                          '-c:v', 'libx264', '-crf', '10', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{W}/mended/{i}.mp4'], stdin=subprocess.PIPE)
    while len(b := B.stdout.read(S)) == S:
        a = A.stdout.read(S)
        if any(x <= n < y for x, y in AT[i]):
            a, b = (np.frombuffer(q, np.uint8).reshape(1620, 1920) for q in (a, b)); s, t = (cv2.cvtColor(q, cv2.COLOR_YUV2RGB_I420).astype(np.int16) for q in (a, b)); bg = t[605, 625]; R, G, Bl = s[..., 0], s[..., 1], s[..., 2]
            shirt = (R - Bl < .27 * R) & (np.abs(s - bg).max(2) > 24); g = (np.abs(t - bg).max(2) < 40) & shirt & (R - Bl < .22 * R) & (R + G + Bl > 230); g[:600] = 0; g[1000:] = 0
            k = cv2.morphologyEx(g.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); k = cv2.dilate(cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), np.ones((9, 9), np.uint8)) & shirt; c += k.any()
            m = cv2.GaussianBlur(k.astype(np.float32), (3, 3), 0); h = cv2.resize(m, (960, 540), interpolation=cv2.INTER_AREA).reshape(-1); m = np.concatenate([m.reshape(-1), h, h]); b = np.uint8(a.reshape(-1) * m + b.reshape(-1) * (1 - m) + .5).tobytes()
        p.stdin.write(b); n += 1
    p.stdin.close(); p.wait(); return i, n, int(c)
if __name__ == '__main__':
    with ProcessPoolExecutor(6) as ex: [print(*r) for r in ex.map(mend, AT)]
