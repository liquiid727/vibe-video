export PATH="$PWD/node_modules/@ffmpeg-installer/darwin-arm64:$PWD/node_modules/@ffprobe-installer/darwin-arm64:$PWD/node_modules/.bin:$PATH"
export HYPERFRAMES_FFMPEG_PATH="$PWD/node_modules/@ffmpeg-installer/darwin-arm64/ffmpeg"
export HYPERFRAMES_FFPROBE_PATH="$PWD/node_modules/@ffprobe-installer/darwin-arm64/ffprobe"
export HYPERFRAMES_TELEMETRY_DISABLED=1
if test -x "$PWD/work/chrome-headless-shell-mac-arm64/chrome-headless-shell"; then
  export PRODUCER_HEADLESS_SHELL_PATH="$PWD/work/chrome-headless-shell-mac-arm64/chrome-headless-shell"
fi
