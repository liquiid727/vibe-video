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

## 追加参考仓库

下面这些仓库补足了从 Remotion 基础工程到具体镜头实现的几个环节。它们作为参考样例使用，不直接并入本项目依赖。

| 仓库 | 做什么、从哪里看 | 在本片里怎么用 |
|---|---|---|
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | Remotion 主仓库。重点看 `packages/core`、`packages/player` 和 examples，确认 `Sequence`、`Series`、`spring`、`interpolate` 及 Player 的正式 API。 | 作为所有镜头实现的 API 依据。先用 `Sequence` 划分叙事段，再用 `spring` 和 `interpolate` 控制入场、停留与退场，避免从博客示例复制过时写法。 |
| [remotion-dev/template-helloworld](https://github.com/remotion-dev/template-helloworld) | 最小可运行的 Remotion 工程模板。可以参考入口文件、Composition 注册、参数传递和渲染命令。 | 新建单独试镜时从这里起步。第 00 章和第 01 章各保留一个小 Composition，固定 1920×1080、24fps 和时长，便于和现有样片逐帧比较。 |
| [remotion-dev/template-3d](https://github.com/remotion-dev/template-3d) | Remotion 与 Three.js 的 3D 场景模板。重点看相机、灯光、帧驱动动画和资源加载。 | 只用于架构图、技术栈和未来展望的短镜头。3D 元素保持低频、短时出现，避免让渲染成本和视觉复杂度超过信息价值。 |
| [remotion-dev/template-tiktok](https://github.com/remotion-dev/template-tiktok) | 竖屏短视频模板，包含字幕时间轴、字体和安全区处理。 | 借鉴字幕分行、关键词高亮和安全边距的做法，再转换为本片的横屏布局。正式口播仍以人工校对后的时间码为准。 |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | 面向编码助手的 Remotion 规则和任务指南，覆盖 sequencing、timing、audio、charts 等主题。 | 写复杂镜头前先查对应主题。尤其用于第 01 章的时间线、第 05 章的架构图和第 07 章的评测柱状图，先固定坐标与时序，再填内容。 |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | React 的 Three.js 渲染器及示例。适合查找相机、几何体、材质和交互式场景的组织方式。 | 只作为 3D 架构图的实现参考。若最终镜头不需要真实透视或光照，优先用 SVG、Canvas 或 CSS，保持渲染稳定。 |
| [ggerganov/whisper.cpp](https://github.com/ggerganov/whisper.cpp) | Whisper.cpp 的本地转录和时间戳处理示例。 | 录音完成后用来生成初始字幕时间轴，再人工修正中文断句、专名、数字和停顿。字幕文件进入剪辑流程前保留原始转录版本。 |

### 推荐的查阅顺序

1. 用 `template-helloworld` 建一个最小 Composition，先验证画幅、帧率、字体和资源路径。
2. 回到 `remotion` 与 `remotion-skills` 查正式 API 和对应主题规则。
3. 需要漫画感时先组合 `video-shotcraft` 的分格、斜切和撞击动作，再在 Remotion 中用遮罩与局部 `Sequence` 实现。
4. 需要 3D 时先看 `template-3d`，只有确实需要透视和灯光才引入 `react-three-fiber`。
5. 录音之后再参考 `template-tiktok` 与 `whisper.cpp` 处理字幕和时间码。

### 许可与复用边界

仓库链接用于学习工程结构和镜头方法。复用代码、字体、音效、示例图片或模型前，需要逐项查看对应仓库的许可证和素材声明。第三方仓库的示例内容不作为本片事实来源，也不替代本项目的录音、实测和素材授权记录。
