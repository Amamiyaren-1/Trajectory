# Trajectory

**我在多个项目中实践多 Agent 协作开发，并基于 Dot 持续迭代任务编排、共享知识库与独立审查流程。**

Trajectory 保存这五条项目线的开发轨迹。我把当时的任务、工件和取舍放回各自的版本，挑出能迁移的做法，再用本项目冻结的题目检验它们。

**5 条项目线**　·　**79 个 Codex / ChatGPT 主会话，563 轮协作**　·　**30 组 Dot 代表性工程干预**

[Dot 开发实践](#dot) · [MultiAgent 的真实应用](#multiagent) · [五个项目的发展史](#projects) · [经验与评测](#learning) · **[按关注方向阅读](docs/profile.md)**

**[Coding Agent：游戏引擎、Blender 与 Web](docs/profile.md#coding-agent)** · 工具接口、Skills、上下文管理、长程任务评测，以及开发轨迹与反馈的积累。

<table>
  <tr>
    <td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV11PCgzYEme/"><img src="docs/grayridge-loading.jpg" width="100%" alt="《灰脊》实机演示：点击货舱后，青色读盘和橙色点阵字刚在山景前亮起"></a><br><strong>《灰脊》配送终端</strong><br><a href="https://www.bilibili.com/video/BV11PCgzYEme/">实机演示</a> · <a href="https://github.com/Amamiyaren-1/DeathStranding-ui-study">GitHub</a></td>
    <td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1fcJS6WE8y/"><img src="docs/learning-radar-home.jpg" width="100%" alt="Learning Radar 入场后的主界面：中央是三维档案架，右侧可翻选并打开档案"></a><br><strong>Learning Radar</strong><br><a href="https://www.bilibili.com/video/BV1fcJS6WE8y/">产品演示</a> · <a href="https://github.com/Amamiyaren-1/learning-radar-app">GitHub</a></td>
  </tr>
</table>

<a id="dot"></a>
## 基于 Dot 的长期多 Agent 开发实践

**5,309 条开发消息及上下文 · 1,362 条本人消息 · 30 组代表性工程干预。** 这份档案收录了 2026 年 10 月 28 日至 11 月 27 日的可见 Dot 开发记录。[统计范围](docs/scope.md)

Unity 项目从角色动作扩展到街区、光照、雨水和建筑之后，一次开发往往要同时处理研究、制作、实机验证和视觉审查。我让 **Dot 协调几条工作线**：有的 Agent 阅读参考工程和源码，有的在云端用 Blender 制作候选，本机执行者把方案放进 Unity 看实际效果，再交给其他 Agent 审查。

这套分工也在使用中不断改变。共享场景一次只由一名执行者修改，互不影响的研究和候选继续并行；制作与审查分开，主协调者再看整景；低风险、可回退的小改可以继续，有明显视觉取舍、影响玩法或改变方向的方案交给我判断。

<picture>
  <source media="(max-width: 680px)" srcset="docs/dot-workflow-compact.svg">
  <img src="docs/dot-workflow.svg" alt="Dot历史协作方式：我确定目标和关键选择，主协调Agent组织云端研究、候选制作、本机Unity操作与独立审查；共享渲染知识库保存研究、实验和失败结论，供下一轮读取与修订。">
</picture>

**共享渲染知识库，是这套协作的另一条主线。** 我要求 Dot 把参考工程的源码研究、实机对照、失败原因和适用条件持续整理进持久知识库。下一轮规划、制作与审查时，主协调者和子 Agent 读取相关内容，再把新的实验结果与修正写回；研究也可以与本机制作并行推进。

目标是让不同 Agent 能沿用项目积累，逐步形成专注 Unity 渲染的协作团队。我会追问当前制作是否真正用上已有研究，新结果是否回到了知识库。目前已经有持续研究、回写与应用的实践，整景收益和跨场景复用还不稳定。[知识库怎样进入下一轮制作](docs/workflow.md#memory)

工作约定和当前任务状态另行保存。11 月 7 日我约定云端并行做候选。24 日追问进度时，协调者发现约 18 分钟里只有上一轮的验收补记。25 日缩短巡检间隔，26 日仍把一个街口受阻记成整条建筑线停工。我要求逐线核实，看到属于新任务的运行或制品再报开工。连续几轮局部调整都没改善整景时，我会回看原目标和已否决的方案，重新分配人手。[接续案例](docs/workflow-cases.md#continuity)

[完整工作流](docs/workflow.md) · [研究、制作与审查中的关键变化](docs/cases.md) · [具体故障与后续修订](docs/workflow-cases.md)

<a id="multiagent"></a>
## MultiAgent 的真实应用：Arturia 剧情资料与开发

Arturia 需要整理角色在原作中的语言、行为和关系。我在这个项目中实际用过两种多 Agent 工作方式：把资料工作包交给已有的编码调度器，以及用 Python 直接调用模型 API 并行分析剧情。

| 路线 | 实际用途 | 工作方式 |
| --- | --- | --- |
| **Codex–CommandCode 调度** | 在 Arturia 中组织剧情资料工作包、汇总与复核，也处理开发任务 | 主控分派给执行模型，保留各自的会话与工作区，检查结果后再接入项目。 |
| **Python / 模型 API** | 剧情并行分析，以及为 Arturia 计划新增的 Lappland 准备角色资料 | 从三路单关分析发展到分时期归并、分章节生成与续写。Lappland 的前置资料已准备，终端接入后来暂缓。 |

在已有 Arturia 记录中，我提供剧情切片、明确哪些内容已经整理过，要求多个执行者按不同资料包处理。原文归属、人物语境和角色对话样例需要汇总与复核，最后形成可供角色使用的资料和提示。我还要求把工程维护指令移出角色运行提示，避免角色对话变成开发助手。

**MultiAgent 包含这两条实践路线。** 编码调度器是其中一个工具；剧情分析管线是另一种实现。

[MultiAgent 的应用与两条实现路线](docs/multiagent.md) · [Arturia 的发展过程](docs/projects/arturia.md) · [编码调度器技术细节](docs/dispatcher.md)

<a id="projects"></a>
## 五个项目的发展过程

这些项目有重叠的开发阶段。下面每条线都按自身的发展顺序展开。

<picture>
  <source media="(max-width: 680px)" srcset="docs/project-journeys-compact.svg">
  <img src="docs/project-journeys.svg" alt="五条项目发展线：Learning Radar从项目发现到后台任务与公开产品；Arturia从剧情资料到语音记忆和双角色终端；MultiAgent包含编码调度及API并行分析；Unity从动作重构到渲染和Dot整景开发；空间UI从参考研究到动态临摹和空间地图。">
</picture>

### Learning Radar · 从学习需求到个人助手

最初想让助手帮我发现值得学习的开源项目，阅读原始材料并说明推荐理由。项目先形成初筛与深读的分工，随后加入后台任务、网页和周报通知；我又持续打磨选档、阅读、登录和入场动效，完成公开版本与演示。真正使用以后，推荐是否值得长期阅读，成为新的产品问题。

[发展史](docs/projects/learning-radar.md) · [GitHub](https://github.com/Amamiyaren-1/learning-radar-app) · [B站演示](https://www.bilibili.com/video/BV1fcJS6WE8y/)

### Arturia · 从剧情资料到双角色终端

从原作剧情中整理角色的语言与行为，再逐步接入日语语音、中文字幕、信赖档和跨会话记忆，扩展成双角色终端。资料处理使用多 Agent；角色是否自然，则由实际试听和对话继续检验。期间也为计划新增的 Lappland 完成前置资料准备，后续接入暂缓。界面从单一对话入口发展到角色选择、历史浏览与新的视觉表现探索。

[发展史](docs/projects/arturia.md) · [多 Agent 资料处理](docs/multiagent.md) · GitHub：待补公开地址 · 演示：待补

### MultiAgent · 从模型协作需求到实际项目应用

我希望不同模型能够分工，任务可以续作，同一套工具可以用于多个项目。编码调度器由此形成，并从独立小工程验证进入 Arturia 的真实资料与开发工作。另一条 Python/API 路线把多路剧情分析组织成程序流程。项目分别记录两种方式的实际应用。

[发展史](docs/projects/multiagent.md) · [实现与应用](docs/multiagent.md) · GitHub：待补公开地址 · 演示：待补

### Unity · 从可玩动作到整景研发

我先与 Codex 在独立工程中推进攀爬、转角、翻越和跑酷重构，再把目标扩展到角色所在的街区：场景既要能走，也要在正常游戏视角下成立。研发从 URP 街区推进到 F3 与 Oasis 研发副本，地图另有可编辑的 Blender 武陵分段走览；部分候选保留，部分在实玩和画面对照后返工或冻结。

项目逐渐形成研究、制作、Unity 验证与审查并行的工作方式。12 月 8 日的记录展示了渲染和两路地图怎样在给定目标后跨一天接续，以及云端重置、候选失败和本机暂停时怎样继续。详细页面保留各阶段成果、我的判断和仍待解决的问题，并附早期手写塔防的试玩入口。

[成果与完整发展史](docs/projects/unity.md) · [多 Agent 工作流与一天实录](docs/unity-run.md#day-run) · [Dot 工作流](docs/workflow.md)

### 死亡搁浅 UI 与动效研究 · 从参考分析到空间地图

从三支参考视频出发，早期原型没有达到预期，于是转向同帧、原速的动态临摹，先理解运动和信息交接，再尝试原创。后来把这些方法用于二维地图向三维全息站区的展开，也用在了浏览器里的山地配送终端。点开舱口，玩家可以在地图上测坡、绘制路线、查看沿途的高程剖面。项目已阶段收尾。

[发展史](docs/projects/spatial-ui.md) · [GitHub](https://github.com/Amamiyaren-1/DeathStranding-ui-study) · [B站演示](https://www.bilibili.com/video/BV11PCgzYEme/)

<a id="learning"></a>
## 把开发经验用于下一次协作

五个项目积累了大量版本、对话和关键选择。Trajectory 把每条项目线的来龙去脉整理出来：最初想做什么，AI 给过哪些方案，我试过以后为什么要求继续、重做或停止，后来的版本又怎样变化。

受 JYY Lab 3 启发，我把反复遇到的问题整理成协作指引，交给 Agent 处理新的情境。不同版本分别保留，再比较它们的回答。两轮选择题都出现了满分，未检出差异。开放题有局部变化，也保留了共同失败。这些结果和评分脚本可以继续查看。

[五项目时间线](docs/evolution.md) · [从经历到协作指引](docs/records.md) · [Lab 3 实验与评分](docs/evaluation.md)

<details>
<summary>查看统计、复跑方式与贡献说明</summary>

- Codex / ChatGPT：79 个去重主会话、563 轮协作、123+ 条历史调整记录；另有 437 个历史执行端子会话 ID。
- Dot：5,309 条可见开发消息及上下文，其中 1,362 条本人发信；整理出 30 组代表性工程干预。不同单位不相加。
- Python 3.10+ 可在根目录运行 `python evaluation/replay.py`，重算已保存的评分。

这些项目由我发起并持续迭代。我负责目标、实际体验、方向与关键选择，和 AI 共同形成方案；AI 参与设计并承担大量代码、制作和测试。Dot 的底层 Agent 与调度由平台提供，各项目分册说明具体实现和贡献。

[统计范围](docs/scope.md) · [按求职方向阅读](docs/profile.md)

</details>

