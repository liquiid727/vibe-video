#!/bin/bash
set -e
cd "$(dirname "$0")/.."
source env.sh
for i in 1 2; do test -s work/queue$i.jpg || { echo "Missing work/queue$i.jpg"; exit 1; }; done
.venv/bin/python opening/voice.py
.venv/bin/python opening/sound.py
ffmpeg -loglevel error -y -i work/opbed.wav -i work/opvoice.wav -filter_complex '[1:a]highpass=f=75,acompressor=threshold=0.15:ratio=2:makeup=1.4,pan=stereo|c0=c0|c1=c0[v];[v][0:a]amix=inputs=2:normalize=0,alimiter=limit=0.87:level=false,apad,atrim=duration=90' -ar 48000 -ac 2 work/opmix.wav
node opening/render.mjs
ffmpeg -loglevel error -y -i ../previews/opening-hd.mp4 -vf 'fps=1/5,scale=960:540:flags=lanczos,tile=3x6' -frames:v 1 ../previews/opening-hd.png
