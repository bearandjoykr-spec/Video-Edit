#!/bin/bash
# Instagram package for the HP British English reel (approved by the owner 29 Nov 2026, posting the same night, D-26).
# Standard-range H.264 (same settings as projects/2026-11-welcome-reels/export.sh), cover from the hook, caption.txt.
# usage (repo root): bash projects/2026-11-hp-british/export.sh
set -e
P=projects/2026-11-hp-british; X=exports/instagram/hp-british; B=BearJoy_HP_BritishEnglish_D26
mkdir -p $X
ffmpeg -nostdin -v error -y -i $P/work/picture.mp4 -i $P/work/mix.wav -map 0:v -map 1:a -shortest \
  -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$X/$B.mp4"
ffmpeg -nostdin -v error -y -ss 1.2 -i $P/work/picture.mp4 -frames:v 1 -q:v 2 "$X/${B}_Cover.jpg"
cp $P/caption.txt "$X/caption.txt"
ls -la $X
