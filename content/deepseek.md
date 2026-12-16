# 04　DeepSeek 这一年，谁在等下一条消息？

[回到全片策划](../flow.md) · 建议 2 分钟 · 资料截至 2026 年 12 月 16 日

**这一章要让人记住的细节**　一个工程师可以下班，第二天沿着昨晚的讨论继续工作。对 Agent 来说，这需要保存任务进度、等到新消息、再找到对应的工作现场。DeepSeek 今年公开的框架和研究原型，恰好让我们看清这几步怎么分工。

## 可试读口播和画面

下表用章内时间。读中栏口播，跳过【】内的表演提示。右栏供剪辑查阅。第 3、4 镜是按公开设计编排的例子，画面持续标注「研究原型 · 流程示意」。

| 时间 | A-roll 口播 | B-roll 和来源 |
|---|---|---|
| 00:00–00:17 | 【凑近看小字 · “脚注”稍重】这个问题，DeepSeek 把线索写进了**脚注**。四月，V4 的 Pro 和 Flash 亮相。七月底的一次更新，测代码能力时，他们特地交代了考场里摆的是什么。DeepSeek Harness，极简模式。 | 从四月 V4 双模型时间点滑到七月，放大 [7 月 31 日更新的注 1](https://api-docs.deepseek.com/zh-cn/updates/)。框住「即将发布」，避免把评测日期当成框架首发日。 |
| 00:17–00:39 | 同一个人去装书柜，一次给把螺丝刀，一次推来一车工具，计时成绩能直接比吗？DeepSeek Harness，简称 DSH。极简模式给它跑命令、改文件的工具。换个配置，还能接入更多插件。每一步拿了什么、做了什么，翻记录都能看见。 | 并排画出 Minimal 与 Standard 两种配置，再切到 [开发者预览页](https://www.deepseek.com/harness/zh/) 的 Trajectory 区域。标题写「配置差异」，不给两栏虚构分数。 |
| 00:39–01:00 | 十月底，他们又公开了一个研究原型。假设我在项目里留言，“能不能补个安装说明？”系统先看这事能不能接。Router 负责分派，Worker 领了工单，在单独的工作目录里把说明补上。 | [原型说明](https://github.com/deepseek-ai/dsh-superagent-prototype)先露出研究用途声明。用自绘时间线串起「新消息 → 规则检查 → 接单 → 独立工作目录」。 |
| 01:00–01:23 | 【“第二天”之前停一秒 · 让屏幕上的钟走过去】傍晚六点半，轮到我审。然后全套系统最慢的那个环节出现了。**我下班了**。第二天早上九点十分，我才回“少了一个步骤”。新评论沿着原工单找到昨天的工作。中间这一宿，保存好进度，等消息就行，模型可以歇着。 | 左侧时间从 18:30 跳到次日 09:10，右侧任务编号不变。「等待审阅」期间停止推理动画，保留监听标记。评论到达后重新点亮对应任务。参见[执行说明](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/main/docs/003-execution.md)。 |
| 01:23–01:46 | 再把镜头转回模型。九月，V4.1 Flash 能看图。十月，官方演示了用几句话做三维场景。十一月，应用接口能读文件、查网页。十二月，模型能看窗口，判断下一步。得到授权，客户端才去点、去输，再把结果送回来。 | 依次出现「看图、做项目、接工具、动手操作」。依次对应下表 9 月 10 日、10 月 17 日、11 月 13 日和 12 月 14 日的出处。将演示与可用功能分开标注。 |
| 01:46–02:00 | 同一件事里，模型拿主意，框架把工具接好，等消息的系统负责明早再叫它。现在回到那封改期邮件。简报写对了。我的日历呢？ | 模型、任务状态、事件源依次留在画面，接第 05 章的系统架构。 |

## 给编导的年度时间线

| 2026 年 | 可核对的变化 | 可用的叙事角度 |
|---|---|---|
| 4 月 24 日 | [V4-Pro 与 V4-Flash 预览版接入 API](https://api-docs.deepseek.com/zh-cn/updates/)，支持两种接口格式。 | 把模型供给与后续的工具环境分开记。 |
| 7 月 31 日 | [V4-Flash 正式版 API 公测](https://api-docs.deepseek.com/zh-cn/updates/)。更新说明列明公开 Code Agent 测试用的极简模式和推理设置。该条更新的范围是 Flash API。 | 一条脚注切入，回答为什么评测要记录 Harness 和版本。 |
| 8 月 17 日 | [DSH 候选版 v0.1.0-rc.7](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.1.0-rc.7) 把 Codex 与 Claude Code 的子代理任务接入任务面板。 | 可用来讲「同一处看各个任务」。这条是版本更新记录，不能直接推断首次开源的日期。 |
| 8 月 21 日至 9 月 10 日 | [8 月的视觉实验模型](https://api-docs.deepseek.com/zh-cn/updates/)上线 API。随后 [V4.1 Flash](https://api-docs.deepseek.com/zh-cn/news/news260910/) 支持原生视觉理解。 | 「看懂屏幕」与「操作应用」分镜呈现，二者有不同的技术前提。 |
| 10 月 17 日 | [Flash-1017 公告](https://api-docs.deepseek.com/zh-cn/news/news261017/)展示在 DSH 中生成的故宫三维模型等案例，并开放 Search、Fetch 接口。 | 这里用一句「官方展示过」，留到第 07 章拿自己的题目检验「许愿」的实际边界。 |
| 10 月 31 日 | [dsh-superagent-prototype 的公开代码提交](https://github.com/deepseek-ai/dsh-superagent-prototype/commit/8c32a9dc5d72c033816c6a8110b37f40cf94fba4)。团队把它描述为围绕一个 GitHub 仓库协作的研究原型。 | 这是提交日期。不要写成面向所有用户上线通用个人助手。 |
| 11 月 13 日 | [应用 API 更新](https://api-docs.deepseek.com/zh-cn/updates/)把搜索、读链接、文件解析和上下文拼接接入对话流程，也提供独立的 OCR、语音识别与合成等接口。 | 十月开放单个搜索工具，十一月把相关能力集成到对话调用中。两个节点讲清层次即可。 |
| 12 月 14 日 | [V4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/news/news261214/) 加强并行工具调用和长任务电脑操作。同日 [DSH v0.3.0-rc.2](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.3.0-rc.2) 提供内置电脑操作开关。 | [官方指南](https://api-docs.deepseek.com/zh-cn/guides/computer_use/)注明在 DSH 中默认关闭，访问应用还需用户许可。模型更新和客户端能力各占一行。 |

## 架构核查与拍摄依据

**第一层，框架提供什么。** [DeepSeek Harness 开发者预览说明](https://www.deepseek.com/harness/zh/)描述了插件组合方式。Cordis 管理插件及依赖，模型、工具、会话、调度和存储等能力由插件提供，彼此通过服务与事件协作。会话采用追加式日志，工具调用与结果可以回看。当前[产品页](https://www.deepseek.com/zh/harness/)也列出定时执行任务的例子，自动化任务仍标为实验性。回放执行记录、按计划启动工作、长期记住个人偏好分别需要不同证据。

**第二层，团队怎样用它做研究。** 以下代码统一定位到 [8c32a9d 的原型说明](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/README.md)。作者说明开源版本经过调整，与内部版本和设计文章并不完全一致。以下机制适用于这个原型，不可推广为每个 DSH 会话的默认结构。

| 镜头里的问题 | 可以指给观众看的实现 | 解释边界 |
|---|---|---|
| 谁收消息？ | [GitHub 消息源](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/src/sources/github.ts)轮询通知与仓库活动。系统收到消息后，由[规则与引擎](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/docs/007-architecture.md)判断是否提交处理。 | 事件驱动可以由定期查询带来新事件。画面不要暗示所有消息都由对方即时推送。 |
| 谁分派，谁执行？ | [执行文档第 23–29 行](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/docs/003-execution.md#L23-L29)区分主会话使用的 router 预设和执行会话使用的 worker 预设。[执行器](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/src/executor/dsh.ts#L23-L24)按工单编号生成会话 ID。 | 图里让每项工单各有一个工作目录。Router 和 Worker 在这里是职责与预设，不据此断言存在两台服务器或两个专用模型。 |
| 为什么次日能续上？ | [状态存储](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/src/app/store.ts#L1-L2)使用 SQLite。[工单阶段与触发条件](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/docs/003-execution.md#L7-L21)区分等待人、空闲和工作中。新的评审事件可以[唤醒正在等评审的执行会话](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/docs/003-execution.md#L90)。 | 保留工单记录不等于每个后台进程都能原地续跑。[恢复说明](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/8c32a9dc5d72c033816c6a8110b37f40cf94fba4/docs/003-execution.md)写明重启会中止部分工作，繁忙时中断的任务会带恢复说明重新开始。 |

**第三层，怎么实拍。** 先用自建测试仓库和无敏感内容的说明文档，保留一次请求、等待审阅、收到补充评论后三段画面。对照工单编号、更新前后的文件和活动时间。若无法完成实录，保留「流程示意」字样，不制作仿官方界面或虚构用时。官方案例只作查证线索，镜头素材的使用权限单独登记。本文已核对文档和代码，未运行原型或完成商业产品横测。
