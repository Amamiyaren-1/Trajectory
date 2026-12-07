# Codex–CommandCode MultiAgent · 独立编码调度器

这是已完结的本地 Python CLI。它来自我对跨项目复用、任务续作、按任务选模型和主控独立验收的要求：Codex 担任主控，CommandCode 是执行端，AI 细化架构并完成代码和测试。两个独立工程验证之后，我将它用于 Arturia 的真实资料工作，也在日常使用中反馈过反复弹出 Windows 授权窗口的问题。[当时的需求与选择](projects/multiagent.md#tool-requirements) · [Arturia 的分包请求](multiagent.md#arturia-dispatch)

## 一项改动怎样进入原项目

| 环节 | 可在恢复源码中检查的行为 |
| --- | --- |
| 持久状态 | `Store` 用 SQLite 保存项目、任务与运行。任务关联项目，运行关联任务与项目，存状态、心跳及 JSON 文档。SQLite 事务提交或回滚，运行报告和补丁另存为工件。 |
| 工作区 | `create_task` 固定原项目的 Git 基线，从该提交建立任务专属 worktree，记录允许改动的文件、验收条件与测试命令。 |
| 会话交接 | `schedule` 在同一模型续作时读取上次确切的会话标识。换模型或明确重新开始时，新会话带上旧模型、基线、工作区、状态、报告、改动文件、反馈与决策。 |
| 排队、心跳与恢复 | `worker` 在事务中核对并发额度，排队也更新心跳。`Store.recover` 查找心跳过期的活动运行，标记中断，保留证据供显式恢复。每次运行有自己的状态，允许有限重试。 |
| 独立审查 | `review_task` 在任务工作区运行主控指定的独立测试，检查文件范围与待审状态，记录已验收补丁的 SHA-256。 |
| 集成前检查 | `integrate_tasks` 核原工作树干净、基线仍一致、最新运行已审。它先核已存补丁，再从工作区重取差异核同一指纹，检查批内文件重叠，最后做 `git apply --check`。明确要求应用时才写回原项目。 |

## 两处实际源码

[SQLite 建表节选](../examples/dispatcher-schema.sql)来自 `Store.__init__`。可在下载的公开包根目录运行以下 Python 片段，在内存里创建同样的表，检查一次运行保存哪些字段。

```python
from pathlib import Path
import sqlite3

with sqlite3.connect(":memory:") as db:
    db.executescript(Path("examples/dispatcher-schema.sql").read_text(encoding="utf-8"))
    print([row[1] for row in db.execute("PRAGMA table_info(runs)")])
```

输出为 `['id', 'task', 'project', 'status', 'heartbeat', 'document']`。以下是 `integrate_tasks` 的连续原码节选，仅去掉外层缩进。即使已保存的补丁没动，工作区在审查之后仍有可能改变，因而需要第二次核对。

```python
patch = Path(r["directory"]) / "changes.patch"
digest = review.get("patch_sha256")
if not digest or hashlib.sha256(patch.read_bytes()).hexdigest() != digest:
    raise DispatchError("Review patch changed or is missing a fingerprint; review again")
files, unauthorized = collect_changes(t, patch.parent)
if unauthorized or hashlib.sha256(patch.read_bytes()).hexdigest() != digest:
    raise DispatchError("Workspace changed after review; review again")
```

<a id="review-failure"></a>
## 一次故障怎样检验这套机制

早期双项目验收中，执行端交回了业务 CLI。主控 Agent 刻意让一次 JSON 写入失败，再读取原文件，发现旧内容被清空。它将反例交回原执行会话，修订后先写临时文件再原子替换，同一独立测试从两项中一项失败变为两项通过。

我提出主控不能只接受执行端自测报告；这次故障的构造、定位与代码修复由 Agent 完成。出错的文件属于被调度的示例项目，调度器维护任务状态的 SQLite 另有测试。[故障样本与前后结果](deliveries.md#dispatcher-validation)

早期双项目快照记录 5 项任务、11 次执行，8 次进入待审、3 次失败。恢复原件后，调度器的 25 项受控测试、两个示例项目的 28 项和 8 项测试均可复跑。已测范围包括同模型续接、跨模型交接、心跳中断、取消、超时和审后补丁变化。历史已有两种执行模型的联调记录，项目级 MCP 自动接入和 Unity Editor 多实例协调仍待实现。

**环境与复验。** 上面的 SQLite 节选只用标准库。完整调度器使用 `tomllib`，恢复源码及整套私有复验需要 **Python 3.11+** 与 Git。从私有快照的 Trajectory 根目录运行 `python -B -X utf8 tools/check_dispatcher.py`，它先核对恢复文件的指纹，再把原测试放进临时工作区运行。公开包的 Lab 3 评分重放使用 **Python 3.10+**。[评分重放](evaluation.md)
