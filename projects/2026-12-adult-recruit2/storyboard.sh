#!/bin/bash
# Storyboard stills for AdultRecruit2: hook, comments, then each caption after its line 2 appears. Usage (repo root): bash projects/2026-12-adult-recruit2/storyboard.sh OUTDIR
set -e; D=${1:-out/r2sb}; cd remotion; mkdir -p "$D"
F=$(python3 -c "
import json;c=json.load(open('src/adult2.json'))['caps']
ts=[0.8,3.6]+[(x.get('l2') or x['s'])+.6 for x in c[2:]]
print(' '.join(str(int(t*30)) for t in ts))")
echo $F | tr " " "\n" | xargs -P 5 -I{} sh -c 'npx remotion still src/index.ts AdultRecruit2 "$0/f$(printf %05d {}).png" --frame={} --log=error --timeout=60000 </dev/null' "$D"
ffmpeg -v error -y -pattern_type glob -i "$D/f*.png" -vf "scale=300:-1,tile=7x2:padding=6:color=white" -frames:v 1 "$D-sheet.jpg"; echo "$D-sheet.jpg"
