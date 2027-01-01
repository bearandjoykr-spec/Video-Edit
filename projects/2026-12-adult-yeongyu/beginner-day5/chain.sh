# zsh chain.sh workdir projectdir Index Comp frames SaveName   : join, bundle, render, mux, check, save
W=$1; P=$2; X=$3; C=$4; F=$5; N=$6; Y=/Users/gimminju/Video-Edit/tools/fx-venv/bin/python; D=/Users/gimminju/Desktop/성인영유
cd $P; $Y plate.py $W join 2>/dev/null; rm -f $W/pub/plate.mp4; ln $W/plate.mp4 $W/pub/plate.mp4; $Y mix.py $W $W/mix.wav | tail -1
pf=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $W/plate.mp4); echo PLATE $pf; [ "$pf" = "$F" ] || exit 1
cd /Users/gimminju/Video-Edit/remotion && npx remotion bundle src/$X --public-dir $W/pub --out-dir $W/bundle 2>&1 | tail -1
npx remotion render $W/bundle $C $W/silent.mp4 --overwrite --concurrency=8 --codec=h264 --crf=18 --muted --image-format=jpeg --jpeg-quality=95 --color-space=bt709 --log=error; echo RENDER $?
ffmpeg -v error -y -i $W/silent.mp4 -i $W/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $W/final.mp4; echo MUX $?
n=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $W/final.mp4); echo FRAMES $n; [ "$n" = "$F" ] && ffmpeg -v error -xerror -i $W/final.mp4 -f null - && echo DECODE OK; date
