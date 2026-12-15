set -e
source env.sh
ffmpeg -loglevel error -y -i audio/voice.wav -i score/score.wav -filter_complex "[0:a]highpass=f=75,acompressor=threshold=0.155:ratio=2.0:attack=7:release=120:makeup=1.45,aresample=48000,pan=stereo|c0=c0|c1=c0[v];[1:a]volume='0.22+0.19*min(1,max(0,(t-47.6)*2.8))':eval=frame[m];[v][m]amix=inputs=2:normalize=0,alimiter=limit=0.87:level=false:attack=4:release=70,atrim=duration=50[a]" -map '[a]' -ar 48000 scene/mix.wav
