#!/bin/bash
# white.py in parallel parts. Usage: white.sh L|R ; run from the repo root
X=$1; N=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 renders/tw/${X}1080.mp4); K=${2:-3}; rm -f renders/tw/${X}_part*
for i in $(seq 0 $((K-1))); do tools/fx-venv/bin/python projects/2026-12-travel-words/white.py $X part $((N*i/K)) $((N*(i+1)/K)) renders/tw/${X}_part$i.mp4 2>/dev/null & done; wait
for i in $(seq 0 $((K-1))); do echo "file ${X}_part$i.mp4"; done > renders/tw/$X.txt; ffmpeg -v error -y -f concat -safe 0 -i renders/tw/$X.txt -c copy renders/tw/${X}_white.mp4
echo "$X source $N, white $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 renders/tw/${X}_white.mp4)"
