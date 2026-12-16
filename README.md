# Vibe Video · 2026 Agent 技术年度回顾与 2027 展望

**关掉对话框以后，AI 还在做什么？**

从三月深圳排队装“龙虾”切入，回看 2026 年的产品、工程和产业变化。九章，约 25 分钟。资料截至 2026 年 12 月 16 日，实测及拍摄尚未进行。

[打开图文对读页](content/reader.html) · [看带语气的口播稿](content/narration.md) · [只读台词](content/voice.md) · [读策划案](flow.md) · [查来源](content/sources.csv) · [看视觉与分镜](DESIGN.md) · [Remotion 镜头参考库](references/remotion.md)

| 正片 | 内容 |
|---|---|
| 00–01 | [开篇、2022–2027 时间线及 2026 逐月大事](content/timeline.md) |
| 02 | [技术关键词与 Harness Engineering](content/keywords.md) |
| 03–04 | [全球六家公司](content/global.md) · [DeepSeek 与 DSH 源码专题](content/deepseek.md) |
| 05 | [六种架构与十层技术栈](content/architecture.md) |
| 06 | [产品实景与十个产业选题](content/cases.md) |
| 07 | [许愿式生产力测试](content/benchmark/briefs.md) · [三家六题记录表](content/benchmark/runs.csv) |
| 08 | [2027 展望](content/outlook.md) |

## 漫画转场试色

[朱红黑白版](previews/scarlet.mp4) · [电光蓝荧光黄版](previews/volt.mp4) · [并排看四组关键帧](previews/comic.jpg) · [渲染脚本](pilot/comic/render.mjs)

两版均为 16 秒，使用相同的镜头和节拍。重点比较三格分镜的阅读顺序，以及斜切后标题的辨识度。

## 看图排练

![图文对读页预览](previews/reader.png)

下载或在本地打开 [reader.html](content/reader.html)，联网时四处现场照从报道原站加载，点图下署名回看报道。照片供选材排练，公开发布前需另核授权。离线时使用内嵌插图。左右键换段，空格向后，点图放大。排练时开提示看语气和停顿，录制时可关掉。点章节目录跳到第 05 章，试试在“再点一次，还是先查一眼”时停两秒再换图。

[32 幅配图总览](previews/storyboard.png) · [取用 SVG](assets/story/) · [18 枚透明图标](assets/story/icons/README.md) · [开场到片尾的语气和分镜](DESIGN.md)

## 修改与试读

改稿时直接编辑上表中的分章文件。通常用引用段落写口播，第 04 章读分镜表中栏，第 07 章读开场和每题的“录屏前导”。回到仓库根目录运行 `python3 content/compile.py`，会生成图文稿、纯口播、离线对读页、插图和来源表，并检查时间码、本地引用和测试材料。表演提示写在台词开头的【】里，重音用 Markdown 加粗。增删口播段时，在 [story.py](content/story.py) 同步调整配图的章号和段号，均从 0 起算。第 07 章的实测留白等录屏后再填。

## 原始素材与历史实验

- [选题初稿](2026-agent-annual-review-2027-outlook.md)和[原始讨论](references/flow-original.txt)保留原貌，名称、日期及章节安排以本次查证为准。
- [跨年演进图](assets/agent-timeline-2022-2027.png) · [应用架构](assets/agent-evolution-stages.png) · [技术栈](assets/agent-technology-stack.png)
- [50 秒技术样片](previews/pilot.mp4) · [旧分镜](references/pilot-design.md) · [渲染工程](pilot/README.md) · [演示网页](pilot/report/README.md) · [实验质检](quality-report.md)。旧样片用模拟订单验证网页交互和编码，不能当成模型实测证据。
