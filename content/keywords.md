# 02　十个技术词，分别解决了什么问题？

[全片策划](../flow.md) · 04:00–07:00 · 快报约 90 秒，时间码沿用原剪辑预算

这份名单服务于本片的年度判断。飞书原表没有随初稿导出，暂用下列编辑选题，保留资料来源和替换余地。2026 表示这些词在本片观察中的重要性，发明日期另算。

## 十个关键词速览

### 04:00–07:00　技术名词快报

> 【新闻播报 · 每条约八秒，英文全称上屏】第一，**MCP，模型上下文协议**。它统一了 AI 应用连接外部工具和数据源的方式。
>
> 第二，**智能体技能**。把一类任务的操作说明、脚本和模板打包，供智能体重复使用。
>
> 第三，**电脑操作**。智能体识别屏幕内容，通过点击、输入和滚动来操作软件。
>
> 第四，**上下文工程**。系统在每一步筛选和组织信息，让模型获得当前任务需要的指令、资料和操作记录。
>
> 第五，**长期记忆**。系统保存用户偏好和历史信息，供智能体在以后的对话中调用。
>
> 第六，**持续运行的智能体**。它能保存任务进度，等到指定时间或事件发生时，继续执行任务。
>
> 第七，**多智能体协作**。多个智能体分工处理同一项任务，交换信息，汇总结果。
>
> 第八，**沙箱**。这是一个隔离的运行环境，可以限制程序访问文件、网络和其他系统资源。
>
> 第九，**智能体身份**。系统为智能体分配独立标识，用于管理访问权限、追踪操作记录。
>
> 第十，**任务评测**。用一组测试任务和明确的评分标准，检验智能体完成工作的质量和稳定性。

**剪辑**　序号、中英文名称和一句释义同时出现。每条结束直接切换。Harness Engineering 留在编导底表，快报到第十条结束。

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
