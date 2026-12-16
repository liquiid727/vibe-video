# Vibe Video · 2026 Agent 技术年度回顾与 2027 展望

**关掉对话框以后，AI 还在做什么？**

从三月深圳排队装“龙虾”切入，回看 2026 年的产品、工程和产业变化。九章，约 25 分钟。资料截至 2026 年 12 月 16 日，实测及拍摄尚未进行。

[读策划案](flow.md) · [读完整试读稿](content/narration.md) · [查来源](content/sources.csv) · [看视觉与分镜](DESIGN.md)

| 正片 | 内容 |
|---|---|
| 00–01 | [开篇、2022–2027 时间线及 2026 逐月大事](content/timeline.md) |
| 02 | [技术关键词与 Harness Engineering](content/keywords.md) |
| 03–04 | [全球六家公司](content/global.md) · [DeepSeek 与 DSH 源码专题](content/deepseek.md) |
| 05 | [六种架构与十层技术栈](content/architecture.md) |
| 06 | [产品实景与十个产业选题](content/cases.md) |
| 07 | [许愿式生产力测试](content/benchmark/briefs.md) · [三家六题记录表](content/benchmark/runs.csv) |
| 08 | [2027 展望](content/outlook.md) |

## 修改与试读

改稿时直接编辑上表中的分章文件。通常用引用段落写口播，第 04 章读分镜表中栏，第 07 章读开场和每题的“录屏前导”。回到仓库根目录运行 `python3 content/compile.py`，可重新生成连读稿和来源表，并检查时间码、文件引用和测试材料。连读稿内的实测留白要等录屏后再填。

## 原始素材与历史实验

- [选题初稿](2026-agent-annual-review-2027-outlook.md)和[原始讨论](references/flow-original.txt)保留原貌，名称、日期及章节安排以本次查证为准。
- [跨年演进图](assets/agent-timeline-2022-2027.png) · [应用架构](assets/agent-evolution-stages.png) · [技术栈](assets/agent-technology-stack.png)
- [50 秒技术样片](previews/pilot.mp4) · [旧分镜](references/pilot-design.md) · [渲染工程](pilot/README.md) · [演示网页](pilot/report/README.md) · [实验质检](quality-report.md)。旧样片用模拟订单验证网页交互和编码，不能当成模型实测证据。
