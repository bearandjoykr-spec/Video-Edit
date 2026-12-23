#!/bin/bash
# Picture in 4 parallel parts, cover, sound mix, storyboard. Run from the repo root -> renders/tw/mixed.mp4, cover.png
set -e; O=../renders/tw; N=$(python3 -c "import json;print(json.load(open('remotion/src/data/travelWords.json'))['frames'])"); cd remotion; rm -rf $O/bundle; npx remotion bundle src/index.ts --out-dir $O/bundle --log=error </dev/null
npx remotion still $O/bundle TravelWords $O/cover.png --frame=${COVER:-1074} --props='{"cover":true}' --log=error </dev/null &
for i in 0 1 2 3; do npx remotion render $O/bundle TravelWords $O/p$i.mp4 --frames=$((N*i/4))-$((N*(i+1)/4-1)) --concurrency=1 --muted --crf=15 --log=error </dev/null & done; wait
cd $O; for i in 0 1 2 3; do echo "file p$i.mp4"; done > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy pic.mp4; cd ../..; .venv/bin/python projects/2026-12-travel-words/mix.py renders/tw/pic.mp4 renders/tw/mixed.mp4
