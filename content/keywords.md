# 02　十个技术词，分别解决了什么问题？

[全片策划](../flow.md) · 04:00–07:00 · 口播约三分钟

这份名单服务于本片的年度判断。飞书原表没有随初稿导出，暂用下列编辑选题，保留资料来源和替换余地。2026 表示这些词在本片观察中的重要性，发明日期另算。

## 可试读口播

### 04:00–04:42　它怎么动手？

> 【佯装松口气 · 先让观众看见两封邮件】做年度回顾，我最怕把十个英文名词往屏幕上一搁。你们负责截图，我负责练口语。咱们换个办法，就看刚才那个收件箱。
>
> 我想每天早上收一份外文邮件简报。助手先得知道，邮箱里有哪些工具能用，查邮件要填什么。MCP 能帮它弄清这些。至于标题怎么翻，日期怎么标，哪几句保留原文，把做法和模板装在一起，就是一个 Skill。
>
> 碰上老系统，连接口都没有，怎么办？它只能跟我一样，看屏幕、找按钮、点一下，再看看点对没有。这叫 Computer Use。区别是我还会顺手开个视频。

### 04:42–05:25　它怎么接着干？

> 【放慢 · 用手依次指向原信、更正和进度】周一晚上，第一封信写着周二十点开会。半夜又来一封，改到周四。好，现在我问你，早上的简报该写哪天？
>
> 把原信和更正一起拿给模型看，这叫上下文工程。我说过“简报里别放客套话”，换个会话还记得，那是长期记忆。至于昨晚读到了第几封，记在这一次的任务进度里。
>
> 新邮件到了，系统能把等这封信的任务找回来，接着做。没消息，就先歇着。这就是我说的**持续运行的 Agent**。咱们请它值班，没让它通宵背邮件。

### 05:25–06:07　它能做多大的事？

> 【提速 · 念到第三个文件名时摊手】假如邮箱里还有三份附件，一份英文合同、两张报价单，几位助手可以分头翻译、核价，再一起对日期。这叫 Multi-Agent。要是让三个助手一起给简报拟标题呢？“终稿”“终稿改”“这回真是终稿”。得，咱们又回到一月份了。
>
> 陌生附件先在隔离环境里打开，这块地方叫 Sandbox。谁能看合同，谁能发邮件，权限记在哪个账号上？这就牵涉 Agent Identity，智能体身份。查资料的助手，没必要顺便替我把合同签了。

### 06:07–07:00　为什么我把年度工程词留给 Harness Engineering？

> 【模仿客服的礼貌语气 · 随后恢复本音】“您好，已为您妥善处理。”听着特踏实。来，简报打开。
>
> 假如写的还是周二，那我周二十点过去，整间会议室，只有我一个人时间观念特别强。我们把这种有明确答案的例子攒起来，一道道检查，叫 Evals，任务评测。
>
> 【认真一点 · 落在“谁来查”】今年我选的工程关键词是 **Harness Engineering**。就拿这封信来说，谁把更正找来？谁拦住没授权的发送？谁来查最后写的是星期几？把这些环节搭好，出了错能查到哪一步，再改，再测。这就是我想讲的工程功夫。
>
> 同一封信，你从哪儿交代任务？谁帮你盯后续？发错了找谁？带着这三个问题，去看看六家大公司今年交的答卷。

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
