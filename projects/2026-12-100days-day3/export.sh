#!/bin/bash
# DAY 44 Instagram package (owner approved 3 Dec 2026). Standard-range H.264 like projects/2026-11-welcome-reels/export.sh.
# usage (repo root): bash projects/2026-12-100days-day3/export.sh
set -e
P=projects/2026-12-100days-day3; X=exports/instagram/day44; B=BearJoy_Day44_100Days_Day3
mkdir -p $X
ffmpeg -nostdin -v error -y -i $P/work/picture.mp4 -i $P/work/mix.wav -map 0:v -map 1:a -shortest \
  -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$X/$B.mp4"
ffmpeg -nostdin -v error -y -ss 0.6 -i $P/work/picture.mp4 -frames:v 1 -q:v 2 "$X/${B}_Cover.jpg"
cp $P/caption.txt "$X/caption.txt"
