# 从你关心的问题开始读

我希望把这些项目用于 Agent 应用、研发工具和游戏研发工具方向的交流。可以先看作品，再挑一段当时的选择与后续结果；每个入口都能继续读到具体项目。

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
| Agent 应用开发 | [Learning Radar](projects/learning-radar.md) + [Arturia](projects/arturia.md)：从具体需求到持续任务、资料、记忆和实际使用 |
| 多 Agent 与研发工具 | [MultiAgent](multiagent.md) + [Dot](workflow.md)：程序里的调度机制，以及真实项目中反复遇到的协作问题 |
| AI 游戏研发工具 | [Unity](projects/unity.md) + [《灰脊》](projects/spatial-ui.md#grayridge)：正常操作、引擎环境、视觉反馈和制作取舍 |
| Agent 评测 | [协作经验](records.md) + [实验结果](evaluation.md)：历史反馈如何改编成题，题目又能说明什么 |

## 我与 AI 各自做了什么

我发起项目、选择参考与目标、提供资料、亲自使用候选，并决定继续、重做、暂停或采用。具体方案在交流中形成，有的由我提出，有的由 Agent 提出后我采纳或调整。项目正文按实际经过保留这些区别。

AI 承担了大量代码实现、资产制作、资料分析、测试与审查。Dot 的 Agent、模型、调度和工具由平台提供；独立编码调度器则是另一个与 AI 协作开发的项目。讨论实现时，可以从我提出的需求、当时的取舍和相应代码继续展开。

## 适合接着讨论的问题

- 一个已经做完并发布的助手，为什么逐渐不再想打开？下一版应该改推荐内容、交互方式，还是最初的目标？
- 工作约定已经写下，Agent 仍会漏接。哪些要求适合进入调度机制，哪些仍需要人的取舍？
- 参考临摹能建立共同标准，怎样知道它有没有帮助下一次原创，而不仅是把上一段动作搬过去？
- 从一次纠正提炼出的规则，在什么新任务里会失效？该怎样选题检验？

[返回首页](../README.md) · [原话、复述与实验题的区别](records.md#reading)
