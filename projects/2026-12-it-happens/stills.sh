#!/bin/bash
# 12 preview stills -> projects/2026-12-it-happens/storyboard.jpg
set -e; cd remotion; O=../renders/ih; rm -rf $O/bundle $O/st*.png; npx remotion bundle src/index.ts --out-dir $O/bundle --log=error </dev/null
i=0; for fr in 30 215 330 372 420 620 890 1140 1270 1450 1740 2050; do i=$((i+1)); npx remotion still $O/bundle ItHappens $O/st$(printf %02d $i).png --frame=$fr --log=error </dev/null & [ $((i%4)) = 0 ] && wait; done; wait
cd $O; ffmpeg -v error -y -pattern_type glob -i 'st*.png' -vf "scale=400:-2,tile=6x2" -frames:v 1 -update 1 ../../projects/2026-12-it-happens/storyboard.jpg; echo stills ok
