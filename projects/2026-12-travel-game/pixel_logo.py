# Pixel Bear & Joy mark for the travel game series: the brand bear (navy fur, tan muzzle and paws, straw hat with
# pink ribbon) and its butterfly, redrawn as 8-bit pixels. Usage (repo root): .venv/bin/python projects/2026-12-travel-game/pixel_logo.py
import os
OUT = os.path.dirname(os.path.abspath(__file__))
PAL = {'K': '#1e2233', 'B': '#3d4a66', 'b': '#2f3a52', 'T': '#e8c99a', 't': '#cfae7c', 'N': '#15151d', 'E': '#101018',
       'H': '#e6c98e', 'h': '#c9a868', 'R': '#c97b7b', 'r': '#a85f63', 'P': '#e8a0a0', 'W': '#ffffff',
       'Y': '#f2cf6b', 'y': '#d9a73a', 'S': '#f5d76e'}
BEAR = """
......KKKKKKKKKK......
.....KHHHHHHHHHHK.....
.....KHHHhHHHhHHK.....
.....KRRRRRRRRRRKRR...
.KKKKKHHHHHHHHHHKrRK..
KHHHHHHHHHHHHHHHHHHHHK
.KKhhhhhhhhhhhhhhhhKK.
.KbKBBBBBBBBBBBBBBKbK.
.KbBBBBBBBBBBBBBBBBbK.
..KBBEWBBBBBBBBEWBBK..
..KBBEEBBBBBBBBEEBBK..
..KBBBBBBTTTTBBBBBBK..
..KBPBBBTTNNTTBBBPBK..
..KBBBBBTTTTTTBBBBBK..
...KBBBBBBBBBBBBBBK...
....KKBBBBBBBBBBKK....
...KBBBBBBBBBBBBBBK...
..KBBBBBTTTTTTBBBBBK..
..KBTTBBTTTTTTBBTTBK..
..KBTTBBTTTTTTBBTTBK..
...KBBBBBTTTTBBBBBK...
...KBBBBBBBBBBBBBBK...
...KBBBBKKKKKKBBBBK...
...KTTTTK....KTTTTK...
...KKKKKK....KKKKKK...
"""
FLY = """
.YY...YY.
YyYY.YYyY
YYYYKYYYY
.YYYKYYY.
..YY.YY..
"""
def grid(art):
    rows = art.strip().splitlines(); w = len(rows[0]); assert all(len(r) == w for r in rows), [len(r) for r in rows]
    return rows
def place(canvas, rows, ox, oy):
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c != '.': canvas[(ox + x, oy + y)] = c
W, H = 36, 25
c = {}
place(c, grid(BEAR), 0, 0)
place(c, grid(FLY), 25, 8)
for (x, y) in [(27, 5), (33, 6), (35, 13), (24, 15), (30, 16)]:  # sparkles (plus shapes)
    for dx, dy in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]:
        if 0 <= x + dx < W and (x + dx, y + dy) not in c: c[(x + dx, y + dy)] = 'S'
def svg(name, px):
    rects = ''.join(f'<rect x="{x*px}" y="{y*px}" width="{px}" height="{px}" fill="{PAL[v]}"/>' for (x, y), v in sorted(c.items()))
    open(os.path.join(OUT, name), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*px}" height="{H*px}" viewBox="0 0 {W*px} {H*px}" shape-rendering="crispEdges">{rects}</svg>')
svg('bearjoy-pixel-mark.svg', 10); print('ok')
