#!/bin/bash
# Picture in 4 parallel parts, cover, sound mix, storyboard. Run from the repo root -> renders/tr/mixed.mp4, cover.png
set -e; O=../renders/tr; N=$(python3 -c "import json;print(json.load(open('remotion/src/data/tricky.json'))['frames'])"); cd remotion; rm -rf $O/bundle $O/pub; mkdir -p $O/pub; cp -Rc public/fonts public/tr $O/pub/; npx remotion bundle src/index.ts --public-dir=$O/pub --out-dir $O/bundle --log=error </dev/null
npx remotion still $O/bundle Tricky $O/cover.png --frame=${COVER:-0} --props='{"cover":true}' --log=error </dev/null &
for i in 0 1 2 3; do npx remotion render $O/bundle Tricky $O/p$i.mp4 --frames=$((N*i/4))-$((N*(i+1)/4-1)) --concurrency=2 --muted --crf=15 --log=error </dev/null & done; wait
cd $O; for i in 0 1 2 3; do echo "file p$i.mp4"; done > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy pic.mp4; cd ../..; .venv/bin/python projects/2027-01-tricky/mix.py renders/tr/pic.mp4 renders/tr/mixed.mp4
