#!/bin/bash
# Clean Mark's voice. Joy, 19 Dec: first it rang like a karaoke mic, then (after strong cleanup) it sounded choked/muffled. So: mild
# DeepFilterNet room reduction (-a 15), no gate, a gentle boxy cut, presence and air back up, light compression. Writes audio_voice_clean.wav (mix.py).
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2026-12-rude-phrases; mkdir -p $P/df
ffmpeg -v error -y -i $P/audio_voice.wav -ac 1 -ar 48000 $P/df_in.wav
tools/deepfilter/deep-filter -a 15 -D -o $P/df $P/df_in.wav
ffmpeg -v error -y -i $P/df/df_in.wav -af "highpass=f=80:poles=2,equalizer=f=380:t=q:w=1.2:g=-2.5,equalizer=f=2500:t=q:w=1:g=2.5,equalizer=f=5000:t=q:w=1:g=1.5,highshelf=f=8500:g=3,deesser=i=0.25:f=0.5,acompressor=threshold=-20dB:ratio=2:attack=10:release=150:makeup=1.5,alimiter=limit=0.89" -ac 2 -ar 48000 $P/audio_voice_clean.wav
rm -f $P/df_in.wav; echo cleaned
