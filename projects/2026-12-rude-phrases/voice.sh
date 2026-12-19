#!/bin/bash
# Clean Mark's voice (Joy, 19 Dec: it rang like a karaoke mic): DeepFilterNet noise + room reduction, a soft expander to shorten the
# room tail between words, EQ (less boxy 300-500 Hz, more presence), light de-esser and compression. Writes audio_voice_clean.wav (mix.py).
set -e; export PATH=/opt/homebrew/bin:$PATH
P=projects/2026-12-rude-phrases; mkdir -p $P/df
ffmpeg -v error -y -i $P/audio_voice.wav -ac 1 -ar 48000 $P/df_in.wav
tools/deepfilter/deep-filter -a 40 -D -o $P/df $P/df_in.wav
ffmpeg -v error -y -i $P/df/df_in.wav -af "highpass=f=90:poles=2,agate=threshold=0.015:ratio=2.2:attack=4:release=140:range=0.25,lowshelf=f=180:g=-2,equalizer=f=420:t=q:w=1.1:g=-4,equalizer=f=800:t=q:w=1.4:g=-1.5,equalizer=f=3000:t=q:w=0.9:g=3,deesser=i=0.35:f=0.45,highshelf=f=9000:g=1.5,acompressor=threshold=-22dB:ratio=2.5:attack=6:release=110:makeup=2,alimiter=limit=0.89" -ac 2 -ar 48000 $P/audio_voice_clean.wav
rm -f $P/df_in.wav; echo cleaned
