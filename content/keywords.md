# 02　十个技术词，分别解决了什么问题？

[全片策划](../flow.md) · 04:00–07:00 · 口播约三分钟

这份名单服务于本片的年度判断。飞书原表没有随初稿导出，暂用下列编辑选题，保留资料来源和替换余地。2026 表示这些词在本片观察中的重要性，发明日期另算。

## 可试读口播

### 04:00–04:42　它怎么动手？

> 假如我想把今天收到的几封外文邮件整理成一份简报，怎么让它动手呢？
>
> 我们拆成三件事。邮箱有现成接口，怎么让不同的助手找到这个工具，读懂要传什么参数？这就是 MCP 帮忙解决的事。拿到邮件以后，哪些该翻译，哪些要保留原文，引用怎么写？把这套做法和模板打包，就成了一个 Skill。
>
> 可有些工作只在老软件里能做，连个接口也没有。那就得看屏幕、点按钮，再看下一屏发生了什么。这就是 Computer Use。你看，接上工具、懂得做法、操作界面，已经是三件不同的事。

### 04:42–05:25　它怎么接着干？

> 第二天，邮件又来了。昨天你提过，重复通知不用再抄一遍。它还记不记得？
>
> 上下文工程，管的是这一次要拿哪些材料给模型看。长期记忆，管的是换个会话，有哪些偏好值得留下来。至于昨天已经读到了第几封，那是任务进度。三件事混在一起，很容易把旧邮件发两遍。
>
> 再往前走一步，新邮件到了，系统能找到对应的任务，把它叫醒，读完后再安静地等。这就是我们今天所说的 Persistent Agent。没有新事件的时候，系统可以先等着，省下反复调用模型的开销。

### 05:25–06:07　它能做多大的事？

> 现在把收件箱换成我们这期节目的资料库。有人查海外发布，有人读国内源码，有人回看产品演示。几路独立搜集，最后互相对日期，这种工作适合 Multi-Agent。可要是三个人同时改一句标题，光是合并意见就够忙了。
>
> 再把它放进一家公司。打开陌生附件，最好有一块隔离出来的地方，叫 Sandbox。谁允许它读取这个项目？操作记到谁名下？停用后还能不能接着读？这些问题，落在 Agent Identity 和访问管理上。

### 06:07–07:00　为什么我把年度工程词留给 Harness Engineering？

> 到这儿，还剩最后一个问题。助手说，“都整理好了。”这句话值几分？
>
> 我会偷偷在测试材料里放一封更正邮件。旧通知写周二开会，新通知改到周四。打开简报，如果还是周二，前面跑了多少步都没用。像这样，事先准备一批能判断对错的任务，检查最后的结果，就叫 Evals。
>
> 那谁把这些步骤连起来？给它工具，准备环境，记住进度，发现结果对不上就让它再查一次，到达边界就请人决定。设计和反复改进这套工作方式，就是我今年选的工程关键词，Harness Engineering。
>
> 把这些词带回发布会，你会发现，几家公司虽然都说在做 Agent，真正投入的地方还挺不一样。

## 编导用的技术底表

| 关键词 | 为什么在这一年讲 | 屏幕上用什么解释 | 容易混淆的边界 |
|---|---|---|---|
| 01 · MCP 工具连接协议 | [7 月新规范](https://blog.modelcontextprotocol.io/posts/2026-07-28/)把协议核心改为无状态，适合讨论服务怎么复用。 | 同一工具接入两个客户端，放大工具名和输入项。 | 协议能描述、调用工具，不能替用户决定业务规则或自动授予权限。 |
| 02 · Agent Skills 可复用做法 | [2025 年底公开标准、2026 年 10 月捐给 AAIF](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)。 | 打开[技能目录](https://agentskills.io/home)，分别点亮操作说明、脚本、参考模板。 | 文件夹里的经验和实际执行工具分开标。 |
| 03 · Computer Use 电脑操作 | [Skydive](https://openai.com/index/meet-skydive/)与 [DeepSeek 指南](https://api-docs.deepseek.com/zh-cn/guides/computer_use/)让人看到语音、视觉、动作如何结合。 | 软件界面改版，按钮换位置，观察助手是否先读变化。 | 能读截图和能操作桌面需要分别验证。 |
| 04 · Context Engineering 上下文工程 | [上下文压缩和笔记](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)在跨多个步骤时尤其重要。 | 50 封邮件压成“原通知、更正、来源”三项，保留返回原件的路径。 | 压缩可能漏掉否定句，摘要需要可回查。 |
| 05 · Memory 长期记忆 | [跨会话记忆存储](https://platform.claude.com/docs/en/managed-agents/memory)把偏好延续到后续任务。 | 旧偏好被用户明确修改，再开新会话。 | 短期上下文、跨会话偏好、外部知识库、当前任务进度各自标名。 |
| 06 · Persistent Agent 持续运行 | [Spark 的触发条件](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/)与 [Dots 的主动跟进](https://openai.com/index/introducing-dots/)给出产品例子。 | 等待期间钟在走、推理线静止，收到新信息后再调度。 | 这是本片对产品行为的归纳。仅靠一次长推理无法说明系统能跨天接续。 |
| 07 · Multi-Agent 多智能体协作 | [Anthropic 的并行检索实践](https://www.anthropic.com/research/multi-agent-research-system)解释何时适合分头查证。 | 以这期片的三路研究为例，三条资料线汇入同一张事实表。 | 并发也有重复检索、协调、成本和冲突。用三个窗口不足以证明有协作。 |
| 08 · Sandbox 隔离执行环境 | [Managed Agents](https://www.anthropic.com/research/managed-agents)把执行现场从持久记录里拆出来。 | 隔离区中编辑测试文件，原件放在边界外。 | 隔离范围依配置而定。不能声称沙箱能消除所有风险。 |
| 09 · Agent Identity 智能体身份 | [Microsoft Ignite 产品说明](https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/)给 Autopilot 配负责人和 Agent ID。 | 并排显示身份、允许操作、负责人。 | 身份回答“谁”，授权回答“能做什么”。 |
| 10 · Evals 任务评测 | [1 月 9 日的评测实践](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)把执行记录和环境最终状态分开检查。 | 左侧写“完成”，右侧用修订后的真实日期检查。 | 流畅的说明、工具调用次数和任务成功率是不同指标。 |

**年度工程关键词另作收束。** Harness Engineering 是本片解释上述能力怎么组织、怎么验证的总题。可用 [OpenAI 2 月 11 日工程文章](https://openai.com/index/harness-engineering/)作起点，再给[跨会话开发实践](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)作前史。对照[托管架构](https://www.anthropic.com/research/managed-agents)解释术语范围。具体实现中 Harness 可以特指控制模型和工具的循环，本片讲工程工作时也涵盖为它设计的环境、反馈和验收。

**词表取舍**　初稿的 Voice Agent 进入第 06 章实时交互案例，Long-running Agent 作为第 05 章与持续运行的对照。这里补入 Skills 和 Sandbox，解决“操作规程放哪儿”和“在哪儿执行”两个实际问题。
