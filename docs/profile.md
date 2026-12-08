# 从你关心的问题开始读

我希望把这些项目用于 Agent 应用、研发工具和游戏研发工具方向的交流。可以先看作品，再挑一段当时的选择与后续结果；每个入口都能继续读到具体项目。

<a id="coding-agent"></a>
## Coding Agent｜游戏引擎、Blender 与 Web

我在 Unity、Blender 和 Web 项目中，持续探索 Coding Agent 在专业开发环境中的能力边界：它怎样理解任务、使用工具、验证产物，又怎样根据失败与反馈继续修改。围绕这些项目，我与 Agent 逐步接通工具、组织多路执行，把经验整理进 Skills 和知识库，并反复调整上下文交接与长任务的验证方式。下面按这些方向连接到具体实现和开发记录。

| 关注方向 | 已有工作 | 阅读入口 |
| --- | --- | --- |
| **跨场景能力** | 在 Unity 中推进动作、渲染与天气，在 Blender 中制作地图和空间，在 Web 中开发交互终端与个人助手。各项目都保留了实际产物，以及视觉、交互和原创迁移遇到的限制。 | [Unity 成果与发展](projects/unity.md) · [Blender 地图](projects/unity-map.md) · [Web UI 与动效](projects/spatial-ui.md) · [Learning Radar](projects/learning-radar.md) |
| **工具接口** | 在现成 Unity MCP 之上使用编辑器入口、天气控制、取图与恢复脚本，核对调用后的工程状态；另与 AI 协作开发 Python 调度器，将任务工作区、执行报告、独立审查和补丁接入连起来。 | [Unity 接入过程](projects/unity-history.md) · [当前运行方式](unity-run.md#runtime) · [调度器结构与源码](dispatcher.md) |
| **Skills 与经验复用** | Arturia 将分包分析的角色资料整理为主 Skill 与对话样例，后续管线针对长输出截断调整生成方式。Unity 则积累带来源、适用条件和失败记录的渲染知识，供下一轮制作读取与回写。 | [角色 Skill 的生成与修订](multiagent.md#api) · [主 Skill 的实际应用](multiagent.md#arturia-dispatch) · [渲染经验怎样复用](workflow.md#memory) |
| **上下文管理** | 分开保存长期约定、研究知识与当前任务状态，交接时带上基线、候选、未决问题和后继任务；独立调度器实现同模型续接、换模型交接与持久状态。 | [一次交接包含什么](unity-run.md#handoff) · [知识与状态的分工](workflow.md#memory) · [会话与持久状态](dispatcher.md) |
| **长程任务执行与评测** | 在给定目标后，渲染与两路地图可以自行选择后继、跨一天接续；按运行、视觉效果、恢复与可继续编辑分别验收。独立调度器另有会话续接、心跳中断、超时和审后修改等受控测试。 | [一天的协作实录](unity-run.md#day-run) · [任务状态](unity-run.md#task-states) · [独立测试与故障复现](dispatcher.md#review-failure) |
| **轨迹、反馈与后训练关联** | 从历史任务、个人反馈和 Agent 失败中提取协作规则，形成冻结指引、评测题、答卷与评分；保留没有检出提升的题目及两版共同失败的情境。 | [从经历到规则](records.md) · [两阶段评测](evaluation.md) · [评分数据](../evaluation/scoring-data.json) · [离线重放](../evaluation/replay.py) |

这些工作与后训练相接的部分，是**真实任务怎样变成可用的反馈与评测材料**。Trajectory 保留任务背景、工具与产物、人的取舍、失败及后续结果；我已与 AI 将其中部分经历整理成有适用条件的规则，冻结提示版本，再用留出题和开放题检查回答的变化。这为继续做任务构造、失败样本筛选和反馈标准设计提供了起点。当前已完成的对照实验检验的是协作指引，SFT／RL 权重训练尚未纳入项目。

## 如果想了解我怎样做项目

| 你想了解什么 | 从哪里读 | 其中发生了什么 |
| --- | --- | --- |
| 怎样处理模糊的视觉目标 | [UI：从动态临摹到原创筛选](projects/spatial-ui.md#copy-before-original) | 早期原型不理想，先缩小题目、统一比较方式；进入原创后又改变看片顺序，保留落选方向。 |
| 怎样检验实际体验 | [Unity：真实输入](projects/unity.md#real-input) | 自动探针通过，实际按键却失败，团队重新检查了验证条件。 |
| 怎样在产品目标之间取舍 | [Arturia：声音选择](projects/arturia.md#voice-choice) · [地图透明度](projects/spatial-ui.md#opacity-and-readability) | 声音更干净与角色更像、透过 UI 看地形与读清数据，都需要看过或听过候选后选择。 |
| 怎样组织长期协作 | [Dot：审图与接续的原始片段](workflow-cases.md) | 我提出分工，追问实际执行；Agent 回查并提出修订，我也调整过严的做法。后续仍有失败。 |
| 怎样把需要做成工具 | [MultiAgent：需求与实际分包](projects/multiagent.md#tool-requirements) · [工具结构](dispatcher.md) | 与 AI 协作开发调度器，先在隔离项目验证，再进入 Arturia 的资料工作。 |
| 怎样处理交付后的新问题 | [Learning Radar：周报送达以后](projects/learning-radar.md#after-delivery) | 应用完成公开交付，实际阅读却减少；后续要重新判断推荐是否值得持续使用。 |
| 怎样检验从经历中提炼的经验 | [两阶段评测](evaluation.md) | 比较冻结的指引版本，保留满分但没有差异的题目，以及开放题的局部变化和共同失败。 |

## 按关注方向继续

| 方向 | 建议搭配阅读 |
| --- | --- |
| Coding Agent：游戏引擎、Blender 与 Web | [按能力方向进入](#coding-agent)：工具接口、Skills、上下文管理、长程执行与评测，以及轨迹和反馈材料 |
| Agent 应用开发 | [Learning Radar](projects/learning-radar.md) + [Arturia](projects/arturia.md)：从具体需求到持续任务、资料、记忆和实际使用 |
| 多 Agent 与研发工具 | [MultiAgent](multiagent.md) + [Dot](workflow.md)：程序里的调度机制，以及真实项目中反复遇到的协作问题 |
| AI 游戏研发工具 | [Unity](projects/unity.md) + [《灰脊》](projects/spatial-ui.md#grayridge)：正常操作、引擎环境、视觉反馈和制作取舍 |
| Agent 评测 | [协作经验](records.md) + [实验结果](evaluation.md)：历史反馈如何改编成题，题目又能说明什么 |

## 我与 AI 各自做了什么

我发起项目、选择参考与目标、提供资料、亲自使用候选，并决定继续、重做、暂停或采用。具体方案在交流中形成，有的由我提出，有的由 Agent 提出后我采纳或调整。项目正文按实际经过保留这些区别。

AI 承担了大量代码实现、资产制作、资料分析、测试与审查。Dot 的 Agent、模型、调度和工具由平台提供；独立编码调度器则是另一个与 AI 协作开发的项目。讨论实现时，可以从我提出的需求、当时的取舍和相应代码继续展开。

## 适合接着讨论的问题

- 同一项长期制作跨越本机引擎、云端建模和不同会话时，哪些上下文必须保留，哪些结果要在真实工程里重新验证？
- 怎样把开发中的任务、工具行为和视觉反馈整理成可复现、可比较的评测材料，继续用于改进 Agent？
- 一个已经做完并发布的助手，为什么逐渐不再想打开？下一版应该改推荐内容、交互方式，还是最初的目标？
- 工作约定已经写下，Agent 仍会漏接。哪些要求适合进入调度机制，哪些仍需要人的取舍？
- 参考临摹能建立共同标准，怎样知道它有没有帮助下一次原创，而不仅是把上一段动作搬过去？
- 从一次纠正提炼出的规则，在什么新任务里会失效？该怎样选题检验？

[返回首页](../README.md) · [原话、复述与实验题的区别](records.md#reading)
