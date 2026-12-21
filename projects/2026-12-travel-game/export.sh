#!/bin/bash
# Travel game EP1 package (Joy, 22 Dec 2026: slower, with reading holds). Picture from Remotion TravelGame1, synthesised SFX (sfx.py, holds applied),
# Joy's soundtrack stretched to the new length (atempo, so the boss and clear sections still land) under the SFX, -14 LUFS. Run from the repo root.
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2026-12-travel-game; D=exports/instagram/travel-game-ep1; mkdir -p $D renders
(cd remotion && npx remotion render src/index.ts TravelGame1 ../renders/tg_pic.mp4 --concurrency=6 --log=error </dev/null)
.venv/bin/python $P/sfx.py renders/tg_sfx.wav
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 renders/tg_pic.mp4)
K=$(python3 -c "print(1230/30/$DUR)")            # music tempo factor (<1 = slower)
DL=$(python3 -c "print(int(700/$K))")
G="[1:a]aformat=sample_rates=48000:channel_layouts=stereo[s];[2:a]atempo=$K,adelay=$DL|$DL,volume=0.6,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=out:st=$(python3 -c "print($DUR-1.5)"):d=1.5[m];[s][m]amix=inputs=2:normalize=0:duration=first"
J=$(ffmpeg -hide_banner -i renders/tg_pic.mp4 -i renders/tg_sfx.wav -i $P/music/EP1_full_40s.mp3 -filter_complex "$G,loudnorm=I=-14:TP=-2:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/{/,/}/p')
v() { echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -nostdin -v error -y -i renders/tg_pic.mp4 -i renders/tg_sfx.wav -i $P/music/EP1_full_40s.mp3 \
  -filter_complex "$G,loudnorm=I=-14:TP=-2:LRA=11:measured_I=$(v input_i):measured_TP=$(v input_tp):measured_LRA=$(v input_lra):measured_thresh=$(v input_thresh):offset=$(v target_offset):linear=true,aresample=48000[a]" \
  -map 0:v -map "[a]" -c:v libx264 -preset slow -profile:v high -level 4.1 -b:v 9M -maxrate 12M -bufsize 18M -pix_fmt yuv420p \
  -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -t $DUR "$D/TravelGame_EP1_immigration.mp4"
ls -la $D
