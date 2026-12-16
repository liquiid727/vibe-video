# 年度开篇试剪

本地预览在 previews/opening-hd.mp4。使用 1080p、24 fps、Kokoro 临时旁白和项目原有配乐。首十秒两张照片来自[深圳特区报报道](https://pub.timedg.com/s/2026-03/09/AP69ae8a53e4b0a0e2a292df70.html)，仅供选材审片，公开版需替换或取得使用许可。

沿用 pilot 中的环境和模型，在 work 里按报道顺序备好 queue1.jpg 和 queue2.jpg。仓库根目录执行 `bash pilot/opening/build.sh`。调整 lines 后重新生成配音时间，注意手动复核 12.72 秒题字与 sound.py 的音效落点。以正式录音替换时要重新计时。

节奏版运行 bash pilot/opening/recut.sh。需先生成 work/opvoice.wav 与 work/cues.json。沿用原旁白，独立生成 90 秒配乐和提示音。重录后须同步调整 pulse.py 与 render.mjs 的重音切点。
