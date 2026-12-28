"""Storyboard from real lesson frames, in order, with start times. fx-venv python storyboard.py stills_dir out.jpg"""
import sys, cv2, numpy as np
from edl import layout
d, out = sys.argv[1:3]; L, _ = layout(); C = 5; w, h, g = 640, 360, 16; R = -(-len(L) // C); pg = np.full((R * (h + 46 + g) + g, C * (w + g) + g, 3), 255, np.uint8)
for i, s in enumerate(L):
    x = g + i % C * (w + g); y = g + i // C * (h + 46 + g); t = s['at'] / 30
    pg[y + 46:y + 46 + h, x:x + w] = cv2.resize(cv2.imread(f"{d}/{s['id']}.jpg"), (w, h), interpolation=cv2.INTER_AREA)
    cv2.putText(pg, f"{i + 1}   {int(t // 60)}:{int(t % 60):02d}", (x + 4, y + 34), cv2.FONT_HERSHEY_DUPLEX, 1, (58, 32, 20), 2, cv2.LINE_AA)
cv2.imwrite(out, pg, [cv2.IMWRITE_JPEG_QUALITY, 90]); print(pg.shape)
