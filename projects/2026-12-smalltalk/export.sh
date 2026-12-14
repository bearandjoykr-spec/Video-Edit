#!/bin/bash
# Small talk reel (성인 영유 1기 CTA) Instagram package, owner approved 13 Dec 2026 (v4). Standard-range H.264 like projects/2026-12-v-and-b/export.sh.
# usage (repo root): bash projects/2026-12-smalltalk/export.sh   (needs work/frames from a single-tab render and work/mix.wav)
set -e
P=projects/2026-12-smalltalk; X=exports/instagram/smalltalk; B=BearJoy_SmallTalk_3Lines
mkdir -p $X
ffmpeg -nostdin -v error -y -framerate 30 -i $P/work/frames/element-%04d.jpeg -i $P/work/mix.wav -map 0:v -map 1:a -shortest \
  -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$X/$B.mp4"
ffmpeg -nostdin -v error -y -i $P/work/frames/element-0048.jpeg -q:v 2 "$X/${B}_Cover.jpg"   # 스몰토크 burst + "딱 3문장 · 30초"
