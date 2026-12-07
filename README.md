# Trajectory

**从个人助手到游戏开发，我与 Agent 一起做项目，也不断调整做项目的方法。**

东北大学 · 信息管理与信息系统大二 · 关注 Agent 应用与游戏研发工具，希望交流实习或项目参与机会。

这里记录五条项目线：为什么开始，实际做出了什么，哪些反馈改变了方向，以及还有哪些问题没有解决。我发起项目，决定目标、体验和关键取舍；AI 与我共同形成方案，并承担大量代码、制作和测试。

[先看三个转折](#decisions) · [Dot 长期开发](#dot) · [MultiAgent 工具与应用](#multiagent) · [五条项目线](#projects) · [经验与评测](#learning) · [按关注方向阅读](docs/profile.md)

<table>
  <tr>
    <td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV11PCgzYEme/"><img src="docs/grayridge-loading.jpg" width="100%" alt="《灰脊》实机演示：点击货舱后，青色读盘和橙色点阵字刚在山景前亮起"></a><br><strong>《灰脊》配送终端</strong><br><a href="https://www.bilibili.com/video/BV11PCgzYEme/">实机演示</a> · <a href="https://github.com/Amamiyaren-1/DeathStranding-ui-study">GitHub</a></td>
    <td width="50%" valign="top"><a href="https://www.bilibili.com/video/BV1fcJS6WE8y/"><img src="docs/learning-radar-home.jpg" width="100%" alt="Learning Radar 入场后的主界面：中央是三维档案架，右侧可翻选并打开档案"></a><br><strong>Learning Radar</strong><br><a href="https://www.bilibili.com/video/BV1fcJS6WE8y/">产品演示</a> · <a href="https://github.com/Amamiyaren-1/learning-radar-app">GitHub</a></td>
  </tr>
</table>

<a id="decisions"></a>
## 先看三个改变做法的时刻

| 当时遇到什么 | 我作出的选择 | 后来怎样 |
| --- | --- | --- |
| **Unity 的自动探针通过，实际翻越却按了六次都没触发。** | 把实际操作中的失败带回排查，要求在玩家输入时记录状态。 | 团队发现探针事先对齐了方向，修订后低翻越基本可用。[真实输入与测试条件](docs/projects/unity.md#real-input) |
| **我希望透过 UI 看见地形，做得更透明后，读数却太淡。** | 看过候选后调整要求：地形要透出，数据也要读得清。Agent 据此局部加深读数区。 | 后来继续做路线、调船与动效，再公开交付《灰脊》。[这次改口与后续过程](docs/projects/spatial-ui.md#opacity-and-readability) |
| **同时使用不同模型，换执行者后又要重新交代上下文。** | 希望工具能按任务选模型、续接会话并跨项目复用；先用两个独立工程验证，保住正在收尾的 Learning Radar。 | 与 AI 协作完成编码调度器，随后用于 Arturia 的真实分包工作。[从使用问题到工具](docs/projects/multiagent.md#tool-requirements) |

每段都放回项目上下文，并区分本人反馈、Agent 的提案与实际结果。有原文的地方保留短摘录；只有历史台账的地方按归档复述。[怎样读这些记录](docs/records.md#reading)

<a id="dot"></a>
## 基于 Dot 的长期多 Agent 开发实践

Unity 从角色动作扩展到街区、光照、雨水和建筑后，一轮开发开始同时涉及研究、制作、实机验证和视觉审查。我让 **Dot 协调几条工作线**：云端 Agent 阅读参考工程和源码、用 Blender 制作候选，本机执行者将方案放入 Unity，再交给其他 Agent 审查。

<picture>
  <source media="(max-width: 680px)" srcset="docs/dot-workflow-compact.svg">
  <img src="docs/dot-workflow.svg" alt="历史协作方式：我确定目标和关键选择，Dot组织云端研究、候选制作、本机Unity操作与独立审查；共享知识库保留研究、实验与失败结论。">
</picture>

**这套分工是在具体故障中改出来的。** 我提出并行制作、另设审查者和主协调者整合；共享场景保持单写，低风险、可回退的小改可以继续。后来我发现，报告中的持续推进可能只留下上一轮验收记录，所谓独立审图也可能只有结构数据。追问后的回查、Agent 提出的修订，以及我对过严流程的调整，都保留在[原始片段与后续记录](docs/workflow-cases.md)中。

**共享渲染知识库贯穿这段实践。** 我要求把参考工程源码、实机对照和失败原因持续写回，再检查制作是否真的用上这些积累。知识库后来有了研究与应用记录，但整景收益、跨场景迁移和无人提醒时的接续仍不稳定。[从保存研究到追问实际收益](docs/projects/unity.md#knowledge)

[完整工作流](docs/workflow.md) · [六个工程案例](docs/cases.md) · [逐日接续与审图](docs/workflow-cases.md)

<a id="multiagent"></a>
## MultiAgent：从需要一个工具，到真正用它

我希望主控能够选择执行模型、续接同一任务，并把同一套工具用于不同项目。由此与 AI 协作完成了 **Codex–CommandCode 编码调度器**：用 Python、SQLite 和 Git worktree 保存任务、会话与修改，执行后交给主控验收，再决定接入。

它先在两个独立 Git 项目验证，再用于 Arturia 的剧情资料分包。早期验收曾发现执行端在写入失败时清空旧文件，主控把反例交回原会话修复。这段记录也保留了 AI 在实现与排错中的具体工作。[工具如何开发与验收](docs/dispatcher.md)

另一条 **Python / 模型 API** 路线直接并行分析剧情。为计划加入 Arturia 的 Lappland 准备资料时，长输出截断促使程序从整篇生成转为分章节与有限续写，之后又补了批处理前的预检。资料已准备，角色接入后来暂缓。[两条实现路线与实际应用](docs/multiagent.md)

<a id="projects"></a>
## 五条项目线

| 项目 | 想解决的问题与实际变化 | 目前可以看什么 |
| --- | --- | --- |
| **Learning Radar** | 从“找值得学的项目”发展为报告、后台任务和网页。报告送到手机后，我却逐渐少读，又要回到推荐价值这个问题。 | [发展过程](docs/projects/learning-radar.md) · [源码](https://github.com/Amamiyaren-1/learning-radar-app) · [演示](https://www.bilibili.com/video/BV1fcJS6WE8y/) |
| **Arturia** | 想与喜欢的游戏角色自然交谈，逐步加入原著资料、语音、记忆与双角色终端。角色是否自然，要靠试听和实际聊天继续判断。 | [动机、声线与角色取舍](docs/projects/arturia.md) · 完整源码与演示尚未公开 |
| **MultiAgent** | 按任务选择编码调度或 API 分析，让分工、续作和复核进入真实资料工作。 | [发展过程](docs/projects/multiagent.md) · [技术与应用](docs/multiagent.md) · 完整源码尚未公开 |
| **Unity** | 从攀爬和跑酷扩展到可游玩的风格化街区，也开始组织长期多 Agent 制作和共享知识积累。 | [动作与整景的发展](docs/projects/unity.md) · [局部技术验证](docs/deliveries.md#unity) · 环境线持续推进 |
| **空间 UI /《灰脊》** | 从参考研究转向动态临摹，再筛选原创方案，把方法用于全息站区与地形地图。 | [做法怎样改变](docs/projects/spatial-ui.md) · [源码](https://github.com/Amamiyaren-1/DeathStranding-ui-study) · [实机影片](https://www.bilibili.com/video/BV11PCgzYEme/) · 阶段收尾 |

[项目之间的联系与时间线](docs/evolution.md) · [已有交付与验证](docs/deliveries.md)

<a id="learning"></a>
## 这些经历怎样影响下一次协作

临摹时，同幅、同帧、原速比较能帮助我和 Agent 对齐目标；进入原创阶段后，我又要求先单独看核心动作。工作线停下时，我反复追问是哪一个任务、哪一项依赖、有没有实际后继，逐项核实总体进度。

受 JYY Lab 3 启发，我把部分经历整理成带适用条件的协作指引，用冻结题目比较不同版本的回答。两轮选择题都出现满分，未检出差异；开放题有局部变化，也留下共同失败。实验页保留这些结果，继续检验经验能否迁移。

[从反馈到协作指引](docs/records.md) · [实验方法与结果](docs/evaluation.md)

<details>
<summary>记录规模与复跑方式</summary>

- Codex / ChatGPT：79 个去重主会话、563 轮协作、123+ 条历史调整记录；另有 437 个历史执行端子会话 ID。
- Dot：2026 年 10 月 28 日至 11 月 27 日的 5,309 条可见开发消息及上下文，其中 1,362 条本人发信；整理出 30 组代表性工程干预。不同单位不相加。
- Python 3.10+ 可在根目录运行 `python evaluation/replay.py`，重算已保存的评分。

[统计范围与版本](docs/scope.md) · [引文与归档说明](docs/records.md#reading)

</details>

