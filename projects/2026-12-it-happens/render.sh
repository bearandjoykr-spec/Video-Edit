#!/bin/bash
# Picture in 4 parallel parts, cover, sound mix, storyboard. Run from the repo root -> renders/ih/mixed.mp4, cover.png
set -e; O=../renders/ih; N=$(python3 -c "import json;print(json.load(open('remotion/src/data/itHappens.json'))['frames'])"); cd remotion; rm -rf $O/bundle; npx remotion bundle src/index.ts --out-dir $O/bundle --log=error </dev/null
npx remotion still $O/bundle ItHappens $O/cover.png --frame=${COVER:-1993} --props='{"cover":true}' --log=error </dev/null &
for i in 0 1 2 3; do npx remotion render $O/bundle ItHappens $O/p$i.mp4 --frames=$((N*i/4))-$((N*(i+1)/4-1)) --concurrency=2 --muted --crf=15 --log=error </dev/null & done; wait
cd $O; for i in 0 1 2 3; do echo "file p$i.mp4"; done > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy pic.mp4; cd ../..; .venv/bin/python projects/2026-12-it-happens/mix.py renders/ih/pic.mp4 renders/ih/mixed.mp4
