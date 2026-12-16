# 00–01　从一条长队看 2026 年的 Agent

[全片策划](../flow.md) · 正片 00:00–04:00 · 取材截至 2026 年 12 月 16 日

## 00　开篇试读 · 00:00–01:00

> 【像聊一条趣闻 · “排什么呢”后停半拍】今年三月，深圳腾讯大厦门口，好多人在排队。排什么呢？请工程师帮忙装一只“龙虾”，OpenClaw。你看，为了省点时间，咱们先去**排了个队**。
>
> 【往回倒带 · 语速稍快】倒回 2022、2023 年，咱们还在围观 AI 写诗、画画。到了 2024 年，写代码有了个搭档。2025 年，Claude Code、Codex 出来了，活儿交给它，咱们可以先去泡杯咖啡。
>
> 【端起杯子 · 说完“明天”再看镜头】到了 2026 年，咖啡喝完了，电脑也合上了。要是**明天**来封邮件，说周二的会改期了，今天答应帮我盯着的 AI，它还管吗？
>
> 这一年，我想弄明白两件事。一个 Agent 怎么才能一直管这件事？我们又怎么知道，它真的管好了？先从一月份说起。

**导演笔记**　开头只放当日可核对的现场信息。没有获准使用的现场素材时，用“深圳 · 3 月 6 日”、腾讯大厦地名、报道标题和原文出处做版面，避免用虚构人群冒充新闻影像。长队是悬念，接着退回 2022，片名出现后才进入 2026 年内的正序。现场见[新华社 3 月 10 日报道](https://www3.xinhuanet.com/politics/20260310/7cef44b941354fca858b9e10ce9dd085/c.html)。

![供片头拆分重绘的五段时间线](../assets/agent-timeline-2022-2027.png)

**画面中的年份表示本片选择的观察重心。** 2022–2023 生成内容，2024 辅助与工具调用，2025 规划和执行任务，2026 持续运行。最后的 2027 先留空，用虚线标出“预测”，到片尾再填。片头可引用 [2022 年 ChatGPT](https://openai.com/index/chatgpt/)、[2024 年 Computer Use 公测](https://www.anthropic.com/news/3-5-models-and-computer-use)、[2024 年 MCP 发布](https://www.anthropic.com/news/model-context-protocol)、[2025 年 Claude Code 研究预览](https://www.anthropic.com/news/claude-3-7-sonnet)与 [Codex 云端研究预览](https://openai.com/index/introducing-codex/)。注意图中 MCP 放在 2025 年，讲的是采用背景。可参照 [2024 年工作流与 Agent 的区分](https://www.anthropic.com/research/building-effective-agents)及 [2025 年跨会话任务的实验](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)。

## 01　全年主叙事 · 01:00–04:00

### 01:00–01:55　1—3 月，普通人从哪里接触到 Agent？

> 【轻快 · 像打开自己的下载目录】来，看三个文件名。“终稿”“终稿改”“终稿改完打死也不改”。要是旁边还有个“新建文件夹”，恭喜，咱们用的是同一套管理办法。
>
> 一月，Anthropic 推出了 Cowork。之前已经有人拿写代码的工具整理文件、给表格写公式了。现在，选个文件夹，说说想怎么收拾，就能回到原处看结果。OpenClaw 又把入口放到了聊天软件里，发条消息，另一头有台机器接活。
>
> 二月，Codex 的桌面应用让你同时看好几项任务的进度。三月，镜头回到深圳这条队伍。轮到我，我得先问两句。它能翻我哪些文件？还有，它半夜干活，**谁付加班费**？

**画面**　先给文件夹前后，再给聊天消息与执行环境的并置，最后回到三月现场。用[新华社后续走访](https://app.xinhuanet.com/news/article.html?articleId=202604036f6bd6a5cd354b3695e2fda69e34f761)提示试用成本。一次排队说明关注度，不代表全国渗透率。

### 01:55–02:56　4—8 月，为什么一家家都在做运行环境？

> 【忽然收住 · 黑屏一拍】再想象一下。文件整理了半小时，进度一大半，啪，机器挂了。你现在还关心它用了多大的模型吗？我只想知道，还得从头来吗？
>
> 四月，Anthropic 写了篇文章，讲他们做 Managed Agents 时怎么处理这件事。原先干活的环境、指挥下一步的程序、工作记录，全放一块儿。后来拆开了。程序断了，接班的先翻记录，至少知道上一班干到了哪儿。至于文件存没存上，还得回去查。
>
> 五月，Google 用学校通知演示了后台跟进。六月，OpenAI 说，Codex 用户里大约两成是知识工作者。七月，连接工具的 MCP 协议出了新规范。连接可以断，业务进度得另找地方记。八月，Anthropic 给托管服务加了预算上限。总算有个地方能说，花到这儿，先停一下。

**画面**　用一个断点演示“记录仍在”，明确标注架构示意。切 Google 的官方例子和 Codex 人群比例。最后停在预算上限提示，给两秒看清楚。口播中的三段按侧重点划分，五月已有常驻产品尝试。

### 02:56–04:00　9—12 月，产品开始争夺两次对话之间的时间

> 【留一点期待 · 画面等一秒再出现新消息】九月，Meta 介绍了 Muse，OpenAI 公布了 Dots。假如我想租房，预算有限，还带条狗。今天没合适的，明天才挂出来一套。最理想的体验是什么？今天它一句话也别说，明天赶紧叫我。
>
> 十月底，DeepSeek 团队公开了一个研究原型，等的是开发者下一条评论。十一月，微软把问题带进办公室。一个助手能隔天回来继续干，谁给它开的权限？出了岔子，找谁？
>
> 【读数字放慢 · 让观众先猜，再质疑】十二月，OpenAI 公布了一组企业数据。半年里，Agent 类产品生成的内容，按输出 token 算，占比从百分之三十八升到七十六。占比翻倍。那，干完的活儿也翻倍了吗？这组数可答不上来。就拿开头那封邮件说，我让它盯一次改期，怎么才算干完？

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
