# Pixel "minimi" avatars for the travel game series: original characters drawn from Joy's and Mark's brand photos.
# Usage (repo root): .venv/bin/python projects/2026-12-travel-game/minimi.py  -> writes *.svg next to this file
import os
OUT = os.path.dirname(os.path.abspath(__file__))
PAL = {
    'K': '#2a2230', 'H': '#2b2026', 'h': '#55424d', 'S': '#f7d9c4', 's': '#e7bca2',
    'E': '#2a2230', 'W': '#ffffff', 'P': '#f4a7a7', 'M': '#c75b6b', 'B': '#AECCE6', 'b': '#8fb3d6',
    'N': '#22304a', 'G': '#6b5444', 'Y': '#F6F0BA', 'C': '#22304a', 'D': '#141c2c',
    'R': '#8a5a35', 'r': '#6a4326', 'U': '#2c3b5a', 'L': '#3b6fb0',
}
JOY = """
....KKKKKKKK....
..KKHHHHHHHHKK..
.KHHHhhHHHHHHHK.
.KHHhHHHHHHHHHK.
KHHHSSSHHHSSSHHK
KHHSSSSSSSSSSHHK
KHHSWESSSSWESHHK
KHHSEESSSSEESHHK
KHHPPSSSSSSPPHHK
KHHSSSMSSMSSSHHK
KHHHSSSMMSSSHHHK
KHHHKSSSSSSKHHHK
KHHKBBWWWWBBKHHK
KHHKBBBWWBBBKHHK
.KKSBBBBBBBBSKK.
...KBBBBBBBBK...
...KbbbbbbbbK...
....KNNKKNNK....
....KNNKKNNK....
....KGGKKGGK....
....KKKKKKKK....
"""
MARK = """
...KKKKKKKKKK...
..KCCCCCCCCCCK..
..KCCCCYYCCCCK..
..KCCCCYYCCCCK..
.KDDDDDDDDDDDDK.
..KRRSSSSSSRRK..
..KrSSSSSSSSrK..
..KSWLSSSSWLSK..
..KSLLSSSSLLSK..
..KSSSSssSSSSK..
..KSSMWWWWMSSK..
..KsSSMMMMSSsK..
...KKSSSSSSKK...
..KUUUWYYWUUUK..
.KUUUUUYYUUUUUK.
.KSUUUUYYUUUUSK.
..KUUUUUUUUUUK..
...KNNNKKNNNK...
...KNNNKKNNNK...
...KGGGKKGGGK...
...KKKKKKKKKK...
"""
def svg(art, name, px=6):
    rows = [r for r in art.strip().splitlines()]
    w = len(rows[0]); assert all(len(r) == w for r in rows), [len(r) for r in rows]
    rects = ''.join(f'<rect x="{x*px}" y="{y*px}" width="{px}" height="{px}" fill="{PAL[c]}"/>'
                    for y, r in enumerate(rows) for x, c in enumerate(r) if c != '.')
    open(os.path.join(OUT, name), 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*px}" height="{len(rows)*px}" '
        f'viewBox="0 0 {w*px} {len(rows)*px}" shape-rendering="crispEdges">{rects}</svg>')
svg(JOY, 'joy-minimi.svg'); svg(MARK, 'mark-minimi.svg'); print('ok')
