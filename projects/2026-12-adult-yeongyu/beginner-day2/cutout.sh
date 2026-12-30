#!/bin/sh
# Cut Mark out with Apple Vision. sh cutout.sh workdir   (needs workdir/rg/M_*.mp4 from matte.py; writes workdir/vm/M_*.mkv; about 12 minutes for 11,000 frames)
export W="$1"; mkdir -p "$W/vm"; [ -x "$W/person" ] || swiftc -O "$(dirname "$0")/person.swift" -o "$W/person" || exit 1
ls "$W"/rg/M_*.mp4 | xargs -P 3 -n 1 sh -c 'n=$(basename "$0" .mp4); [ -f "$W/vm/$n.mkv" ] && exit; ffmpeg -v error -i "$0" -f rawvideo -pix_fmt bgra - | "$W/person" | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 30 -i - -c:v ffv1 -pix_fmt gbrp -f matroska "$W/vm/$n.part" && mv "$W/vm/$n.part" "$W/vm/$n.mkv" && echo ok $n'
