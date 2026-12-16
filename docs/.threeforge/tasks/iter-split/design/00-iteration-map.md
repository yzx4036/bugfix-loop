# 迭代地图：bugfix-loop 首批 Issue 拆分

> 真源：仓内 `README.md`；本轮只做设计，产物为 GitHub Issue 正文 markdown。
> 基线命令：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → 21 tests OK（1 skipped）（F10）。
> **rev1：经 Codex 对抗审查后重拆**（审查报告 `design/REVIEW-CODEX.md` / `-REV1` / `-REV2`，只读）。
> **rev4：按相关性合并为 3 票**（用户 2026-12-16 指令；合并规则见 §3，裁定 R6/R7 见 `requirements.md` §7）。

## 0. rev4 变更摘要

- 6 票 → 3 票：`01 线程状态持久化`（原 02+04）、`02 CI 与双引擎`（原 01+06）、`03 补丁闭环`（原 07+05）。
- 两条跨票依赖被合并吸收：`#05 → #07`（共享补丁解析）、`#04 快照必须留在线程锁内`（原收口清单第 1 条 → `03` 票内硬约束）。
- `#03 schema 版本` 已于 rev1 砍掉（下轮）。
- 合并票上限 ≤200 行（R6）、规模允许 `XL`（R7）；未删除任何验收判据。

## 1. 发散：候选池

| # | 候选 | 来源 | 去留（rev4） |
|---|---|---|---|
| C1 | 线程并发安全：`state.json` 读-改-写加文件锁 | F6 / README.md:62 | **→ #01** |
| C2 | 补丁应用：`allow_write` 真能力 / `apply` 子命令 | F7 / README.md:84 | **→ #03** |
| C3 | LLM 健壮性：重试 / 超时 / 错误分类 / 失败快照 | F9 / llm.py:123,161 | **→ #01**（与 C1 同临界区） |
| C4 | LangGraph 真机一致性验证 | F1/F10 / tests/test_bugfix_loop.py:270 | **→ #02** |
| C5 | 状态 schema 版本与迁移 | state.py:14-56 / runner.py:167-174 | 砍（下轮） |
| C6 | 工程化：CI / lint / 类型检查 / 打包 | pyproject.toml、无 `.github/` | **→ #02**（lint/类型检查后移） |
| C7 | 线程管理：`list` / `prune` 子命令 | runner.py:265-279 | 砍（下轮） |
| C8 | 命令执行去掉 `shell=True` | F8 / tools.py:19-37 | 砍（不推翻契约） |
| C9 | `--out` 写失败顺序 | cli.py:40-41 | 砍（已实现） |
| C10 | LICENSE / CHANGELOG / `.env.example` 补全 | 根目录 | LICENSE → #02；CHANGELOG 后移 |
| C11 | 结构化日志 / 可观测性 | 全局 | **→ #01**（错误分类） |
| C12 | Windows 文件锁兼容 | C1 引申 | **→ #01**（子项） |
| C13 | 隔离副本中应用补丁后再验证 | REVIEW-CODEX.md §5-1 | **→ #03**（P0，与 C2 同一补丁生命周期） |

## 2. 收敛：首批 3 个 Issue

| 发布序 | 文件 | 标题 | 规模 | 标签 | 依赖 |
|---:|---|---|---|---|---|
| 1 | `issue-01-thread-state-robustness.md` | 缺陷：线程状态持久化健壮性（跨进程文件锁 + 失败快照） | XL | bug, security, enhancement | 无 |
| 2 | `issue-02-ci-and-engine-parity.md` | 技术债：CI 门禁与双引擎 parity 验证 | L | tech-debt, testing | 无 |
| 3 | `issue-03-patch-verify-and-apply.md` | 缺陷：补丁闭环（隔离验证 → 人审后安全应用） | XL | bug, testing, enhancement, security | #01 |

## 3. 合并规则与理由

- **A. 按「同一临界区 / 同一生命周期」合并**：
  - `#01 = 02+04`：两票都改 `runner.py` 的 `run_task` / `resume` 读-改-写与 `save_state` 区段（实证：runner.py:185-225、runner.py:228-262），原收口清单第 1 条（失败快照必须留在线程锁内）变成票内硬约束，集成顺序问题消失。
  - `#03 = 07+05`：两票共享补丁解析与路径安全（`parse_patch`），原 `#05 → #07` 的代码依赖被合并吸收；`verify`（gate 前证明）与 `apply`（gate 后落地）是同一补丁生命周期的前后两段。
  - `#02 = 01+06`：两票都落在同一个 CI workflow，原 `#06 → #01` 依赖被合并吸收。
- **B. 不合并的理由**：
  - `#01` 与 `#02` 无共享代码路径（状态层 vs 工程门禁），合并只会得到一个跨域大票。
  - `#02` 与 `#03` 仅在测试基础设施上有交集，不合并。
- **C. 砍掉**：C5（schema 版本）无真实字段演进；C7/C8/C9 见候选池。

## 4. 依赖图（无环）

```text
#01 线程状态（锁 + 快照）
   └───────────────► #03 补丁闭环（apply 需线程锁互斥）

#02 CI 与双引擎（独立）
```

- 边方向：左 → 右 表示「右边依赖左边」。
- 无环校验：拓扑序 `#01, #02, #03` 覆盖全部节点。
- `#03` 依赖 `#01` 的原因：`apply` 要读-改-写线程状态，必须与 `resume` 互斥，且先取线程锁再取 repo 锁的顺序固定。
- `#02` 独立的原因：CI 与引擎解析不改运行时状态；parity 测试只读 `state.json`。

## 5. 建议发布顺序

`#01 → #02 → #03`

先修数据完整性与失败落盘（#01，也是 #03 的硬前提），再立 CI 门禁并验证双引擎（#02），最后做最大最复杂的补丁闭环（#03）。若更在意 P0 的补丁假绿尽早收敛，可把 #03 提到 #02 之前（#03 只依赖 #01）。

## 6. 统一约束（每个 issue 都适用）

- 不推翻 README 既有契约：CLI 子命令与 JSON 字段（F11）、退出码（T6）、离线零依赖（F14）、minigraph 与 langgraph 行为一致性。
- 验收判据一律写成「命令 + 期望输出」或具体断言，复用 unittest 离线骨架。
- 基线判据统一写成「`OK` 且 skipped 数等于预期」：skipped = 1 + parity 模块测试方法数（R4 + R5）。
- 需要外部条件（安装 langgraph、联网）的条目，必须写清不可用时如何 skip，保持离线基线绿。
- 合并票 ≤200 行（R6）、全中文；不得为过门删除任何验收判据。

建议索引: bugfix-loop 迭代拆分 → 墨典:_KnowledgeBase/memory/ 下项目条目#迭代规划
