# 00–01　从一条长队看 2026 年的 Agent

[全片策划](../flow.md) · 正片 00:00–04:00 · 取材截至 2026 年 12 月 16 日

## 00　开篇试读 · 00:00–01:00

> 三月，深圳腾讯大厦门口排起了长队。大家赶来，请工程师帮自己装一只“龙虾”，OpenClaw。以前用 AI，注册个账号就够了。这回怎么还有人愿意专门跑一趟？
>
> 把时间往回拨。2022、2023 年，大家忙着试 AI 能写什么、画什么。2024 年，它帮你查资料、补代码。2025 年，Claude Code、Codex 先后出现。你可以把整项任务交出去，等它做完，再打开结果看。
>
> 到了 2026 年，我觉得最有意思的变化，发生在你关掉对话框以后。明天有了新情况，它还知道上次做到哪儿吗？谁让它接着干？它又怎么知道，哪一步该停下来问你？
>
> 我想用两个词来回顾这一年。一个是持续运行的 Agent，一个是让它能这样工作的工程方法，Harness Engineering。我们从一月说起。

**导演笔记**　开头只放当日可核对的现场信息。没有获准使用的现场素材时，用“深圳 · 3 月 6 日”、腾讯大厦地名、报道标题和原文出处做版面，避免用虚构人群冒充新闻影像。长队是悬念，接着退回 2022，片名出现后才进入 2026 年内的正序。现场见[新华社 3 月 10 日报道](https://www3.xinhuanet.com/politics/20260310/7cef44b941354fca858b9e10ce9dd085/c.html)。

![供片头拆分重绘的五段时间线](../assets/agent-timeline-2022-2027.png)

**画面中的年份表示本片选择的观察重心。** 2022–2023 生成内容，2024 辅助与工具调用，2025 规划和执行任务，2026 持续运行。最后的 2027 先留空，用虚线标出“预测”，到片尾再填。片头可引用 [2022 年 ChatGPT](https://openai.com/index/chatgpt/)、[2024 年 Computer Use 公测](https://www.anthropic.com/news/3-5-models-and-computer-use)、[2024 年 MCP 发布](https://www.anthropic.com/news/model-context-protocol)、[2025 年 Claude Code 研究预览](https://www.anthropic.com/news/claude-3-7-sonnet)与 [Codex 云端研究预览](https://openai.com/index/introducing-codex/)。注意图中 MCP 放在 2025 年，讲的是采用背景。可参照 [2024 年工作流与 Agent 的区分](https://www.anthropic.com/research/building-effective-agents)及 [2025 年跨会话任务的实验](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)。

## 01　全年主叙事 · 01:00–04:00

### 01:00–01:55　1—3 月，普通人从哪里接触到 Agent？

> 一月，Anthropic 推出了 Cowork。他们发现，有人拿写代码的工具整理文件、给表格写公式。索性把这套能力搬上桌面。你选一个文件夹，说说想怎么整理，再回到这个文件夹里看成果。
>
> OpenClaw 走了另一条路。你打开平时的聊天软件，另一头连着一台可以替你工作的机器。二月，Codex 的桌面应用让你能同时看好几项任务的进度。到了三月，连给自家电脑装上 OpenClaw，都能让人排起长队。
>
> 这也解释了为什么“装上了”只是个开始。它能看到我哪些文件？我不在的时候，运行一次得花多少钱？这些问题，很快就从开发者的电脑，走进了普通人的生活。

**画面**　先给文件夹前后，再给聊天消息与执行环境的并置，最后回到三月现场。用[新华社后续走访](https://app.xinhuanet.com/news/article.html?articleId=202604036f6bd6a5cd354b3695e2fda69e34f761)提示试用成本。一次排队说明关注度，不代表全国渗透率。

### 01:55–02:56　4—8 月，为什么一家家都在做运行环境？

> 想象一下，交给 AI 的活儿做到一半，运行它的那台机器出了问题。你最想知道的，恐怕是刚才那半小时白干了没有。
>
> 四月，Anthropic 把他们做 Managed Agents 的过程写了出来。最早，工作记录、控制下一步的程序、动手执行的环境，全塞在一个容器里。后来，他们把这三样拆开。程序中断，另一份程序可以去读记录，找到上一次发生的事。这个细节，比一句“支持长任务”具体多了。
>
> 五月，Google 举了个例子，让助手在后台追踪学校通知。六月，OpenAI 说，Codex 用户里大约五分之一已经是知识工作者。到了七八月，行业还在处理更琐碎的问题。工具怎么接？下次请求怎么找到上次那项工作？如果预算花完，能不能先停下来？这些细节，决定了你敢不敢合上电脑。

**画面**　用一个断点演示“记录仍在”，明确标注架构示意。切 Google 的官方例子和 Codex 人群比例。最后停在预算上限提示，给两秒看清楚。口播中的三段按侧重点划分，五月已有常驻产品尝试。

### 02:56–04:00　9—12 月，产品开始争夺两次对话之间的时间

> 九月，Meta 介绍了 Muse，OpenAI 也公布了 Dots。拿找房子来说，以前你问一次，它列一次。现在，假如预算合适、还能养狗的房源明天才挂出来，你希望它到时候再来找你。这件事最难拍的地方，恰好是中间那段什么都没发生的时间。
>
> 十月，DeepSeek 团队公开了一个研究原型。它等的是开发者的下一条评论。十一月，微软把问题推进到公司里面。一个能自己回来接着干活的助手，得有自己的身份，还得有人负责。
>
> 十二月，OpenAI 给出了一组数。在他们的企业样本里，半年间，Agent 类产品占输出词元的比例从百分之三十八升到百分之七十六。翻了一倍。那它们干完的活儿也翻倍了吗？光看生成了多少内容，回答不了。我们得拆开看，一件事情从交代下去到真正做完，究竟要经过哪些步骤。

**画面**　用虚构房源示意“无匹配 → 有匹配 → 提醒”，与开发者收到新评论交叉剪辑。十二月用下方第 3 张数据卡收尾。画面固定显示“OpenAI 企业样本 · 按产品统计输出 token 占比”，给观众留出读分母的时间。

## 年度事件底表

优先把带“主镜”的事项做成完整镜头。其余用于字幕、转场或专题，不要求逐条念。日期按各来源原页，不把跨时区的本地见闻当发布日期。

| 时间 | 事件与证据 | 讲法与拍法 |
|---|---|---|
| 01 月 | [Anthropic 7 月回顾确认 Cowork 于 1 月推出](https://claude.com/resources/articles/how-people-are-using-claude-cowork) | 主镜。把过去的终端命令换成用户熟悉的文件夹。后续界面变化不冒充一月版本。 |
| 01-29 | [OpenClaw 项目作者介绍更名与聊天应用入口](https://openclaw.ai/blog/introducing-openclaw) | 主镜。用聊天软件发起请求，另一台机器执行。这天是介绍文章日期，项目更早已在开发。 |
| 02-02 | [Codex 桌面应用](https://openai.com/index/introducing-the-codex-app/)让多个任务在线程中推进 | 从“一人对话”切到“一个人看多个进度”。 |
| 02-11 | [OpenAI 工程复盘](https://openai.com/index/harness-engineering/)写出如何设计环境、反馈和文档 | 年度工程词在此预埋。文章回顾的项目开始于 2025 年。 |
| 02-18 | [Anthropic 对 Claude Code 的观察](https://www.anthropic.com/research/measuring-agent-autonomy)显示高分位单轮时长增长 | 作为反例，见下方数据卡。 |
| 03-06 | [新华社记录深圳线下部署活动](https://www3.xinhuanet.com/politics/20260310/7cef44b941354fca858b9e10ce9dd085/c.html)，[北京日报另有现场报道](https://www.ncsti.gov.cn/kjdt/kjrd/rgzn_kjrd/202603/t20260310_240398.html) | 主镜。区分活动日和报道日。 |
| 03-09、03-16 | [微软介绍 Copilot Cowork 研究预览](https://blogs.microsoft.com/blog/2026/03/09/introducing-the-first-frontier-suite-built-on-intelligence-trust/)，[NVIDIA 公布 NemoClaw](https://nvidianews.nvidia.com/news/nvidia-announces-nemoclaw) | 同月两条分支，一条进办公室，一条给开源助手增加运行约束。 |
| 04-08 | [Anthropic 公开 Managed Agents 的组件拆分](https://www.anthropic.com/research/managed-agents) | 主镜。分离会话日志、控制循环与沙箱，区分恢复任务和恢复所有进程。 |
| 04-24 | [DeepSeek V4-Pro 与 V4-Flash 接入 API](https://api-docs.deepseek.com/zh-cn/updates/) | 立下国内专题第一个日期，章节 04 再展开。 |
| 05-19 | [Google 介绍 Gemini Spark](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) | 主镜。背景运行和触发任务，公告写的是先向测试者开放及后续 Beta 计划。 |
| 06-02 | [OpenAI 的 Codex 用户分析](https://openai.com/index/codex-for-knowledge-work/) | 主镜。开发者仍是最大人群，知识工作者约占两成。 |
| 06-17 至 07-01 | [PUBG Ally Duo 限时测试](https://pubg.com/en/news/10179) | 预告游戏场景，仅说当次 PC 测试窗口。 |
| 07-28 | [MCP 发布新规范](https://blog.modelcontextprotocol.io/posts/2026-07-28/) | 协议核心去掉会话状态，业务进度仍可通过显式任务标识找回。 |
| 07-30、07-31 | [Spark 接入 Chrome](https://blog.google/innovation-and-ai/products/gemini-app/gemini-spark-updates-july-2026/)，[DeepSeek 的评测注明所用 Harness](https://api-docs.deepseek.com/zh-cn/updates/) | 一个告诉你能在哪里操作，一个提醒你比较模型要看测试环境。 |
| 08-07 | [Managed Agents 新增会话预算](https://claude.com/changelog/managed-agents-session-spend-limits) | 主镜。达到上限后暂停新的模型请求，不保证其他服务一并停止计费。 |
| 08-30 | [OpenClaw 2.0 团队回顾](https://openclaw.ai/blog/openclaw-2-accidentally) | 呼应三月，项目仍在简化安装和改善浏览器体验。 |
| 09-08、09-29 | [Meta Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)与 [OpenAI Dots](https://openai.com/index/introducing-dots/)公布 | 主镜。将熟悉的消息入口和后台跟进放在同一条时间线上。 |
| 10-22、10-31 | [Anthropic 宣布将 Agent Skills 捐给 AAIF](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)，[DeepSeek 研究原型提交](https://github.com/deepseek-ai/dsh-superagent-prototype/commit/8c32a9dc5d72c033816c6a8110b37f40cf94fba4) | 方法可以复用，事件可以唤醒工作。分别接第 02、04 章。 |
| 11-13、11-17 | [DeepSeek 开放应用 API](https://api-docs.deepseek.com/zh-cn/updates/)，[微软向 Frontier 客户推出 Autopilot](https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/) | 主镜。企业场景中追问“谁授权，谁负责”。 |
| 12-02、12-14 | [ChatGPT 发布记录](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)与 [Dots 更新说明](https://openai.com/index/introducing-dots/) | 两次扩展分开标。12 月 2 日先在支持地区向成年 Plus 用户开放，14 日原公告再更新地域范围。 |
| 12-11、12-14 | [GPT-6.3 Astra](https://help.openai.com/en/articles/9624314-model-release-notes)、[Skydive](https://openai.com/index/meet-skydive/)、[DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/zh-cn/updates/) | 前后两款是模型，中间是 Mac 上的交互功能。用来进入实测，不把三者当参赛名单。 |
| 12-15 | [OpenAI 发布企业使用观察](https://openai.com/index/enterprise-ai-in-2027/) | 年末数据卡，留作结尾观察。数据截至 11 月。 |

## 三张可直接画的数据卡

1. **一次运行能持续多久**　[Anthropic 2 月研究](https://www.anthropic.com/research/measuring-agent-autonomy)观察到，2025 年 10 月到 2026 年 1 月，交互式 Claude Code 单轮时长的第 99.9 百分位从不足 25 分钟到超过 45 分钟。图上用两个开口刻度，保留“不足、超过”。同一篇研究里，单轮中位数约为 45 秒。并列“45 秒”和“超过 45 分钟”，先让观众猜，再揭示分位数。
2. **谁在用**　[OpenAI 6 月数据](https://openai.com/index/codex-for-knowledge-work/)披露 Codex 周活跃用户超过 500 万，知识工作者约占用户的 20%。两行分别列出，避免把不同统计口径直接相乘，更不能据此估算全行业用户。
3. **企业里的用量发生了什么**　[OpenAI 12 月 15 日分析](https://openai.com/index/enterprise-ai-in-2027/)把 Codex、ChatGPT Work、Dots 归到 Agent 产品，按企业输出 token 统计，该类产品占比半年间从 38% 到 76%。标清“按产品分类，OpenAI 企业样本”。一次长任务可能产生很多 token，不能换算成完成工作量、员工人数或节省工时。画两个端点，缺少的月份不补趋势线。
