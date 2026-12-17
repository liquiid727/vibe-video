#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
source env.sh

node prep/prepare.mjs
hyperframes lint scene
node prep/render.mjs --smoke
node prep/render.mjs --stills
node prep/render.mjs --output ../previews/pilot-final.mp4
cp scene/mix.wav ../previews/pilot-final.wav

ffprobe -v error \
  -show_entries format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels \
  -of json ../previews/pilot-final.mp4 > ../previews/pilot-final.probe.json
echo "Saved ../previews/pilot-final.mp4"
cat ../previews/pilot-final.probe.json
