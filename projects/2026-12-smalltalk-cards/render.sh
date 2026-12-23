#!/bin/bash
# Picture in 4 parallel parts (one tab each), cover, sound mix. Run from the repo root -> renders/stc/mixed.mp4, cover.png
set -e; O=../renders/stc; mkdir -p renders/stc; cd remotion; rm -rf $O/bundle; npx remotion bundle src/index.ts --out-dir $O/bundle --log=error </dev/null
i=0; for r in 0-265 266-531 532-797 798-1062; do npx remotion render $O/bundle SmallTalkCards $O/p$i.mp4 --frames=$r --concurrency=1 --muted --crf=15 --log=error </dev/null & i=$((i+1)); done; wait
npx remotion still $O/bundle SmallTalkCards $O/cover.png --frame=30 --props='{"cover":true}' --log=error </dev/null
cd $O; for i in 0 1 2 3; do echo "file p$i.mp4"; done > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy pic.mp4; cd ../..; .venv/bin/python projects/2026-12-smalltalk-cards/mix.py renders/stc/pic.mp4 renders/stc/mixed.mp4
sel=$(for f in 15 70 92 125 160 200 240 262 310 360 400 440 500 550 600 660 720 780 830 900 940 1020; do echo -n "eq(n\,$f)+"; done)0
ffmpeg -v error -y -i renders/stc/mixed.mp4 -vf "select='$sel',scale=360:-2,pad=372:652:6:6:0xDDDDDD,tile=8x3:color=0xDDDDDD" -frames:v 1 -fps_mode vfr -q:v 2 projects/2026-12-smalltalk-cards/storyboard.jpg
