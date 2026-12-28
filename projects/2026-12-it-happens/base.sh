#!/bin/bash
# Joy + room, 4 parallel parts -> remotion/public/ih/base.mp4 (run from the repo root)
set -e; O=renders/ih; N=$(python3 -c "import json;print(json.load(open('remotion/src/data/itHappens.json'))['frames'])")
for i in 0 1 2 3; do tools/fx-venv/bin/python projects/2026-12-it-happens/build.py part $((N*i/4)) $((N*(i+1)/4)) $O/base$i.mp4 & done; wait
for i in 0 1 2 3; do echo "file base$i.mp4"; done > $O/b.txt; ffmpeg -nostdin -v error -y -f concat -safe 0 -i $O/b.txt -c copy remotion/public/ih/base.mp4; echo base $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 remotion/public/ih/base.mp4) of $N
