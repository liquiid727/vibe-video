#!/bin/bash
set -e
cd "$(dirname "$0")/.."
source env.sh
.venv/bin/python opening/pulse.py
ffmpeg -loglevel error -y -i work/opvoice.wav -i work/pulse.wav -i work/foley.wav -filter_complex '[0:a]highpass=f=75,acompressor=threshold=0.15:ratio=2:makeup=1.4,aresample=48000,pan=stereo|c0=c0|c1=c0,asplit[v][key];[1:a][key]sidechaincompress=threshold=0.055:ratio=3:attack=25:release=320[m];[v][m][2:a]amix=inputs=3:normalize=0,alimiter=limit=0.87:level=false' work/recut.wav
CUT=2 node opening/render.mjs
