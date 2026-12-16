# 修订任务书 rev1：迭代拆分 issue 重写

> 必读（权威清单）：`docs/.threeforge/tasks/iter-split/design/REVIEW-CODEX.md`
> 原任务书：`docs/.threeforge/tasks/iter-split/requirements.md`（事实表 F1…F14、裁定表 R1…R4 仍然有效）
> 本轮只改 `design/` 下的设计稿；**不得修改 REVIEW-CODEX.md**（它是审查产物，只读）。

## 1. 编排层裁定（先读，再动手）

审查报告的结论**大部分被采纳**，但有两处由编排层定，不要自行更改：

| 审查建议 | 裁定 | 理由 |
|---|---|---|
| 新增 P0：隔离应用补丁后验证 | **采纳**，新票 `issue-07-patch-verify-isolation.md`，地图中标 P0、发布顺序第 1 | 现 `verify` 在原仓库跑命令，补丁从未进入被测代码，属于产品主链假绿 |
| #04 重写（终止路径 / 退出码 / 失败快照） | **采纳** | `phase` 只在 entry 读一次；401 改成退出 0 是未裁定的契约变更 |
| #05 重写（解析验证 + 事务 + dry-run 矛盾） | **采纳** | 校验 `patch_files` 却应用 `patch`；目标与签名矛盾 |
| #05 拆成两票 | **驳回**：本轮保持单票（规模标 L） | 当前批次控制在 6 张票；解析与事务共用同一补丁生命周期，拆开会留下半成品接口。地图 §3 记录该决定 |
| #06 修正 | **采纳**（延迟引擎解析、单顶层 test + subTest、不归一化意外超限） | cli 顶层 import 会绕开 main 的捕获；skip 数 = 测试方法数 |
| #02 修正 | **采纳**（barrier、两进程都 reject、规模 M→L、线程 ID 长度 hardening） | see T1…T6 |
| #01 缩范围 | **采纳**：只做「离线测试 CI + wheel clean-venv smoke」，mypy/ruff/CHANGELOG 后移；LICENSE 保留（发布前提） | 最小可信门禁优先 |
| #03 砍掉 | **采纳**：从首批移除，地图 §3 写理由，候选池保留 | 无真实字段演进，迁移链是空中楼阁 |
| R4 skipped 口径 | **AMEND**：追加 R5，见 M8 | parity 模块的 skip 数等于测试方法数 |

最终首批 6 张：`#07(P0) → #01 → #02 → #04 → #05 → #06`（#03 移出）。

## 2. 必办项 M1…M9（每条都要「改成什么 + 落点 + 判据」）

- **M1 新增 `issue-07-patch-verify-isolation.md`（P0，规模 L）**：在隔离副本（`tempfile` 目录复制或 `git worktree`，二选一并写清）中应用经安全校验的 patch，再在副本上跑 `build_cmd` / `test_cmd`；**原仓库永不写入**（与 README.md:84 的契约不冲突，需在票面说明）。必含：(a) 应用前先在副本上跑一次缺陷测试，绿则记 `cannot_prove_fix` 并拒绝进 gate；(b) patch 应用失败 → verify 失败并带输出；(c) 判据含正例（先红后绿）与负例（原本就绿必须拒绝）。落点参考 nodes.py:190-219（verify）、graph.py:61-64（repro→fix→verify 边）、tools.py（新增沙箱辅助）。
- **M2 重写 #04（issue-04-llm-resilience.md）**：(a) 删除「节点内设 phase=finalize」的无效方案（实证：nodes.py:67-73、graph.py:49-54）；改为在 `run_task` / `resume` 的 `graph.invoke` 边界 `try/except`，失败时持久化状态快照（`status="failed"` + `log` 错误行）后再按原契约退出。(b) 退出码：401/403/配置错误/非法 provider 保持**运行错误退出 1**；任务域失败（verify 超预算、Review fail 超预算）保持退出 0 + `status="failed"`（实证：README.md:53）。票面必须写明这一分类表。(c) 重试仍放 LLM 层（llm.py），超时/重试环境变量保留。(d) 规模 L。
- **M3 重写 #05（issue-05-apply-patch.md）**：(a) 消除「默认 dry-run」与 `dry_run=False` 的矛盾（二选一并统一全文）；(b) 安全校验必须**解析 patch 本体**（old/new path、`---`/`+++`、`/dev/null`、新建/删除/rename、mode、symlink、binary），与 `patch_files` 交叉验证，不一致即拒绝（实证：nodes.py:180 只从 `+++` 提取）；(c) 事务：备份 → 写 → 失败恢复，repo 级互斥；(d) 非目标里保留「不自动 commit/push」；(e) 规模 L。
- **M4 修 #06（issue-06-engine-parity.md）**：(a) 引擎解析延迟到可捕获函数（实证：cli.py:15-20 顶层 import；错误必须走 main 的 stderr 契约，无 traceback、stdout 为空）；(b) parity 用**单一顶层 test + subTest** 覆盖 ≥5 场景，离线恰好多 1 个 skip（与 R5 一致）；(c) 不把「意外递归超限」归一化为相等，只在已知分歧表记录异常类型差异；(d) 保留现有 smoke 或迁走二选一，必须写明。
- **M5 修 #02（issue-02-thread-lock.md）**：(a) 并发判据限定「两个进程都 reject」，并用 barrier 同步启动，断言最终 `attempts` 恰 +2、两条 reject reason 都不丢；(b) 加一条「无锁实现连跑 20 次必红」的判据（证测试真能抓竞态）；(c) 线程 ID 长度 hardening 作为子项：`validate_thread_id` 检查 `THREAD_ID_MAX_LEN`（实证：runner.py:26 常量、runner.py:54-65 从不检查长度），显式超长 `--thread-id` 报错；(d) Windows 分支：若 #01 的 CI 矩阵只跑 Linux/macOS，票面必须写明 Windows 分支「未在 CI 验证」，不得暗示已被覆盖；(e) 规模 L。
- **M6 缩 #01（issue-01-engineering-baseline.md）**：只保留 (a) CI `test` job（离线 unittest 矩阵）+ (b) `package` job：`python3 -m build` 后在 clean venv 安装 wheel 并跑 `bugfix-loop --version`（判据：命令成功）；mypy/ruff/CHANGELOG 移出本票（写成「后续」），LICENSE 保留。M→S/M 之间自定并给理由。
- **M7 砍 #03（issue-03-state-schema-version.md）**：删除该文件；地图 §1 候选池 C5 标「砍（下轮）」，§3 写一句理由（无真实字段演进，迁移链先行无收益）。
- **M8 R5（AMEND R4）**：在 `requirements.md` §7 追加 R5：「R4 的 skipped 数按『1 + parity 模块测试方法数』计；本轮要求 parity 用单一顶层 test + subTest ⇒ 离线全量恰为 2 skipped」。同时核对 #06 与所有票面的基线判据引用 R4/R5。
- **M9 同步地图（00-iteration-map.md）**：§2 表格改为 6 张新票（#07 起头）、§3 增删理由、§4 依赖图（#07 依赖无或 #02？由你判断并给理由；#05 依赖 #02；#06 依赖 #01）、§5 发布顺序、§6 统一约束全部重算，且在 §0/§1 注明「rev1：经 Codex 对抗审查后重拆」。

## 3. 亲验真值表 T1…T7（编排层已核实，直接采信，不要写成你的推测）

| # | 事实 | 实证 |
|---|---|---|
| T1 | `fix` 只写线程目录 artifact，`verify` 对原 repo 执行命令 | nodes.py:178-185, nodes.py:190-219, README.md:84 |
| T2 | `phase` 只在 entry 路由时被读取一次 | nodes.py:67-73, graph.py:49-54 |
| T3 | `patch_files` 仅从 `+++` 行正则提取，与 `state["patch"]` 可不一致 | nodes.py:180 |
| T4 | CLI 模块顶层 `from .runtime import ENGINE` | cli.py:15-20 |
| T5 | `THREAD_ID_MAX_LEN = 60` 只在 sanitize 时使用，`validate_thread_id` 从不检查长度 | runner.py:24-26, runner.py:54-65, runner.py:117-121 |
| T6 | 退出码契约：0 成功执行（含 status==failed 的业务失败）；1 运行错误 | README.md:53 |
| T7 | 离线全量测试当前 21 tests，1 skipped；skip 数按测试方法计 | tests/test_bugfix_loop.py:270 |

## 4. 纪律

1. **就地改原稿**，不新建 v2，不留两份口径；改完的每份 issue ≤120 行、全中文。
2. 引用事实表 F1…F14 不得改名；每个新增符号/命令/路径/字段必须带 `（实证：file:line）` 或 `（待验证：验证方法）`。
3. 不许为了「看起来修了」而删判据：审查点的每条要么真改，要么在票面写「不采纳 + 理由」。
4. 增量落稿：先改地图，再逐票改，每票改完立即落盘。
5. 完成时 `status.json` → `{"status":"ready_for_review"}`，并交一张 `M# → 改了哪个文件哪一行 → 一句话` 的对照表。
6. 最后输出：每份文档路径与行数 + 一句总结。
