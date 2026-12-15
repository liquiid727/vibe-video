# 2026 Agent 技术年度回顾与 2027 展望

> 初稿定位：视频选题与脚本骨架。后续补充 Story、A-roll 口播、B-roll 画面和数据来源。

## 一、开场：Agent 正在从工具变成工作伙伴

2026 年，Agent 的变化可以概括为三件事：更接近普通用户，更接近真实工作，更接近持续存在的伙伴。

### 三个阶段

1. **1—3 月：从开发者走向普通用户**  
   OpenClaw、Cowork 等产品让 Agent 开始处理文件、整理信息和完成日常事务。Agent 不再只服务于写代码的人。
2. **4—8 月：运行基础设施逐渐成熟**  
   模型推理、执行环境、工具调用、任务状态、企业权限等能力被拆分为可复用的系统组件。
3. **9—12 月：产品开始持续存在**  
   Dots、DSH、长期记忆与实时语音技术，开始解决 Agent 缺少主动性、持续性和长期关系的问题。

![Agent 演进阶段](assets/agent-evolution-stages.png)

## 二、2026 年十大技术关键词

建议片头以快速闪现的方式呈现，关键词暂定如下：

**Agent Harness · Context Engineering · Computer Use · MCP · Memory · Multi-agent · Voice Agent · Agent Identity · Long-running Agent · Evals**

其中，**Harness Engineering** 是本年度最重要的工程关键词。它关注如何让 Agent 稳定地规划、执行、验证、恢复，并在权限和成本约束下持续完成任务。

## 三、全球科技巨头在做什么

本段采用“公司—产品—能力—趋势”的四拍结构，避免堆砌新闻。重点观察以下方向：

- 把模型、工具、环境和状态组合成可复用平台
- 让 Agent 能操作浏览器、桌面、代码仓库和企业系统
- 通过记忆、身份与事件机制建立长期关系
- 用评测、观测、权限和人工确认控制风险

国内市场的主要热点集中在 DeepSeek 相关产品与 **DS（DeepSeek 系列）** 生态，后续可围绕 DSH、Router、Worker、事件驱动和常驻机制展开。

## 四、Agent 到底是什么

从软件工程角度看，LLM 只是推理与生成组件。Agent 能够利用 LLM 做决策、调用工具、感知结果，并在环境中连续行动。

```text
Agent = Model + Context + Tools + Agent Loop + Environment + Guardrails
```

一句话解释：**LLM 负责“会说”，Agent 负责“把事情做完”。**

## 五、从基础应用到完整技术栈

### 5.1 基础 Agent 应用架构

不同架构适合不同业务场景，并不存在单一的“后者更好”。从问答、知识检索到工具调用、工作流和自治执行，系统的状态管理与验证能力逐步增强。

### 5.2 Agent 技术栈地图

![Agent 技术栈地图](assets/agent-technology-stack.png)

从底向上可以分为：

1. **Infrastructure**：数据库、队列、云、存储
2. **Model Layer**：LLM、VLM、音频模型、Embedding
3. **Execution Environment**：Sandbox、Browser、Computer Use
4. **Tools & Protocols**：MCP、A2A、API、CLI、Skills
5. **Memory & Knowledge**：Memory、RAG、Knowledge Graph
6. **Context Engineering**：上下文选择、压缩、Prompt
7. **Agent Harness**：Agent Loop、Planning、Recovery、Verification
8. **Super-agent Layer**：Router、Workers、Events、Scheduler
9. **Business Layer**：Business Skills、SOP、Domain Knowledge
10. **Application Layer**：Web、Voice、IM、Avatar、Game

贯穿所有层的是治理系统，包括 **Security、Observability、Evals、Cost、Permissions**。

## 六、2026 标杆产品与应用案例

### OpenAI Dots：常驻个人 Agent

产品状态与发布时间需要在成片前再次核验。本段聚焦“常驻个人 Agent”的产品形态，以及它如何管理上下文、任务和主动性。

### 米哈游《星布谷地》：AI NPC 与游戏社交

关注角色人格、长期记忆、世界状态和玩家关系，展示 Agent 如何从对话角色变成游戏世界的一部分。

### PUBG Ally：AI 不只是陪聊，也能陪玩

根据 NVIDIA 与 KRAFTON 的公开访谈，PUBG Ally 将语音输入、游戏状态、端侧模型、行为树和结构化记忆结合起来。约 20 亿参数的端侧语言模型说明，在实时场景中，小模型、领域知识、确定性控制与专用 Harness 的组合同样具有产品价值。

## 七、国内标杆产品研究清单

后续按“架构—产品体验—商业模式—可借鉴点”制作十段短研究：

1. DeepSeek DSH：源码、Router、Worker、事件驱动、常驻机制
2. Manus 2.0 / Cue：通用 Agent、Harness、Agent Identity、全球商业化
3. 《星布谷地》：AI NPC、人格、角色记忆、虚拟世界
4. Talkie / PolyBuzz：陪伴、全球市场、留存、实时交互
5. Accio Work：外贸电商、供应链、采购、数字业务团队
6. WorkBuddy：Computer Use、Skills、企业上下文
7. 蚂蚁阿福：多模态、医疗服务连接、长期健康管理
8. Sobot：实时语音、多语言、企业客服流程
9. 南钢 × 华为：工业模型、实时数据、任务决策
10. Flender × Atos：工程知识库、图纸理解、工业品选型

## 八、模型评测：许愿式生产力测试

2026 年底，ChatGPT 6.3 Astra、DeepSeek Flash-1215 等新版本发布，也出现了 SkyDrive 等视频案例。本段不做泛泛跑分，而是进入真实工作场景，用“我想要……”作为输入，观察模型能否把愿望转化为可交付成果。

### 六个挑战题

1. **孩子教育**：制作交互式 PPT 或益智小游戏，让学习更简单
2. **论文研究**：阅读论文、标注重点，并生成结构图谱
3. **年度汇总**：从零制作年度总结 PPT
4. **账单分析**：归类账单、识别异常并给出建议
5. **家居装修**：制作可调整家具、配色和布局的 3D 方案，并生成配件清单
6. **电商内容**：根据选品信息制作种草视频脚本、分镜和草图

### 评测维度

- 结果是否可直接使用
- 是否能调用合适的工具
- 是否能处理文件、图片和表格
- 是否会主动验证、修正和解释限制
- 视觉完成度与传播冲击力
- 成本、速度与稳定性

## 九、视频制作方式

### Story 结构

**热点切入 → 年度三阶段 → 技术栈解释 → 产品案例 → 六项挑战 → 2027 展望**。

### A-roll 与 B-roll

- A-roll：主持人口播，负责观点、转场和结论
- B-roll：产品界面、架构图、模型操作录屏、生成结果、数据流动画
- 案例段落之间使用短促闪烁式过渡，控制节奏，避免每个案例展开过深

### Make 美学参考

整体采用明亮、克制、科技感的版式。大字号标题、分层卡片、浅色背景与青绿色强调色为主。两张参考图作为版式和信息层级参考，后续可继续补充产品截图与案例图片。

## 十、2027 展望

1. Agent 将从单次任务走向长期任务与持续协作
2. Harness、评测和治理会成为产品竞争力的一部分
3. 小模型、端侧模型与专用 Agent 将覆盖更多实时场景
4. 企业 Agent 会从“能调用工具”走向“懂业务流程”
5. 多 Agent 协作需要更清晰的身份、状态、权限和成本机制
6. 生产力评测会从模型分数转向真实任务完成率

> **结尾观点**：2026 年解决了 Agent 如何行动的问题。2027 年要解决的是，Agent 如何长期、可靠、有边界地与人一起工作。

## 待补充清单

- [ ] 核验所有产品名称、版本、发布时间和引用来源
- [ ] 补充 2026 十大关键词的视觉页
- [ ] 补充全球巨头与国内产品对比页
- [ ] 为六个挑战题设计统一测试数据和评分表
- [ ] 录制模型实测与 SkyDrive、DeepSeek Flash-1215 相关素材
- [ ] 完成 Storyboard、A-roll 台词和 B-roll 清单
