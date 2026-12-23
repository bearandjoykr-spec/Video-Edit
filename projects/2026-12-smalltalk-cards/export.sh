#!/bin/bash
# Instagram package from the approved renders/stc/mixed.mp4 + cover.png. Run from the repo root.
set -e
P=projects/2026-12-smalltalk-cards; D=exports/instagram/smalltalk-cards-reel; B=BearJoy_SmallTalk_Cards; mkdir -p $D
# Remotion writes an untagged bt601 picture: convert it exactly to bt709 through RGB, so white stays 255 and skin keeps its colour
FL=flags=accurate_rnd+full_chroma_int+full_chroma_inp
VF="scale=in_color_matrix=bt601:in_range=tv:out_range=pc:$FL,format=gbrp,scale=out_color_matrix=bt709:in_range=pc:out_range=tv:$FL,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709"
ffmpeg -nostdin -v error -y -i renders/stc/mixed.mp4 -vf "$VF" -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$D/$B.mp4" &
ffmpeg -nostdin -v error -y -i renders/stc/cover.png -frames:v 1 -update 1 -q:v 2 "$D/${B}_Cover.jpg" &
.venv/bin/python - "$D/${B}_ko.srt" <<'PY'
import re, sys
src = open("remotion/src/SmallTalkCards.tsx").read()
SEG = [[float(x) for x in m] for m in re.findall(r"\[([\d.]+), ([\d.]+)\]", re.search(r"const SEG = (.*?);", src).group(1))]
def real(c):   # cut time -> real time, same table as the reel
    acc = 0
    for a, b in SEG:
        if c < acc + b - a: return a + c - acc
        acc += b - a
    return SEG[-1][1]
caps = re.findall(r"\{s: ([\d.]+), e: ([\d.]+), t: '([^']*)'", src[src.index("const CAPS"):src.index("const parts")])
ts = lambda x: "%02d:%02d:%06.3f" % (x // 3600, x % 3600 // 60, x % 60)
t = [[real(float(s)), real(float(e)), re.sub(r"[\[\]]", "", x).replace("\\n", "\n")] for s, e, x in caps]
for a, b in zip(t, t[1:]): a[1] = min(a[1], b[0])
open(sys.argv[1], "w").write("\n".join("%d\n%s --> %s\n%s\n" % (i + 1, ts(a).replace(".", ","), ts(b).replace(".", ","), x) for i, (a, b, x) in enumerate(t)))
PY
cp $P/caption.txt "$D/caption.txt"; wait; ls -la $D
