# Remotion 镜头设计参考

[返回分镜](../DESIGN.md) · [对照口播](../content/narration.md) · [浏览现有插画](../assets/story/)

先用 video-shotcraft 选镜头动作，再用 Remotion 官方资料把动作落实到帧。录音完成后校准字幕。需要反复对比多个版本时，再参考 vibe-motion 的预览流程。

## GitHub 仓库索引

| 仓库 | 做什么、从哪里看 | 在本片里怎么用 |
|---|---|---|
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 面向 Remotion 产品短片的镜头配方库。看 README 的 UI Entrance、Light & Emphasis 和 Data 示例，观察主体如何入场、焦点如何转移。 | 第 03 章用 `card-stack` 把公司卡片逐张展开，讲到哪家就停在哪家。第 05 章借 `spotlight-sweep` 引导视线，保留架构图全貌。 |
| [GurYN/vibe-motion](https://github.com/GurYN/vibe-motion) | 将自然语言改稿、素材管理、Remotion Studio 预览和导出放在同一工作区。先看 README 的 Asset Management、Remotion Studio Integration 和 Video Export。 | 给 90 秒试剪单独建一个 Composition，固定画幅、帧率和口播，每次只改一个变量，例如标题出现时间。保留两版预览供对读。 |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | Remotion 官方给编码助手的实践指南。按任务查找 sequencing、timing 和 charts 相关规则。 | 第 01 章按月份划分 Sequence，每段用局部帧控制日期和事件入场。第 07 章比较实测结果时固定坐标范围，避免换组后柱高失去可比性。 |
| [remotion-dev/template-tiktok](https://github.com/remotion-dev/template-tiktok) | 用 Whisper.cpp 生成带时间信息的字幕。先读根目录的 `sub.mjs` 和 `whisper-config.mjs`，再看 src 里的字幕渲染。 | 第 00 章用录音时间戳找“排了个队”的落点。中文按语义短句换行，人工校对专名和数字，把逐词高亮留给少数关键词。 |

## 第一组试镜 · 00:08–00:16

用[片头龙虾](../assets/story/00-open.svg)做两版，沿用[开篇试剪](../DESIGN.md)的口播和停顿。先把插画和题字分层，避免画面提前说出包袱。

- **A 版，硬切。** “为了省点时间”保留主持人画面，停半拍，听到“排了个队”再切完整插画。
- **B 版，分层揭示。** 停顿时先切到没有题字的龙虾，听到“队”时让题字淡入，随后定住。借鉴 spotlight-sweep 的焦点转移，只改变题字亮度。
- **回看。** 在“排”字前暂停，确认题字和字幕都没抢答。再正常播放一次，检查下一句开始前能否读完。两版都清楚时，选更贴合主持人停顿的一版。

以上是本片试镜建议。仓库仅作创作和工程参考，未引入依赖。复用具体代码、字体或示例素材前，分别核对许可。
