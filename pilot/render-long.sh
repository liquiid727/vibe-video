#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
source env.sh
python3 long_prepare.py
.venv/bin/python long_tts.py
ffmpeg -v error -y -stream_loop -1 -i score/score.wav -t 1500 -ar 48000 -ac 2 work/long_score.wav
ffmpeg -v error -y -i audio/long_voice.wav -i work/long_score.wav -filter_complex "[0:a]highpass=f=75,acompressor=threshold=0.155:ratio=2:attack=7:release=120:makeup=1.45,aresample=48000,pan=stereo|c0=c0|c1=c0[v];[1:a]volume=0.18[m];[v][m]amix=inputs=2:normalize=0,alimiter=limit=0.87:level=false:attack=4:release=70,atrim=duration=1500[a]" -map '[a]' -ar 48000 work/long_mix.wav
node long_render.mjs
ffmpeg -v error -y -i work/long-video.mp4 -i work/long_mix.wav -map 0:v -map 1:a -t 1500 -c:v copy -c:a aac -b:a 224k -ar 48000 -movflags +faststart ../previews/agent-annual-review-25m.mp4
cp work/long_mix.wav ../previews/agent-annual-review-25m.wav
ffprobe -v error -show_entries format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels -of json ../previews/agent-annual-review-25m.mp4 > ../previews/agent-annual-review-25m.probe.json
echo "saved ../previews/agent-annual-review-25m.mp4"
