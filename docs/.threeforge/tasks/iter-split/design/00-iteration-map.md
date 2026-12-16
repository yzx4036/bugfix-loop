# 迭代地图：bugfix-loop 首批 Issue 拆分

> 真源：仓内 `README.md`；本轮只做设计，产物为 GitHub Issue 正文 markdown。
> 项目当前不是 git 仓库，`#01…` 只是建议发布顺序，不代表已有编号。
> 基线命令：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → 21 tests OK（1 skipped）（F10）。
> **rev1：经 Codex 对抗审查后重拆**（审查报告 `design/REVIEW-CODEX.md`，只读，不得修改）。

## 0. rev1 变更摘要

- 新增 P0 `#07`：原 `verify` 对原仓库跑命令、补丁从未进入被测代码（T1），是产品主链假绿。
- 砍 `#03`：无真实字段演进，迁移链先行无收益；候选池 C5 标「砍（下轮）」。
- `#01` 缩为「离线测试 CI + wheel clean-venv smoke」；`#02/#04/#05/#06` 按审查重写。
- `#05` **保持单票**（不拆）：解析与事务共用同一补丁生命周期，拆开会留下半成品接口（编排层裁定，见 §3）。
- `requirements.md` §7 追加 R5：parity 用单一顶层 test + subTest ⇒ 离线全量恰为 2 skipped。

## 1. 发散：候选池

从代码缺口、README 已知限制、可扩展点、工程质量四个方向发散（rev1 后按审查更新去留）：

| # | 候选 | 来源 | 初判 | 去留 |
|---|---|---|---|---|
| C1 | 线程并发安全：`state.json` 读-改-写加文件锁 | F6 / README.md:62 | 跨进程 resume 可丢更新，原子写只保单次 | **保留 → #02** |
| C2 | 补丁应用：`allow_write` 真能力 / `apply` 子命令 | F7 / README.md:84 | 人审通过后没有落地补丁的手段，闭环缺口 | **保留 → #05** |
| C3 | LLM 健壮性：重试 / 超时 / 错误分类 | F9 / llm.py:123,161 | 联网即暴露，无重试、无错误分类 | **保留 → #04** |
| C4 | LangGraph 真机一致性验证 | F1/F10 / tests/test_bugfix_loop.py:270 | 关键路径长期 skip，真机从未被验证 | **保留 → #06** |
| C5 | 状态 schema 版本与迁移 | state.py:14-56 / runner.py:167-174 | 无版本标记，跨版本 `state.json` 只能靠猜 | **砍（下轮）** |
| C6 | 工程化：CI / lint / 类型检查 / 打包 | pyproject.toml、无 `.github/` | 无门禁，回归全靠自觉 | **保留 → #01** |
| C7 | 线程管理：`list` / `prune` 子命令 | runner.py:265-279（inspect 只读单个） | 有价值但不阻塞 | 砍（下轮） |
| C8 | 命令执行去掉 `shell=True` | F8 / tools.py:19-37 | 与 README 既有契约冲突 | 砍（不推翻契约，见 #05 非目标） |
| C9 | `--out` 写失败顺序 | cli.py:40-41 | 已先写文件后打印，行为正确 | 砍（已实现） |
| C10 | LICENSE / CHANGELOG / `.env.example` 补全 | 根目录 | `.env.example` 已存在；LICENSE 缺 | 合并 → #01（LICENSE）；CHANGELOG 后移 |
| C11 | 结构化日志 / 可观测性 | 全局 | 与错误分类高度重叠 | 合并 → #04 |
| C12 | Windows 文件锁兼容 | C1 引申 | 属于 #02 的子范围 | 合并 → #02 |
| C13 | 隔离副本中应用补丁后再验证 | REVIEW-CODEX.md §5-1 | 补丁从未进入被测代码，verify 可假绿 | **保留 → #07（P0）** |

## 2. 收敛：首批 6 个 Issue（#07 起头，按发布序）

| 发布序 | 编号 | 文件 | 标题 | 规模 | 标签 | 依赖 |
|---:|---|---|---|---|---|---|
| 1 | #07 | `issue-07-patch-verify-isolation.md` | 缺陷：verify 在隔离副本中应用补丁后再验证 | L | bug, testing | 无 |
| 2 | #01 | `issue-01-engineering-baseline.md` | 技术债：离线测试 CI 与 wheel 安装冒烟基线 | M | tech-debt, testing | 无 |
| 3 | #02 | `issue-02-thread-lock.md` | 缺陷：线程状态读-改-写缺少跨进程文件锁 | L | bug, security | 无 |
| 4 | #04 | `issue-04-llm-resilience.md` | 增强：LLM 重试与 invoke 边界失败快照 | L | enhancement | 无 |
| 5 | #05 | `issue-05-apply-patch.md` | 增强：`apply` 子命令让人审后的补丁安全落地 | L | enhancement, security | #02, #07 |
| 6 | #06 | `issue-06-engine-parity.md` | 测试：LangGraph 真机一致性验证与双引擎 parity 矩阵 | M | testing | #01 |

## 3. 增删与合并理由

- **新增 #07（C13）**：`fix` 只写线程目录 artifact（nodes.py:178-185），`verify` 却直接对原 repo 执行命令（nodes.py:190-219），补丁从未进入被测代码（T1）；现有「通过」样例只测 `score([5, 6])`，在缺陷版本上本来就过（tests/test_bugfix_loop.py:31-45）。它是 gate 前的修复证明，与 #05（人审后落库）不是同一工作。
- **砍 #03（C5）**：v1 没有真实字段演进，迁移链是空中楼阁；候选池保留，下轮有真实 schema 变更再开。
- **#05 不拆票**：解析与事务共用同一补丁生命周期，拆开留下半成品接口；本轮保持单票、规模 L（编排层裁定，rev1-task §1）。
- **C7 线程管理**：`list/prune` 不影响正确性，且 `prune` 需要先有 #02 的锁，留到下轮。
- **C8 去 `shell=True`**：README.md:83-84 把 `test_cmd` / `build_cmd` 定义为可信任务文件驱动；改执行模型属推翻契约，只在 #05 非目标重申。
- **C9 `--out`**：cli.py:40-41 已正确，无需改动。
- **C10**：LICENSE 并入 #01（发布前提）；CHANGELOG 与 lint/类型检查一起后移。
- **C11**：并入 #04 的错误分类，避免两票都改 `llm.py`。
- **C12**：作为 #02 的子项（Windows 分支），不单列。

## 4. 依赖图（无环）

```text
#07 隔离验证（发布序 1）─┐
                         ├──► #05 补丁应用（apply）
#02 线程并发锁 ──────────┘
#01 工程基线 ──► #06 双引擎一致性验证
#04 LLM 健壮性（独立）
```

- 边方向：左 → 右 表示「右边依赖左边」。
- 无环校验：拓扑序 `#07, #01, #02, #04, #05, #06` 覆盖全部节点（#05 的两个前置 #07、#02 均排在其前）。
- **#07 无依赖**：verify 在单进程内运行，隔离副本是该次运行私有的 tempfile 目录，不读写共享线程状态；且它发布序第 1，不能依赖后续票。
- #05 依赖 #02：`apply` 要读-改-写线程状态，必须与 `resume` 互斥；#05 依赖 #07：复用其 `patch_target_paths` 与 strip 感知的路径校验。
- #06 依赖 #01：parity job 要挂进 #01 创建的 CI workflow。

## 5. 建议发布顺序

`#07(P0) → #01 → #02 → #04 → #05 → #06`

先补主链证明（#07），再立门禁（#01），随后修数据安全（#02）与 LLM 健壮性（#04），最后是依赖前两者的 #05、#06。

## 6. 统一约束（每个 issue 都适用）

- 不推翻 README 既有契约：CLI 子命令与 JSON 字段（F11）、退出码（T6）、离线零依赖（F14）、minigraph 与 langgraph 行为一致性。
- 验收判据一律写成「命令 + 期望输出」或具体断言，复用 unittest 离线骨架。
- 基线判据统一写成「`OK` 且 skipped 数等于预期」：skipped = 1 + parity 模块测试方法数（R4 + R5）；本轮 parity 单一顶层 test ⇒ #06 前 1、#06 后 2（F10）。
- 需要外部条件（安装 langgraph、联网）的条目，必须写清不可用时如何 skip，保持离线基线绿。
- 每份 issue ≤120 行、全中文；本轮 6 票，不含 #03。

建议索引: bugfix-loop 迭代拆分 → 墨典:_KnowledgeBase/memory/ 下项目条目#迭代规划
