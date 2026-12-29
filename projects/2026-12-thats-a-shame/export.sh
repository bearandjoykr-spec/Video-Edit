#!/bin/bash
# Instagram package from the approved renders/sh/mixed.mp4 + cover.png. Run from the repo root.
set -e
P=projects/2026-12-thats-a-shame; D=exports/instagram/thats-a-shame; B=BearJoy_Thats_A_Shame; mkdir -p $D
# Remotion writes an untagged bt601 picture: convert it exactly to bt709 through RGB
FL=flags=accurate_rnd+full_chroma_int+full_chroma_inp
VF="scale=in_color_matrix=bt601:in_range=tv:out_range=pc:$FL,format=gbrp,scale=out_color_matrix=bt709:in_range=pc:out_range=tv:$FL,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709"
ffmpeg -nostdin -v error -y -i renders/sh/mixed.mp4 -vf "$VF" -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p -c:a copy -movflags +faststart "$D/$B.mp4" &
ffmpeg -nostdin -v error -y -i renders/sh/cover.png -frames:v 1 -update 1 -q:v 2 "$D/${B}_Cover.jpg" &
cp $P/caption.txt "$D/caption.txt"; wait
