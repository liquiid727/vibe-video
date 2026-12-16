# 50 秒样片工程

[成片](../previews/pilot.mp4) · [字幕](../previews/pilot.zh-CN.srt) · [分镜与素材出处](../references/pilot-design.md) · [检查记录](../quality-report.md)

## 重渲染

本版本在 Apple Silicon 的 macOS 上制作。使用 Node.js 26、npm、Google Chrome 和随项目安装的 FFmpeg、FFprobe。锁文件指定了 darwin-arm64 的原生二进制包。其他平台需改用对应平台的二进制和字体。以下命令从仓库根目录开始。

```sh
cd pilot
npm ci --ignore-scripts
chmod +x node_modules/@ffmpeg-installer/darwin-arm64/ffmpeg node_modules/@ffprobe-installer/darwin-arm64/ffprobe
source env.sh
node prep/prepare.mjs
hyperframes lint scene
node prep/render.mjs --smoke
node prep/render.mjs --stills
node prep/render.mjs
```

首条渲染命令生成 `work/five-seconds.mp4`，第二条在 `output/playwright/` 抽帧并测试乱序定位，最后一条写入 `../previews/pilot.mp4`。脚本从本地文件截取画面，无需登录。可用 `hyperframes preview scene` 调试时间轴。交付的 MP4 走 Playwright 控制本机 Chrome + FFmpeg 管道，规避 HyperFrames 托管浏览器安装等待和随机跳转视频帧滞留的问题。

## 修改不同部分

- 画面在 [scene/film.js](scene/film.js)，HTML 时间轴在 [scene/index.html](scene/index.html)。GSAP 脚本由 `prep/prepare.mjs` 从已锁定版本的 npm 依赖复制。无需重复下载生成配音所用的模型。
- 口播在 [prep/lines.json](prep/lines.json)，每项依次是起始秒、结束秒、字幕和可选的合成读法。运行 `node prep/prepare.mjs` 更新画面字幕与 SRT。试读为本地 [Kokoro v1.1 中文模型](https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh) 合成，默认声线 3。真人音轨可替换 `audio/voice.wav`，用单声道、已剪好并与时间轴对齐的文件。执行 `bash prep/mix.sh` 后重新渲染。
- 原创配乐与音效见 [score/compose.py](score/compose.py)，使用 `uv run score/compose.py` 重新生成。混音、配乐和独立人声均随工程保存。
- 网页实录在 [scene/demo.mp4](scene/demo.mp4)，[输入、验收表和导出说明](report/README.md)位于 report。重录用 `node prep/record.mjs`，输入框变更、点击和文件导出都在本机 Chrome 中执行。指针位置按帧保存在 `scene/pointer.js`，叠加的深色数字提示仅供观众跟读。使用 `python3 report/verify.py` 校验两份 PPTX。
- 重建试读可安装 Python 3.13、sherpa-onnx 2.0.4、numpy 和 soundfile，将 [Kokoro 模型包](https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_1.tar.bz2) 解压到 `work/kokoro-multi-lang-v1_1/`，再运行 `python3 prep/tts.py` 和 `bash prep/mix.sh`。可选的 `prep/checkvo.py` 使用 [SenseVoice](https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17) 的 model.int8.onnx 及 tokens.txt，分别置于 `work/asr.onnx` 和 `work/tokens.txt`。仅 `prep/stills.py` 拼图需要 Pillow。
