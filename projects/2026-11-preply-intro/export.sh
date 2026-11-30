#!/bin/bash
# Mark's Preply intro: render the Remotion picture, mux with the mix, export a YouTube-ready 1080p H.264 MP4.
# usage (repo root): bash projects/2026-11-preply-intro/export.sh [draft]
#   draft: same picture, no 4K upscale step (there is none: the source is 1080p), just names it _DRAFT
set -e
P=projects/2026-11-preply-intro; X=exports/preply; B=MarkT_Preply_Intro
[ "$1" = draft ] && B=${B}_DRAFT
mkdir -p $X $P/work
BROWSER=""; [ "$(uname)" = Linux ] && BROWSER="--browser-executable=/opt/pw-browsers/chromium"
CONC=4; [ "$(uname)" = Darwin ] && CONC=8
(cd remotion && npx remotion render src/index.ts PreplyIntro ../$P/work/picture.mp4 --concurrency=$CONC $BROWSER --crf=14 --log=error)
ffmpeg -nostdin -v error -y -i $P/work/picture.mp4 -i $P/work/mix.wav -map 0:v -map 1:a -shortest \
  -c:v libx264 -preset slow -profile:v high -level 4.1 -crf 16 -maxrate 16M -bufsize 24M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$X/$B.mp4"
ffmpeg -nostdin -v error -y -ss 2.6 -i $P/work/picture.mp4 -frames:v 1 -q:v 2 "$X/${B}_Thumbnail.jpg"
ls -la $X
