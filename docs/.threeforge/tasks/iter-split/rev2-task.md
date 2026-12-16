# 修订任务书 rev2：窄复核 4 个阻断的定向修正

> 必读（权威清单）：`docs/.threeforge/tasks/iter-split/design/REVIEW-CODEX-REV1.md`
> 前序：`rev1-task.md`（rev1 裁定）、`requirements.md`（F/R/T 各表仍有效）
> **不得修改** REVIEW-CODEX.md 与 REVIEW-CODEX-REV1.md（审查产物只读）。
> 本轮只修 B1…B4 + 一条依赖边，**不重开设计辩论、不改已判真修的条目**。

## 1. 编排层裁定（先读）

| 复核建议 | 裁定 |
|---|---|
| B1 #07 预检须与 `-p1` strip 语义一致 | 采纳 |
| B2 #02 reject 证据写入 append-only `log` | 采纳；`reject_reason` 继续只表示最新一次决定 |
| B3 #04 把 `get_llm → build_graph → invoke` 纳入同一快照边界 | 采纳（在 state/thread 初始化之后） |
| B4 #05 写死唯一策略 | **编排层定**：本批**支持** modify + create；**拒绝** delete / rename / copy / mode 变更 / symlink / binary，写进拒绝表并给判据 |
| 收口清单：#05 依赖 #07 | 采纳：`#05` 依赖字段改为 `#02, #07`，地图依赖图同步（#07 无依赖，无环） |

## 2. 必办项

- **B1 → issue-07**（`issue-07-patch-verify-isolation.md`）：安全解析必须与 apply 完全相同的 strip 语义：先拒绝绝对路径、盘符、**任一** `..` 组件，再规范化 `a/`、`b/` 前缀（即 `-p1` 后的真实目标），最后对真实目标做 containment。不得用未 strip 的 header 路径做预检。判据：old/new 两端分别覆盖 `b/../outside.txt`、`a/../../x`、绝对路径、symlink parent，均在调用 patch 前失败，sandbox 外与原 repo 的全量 sha256/存在性快照不变。
- **B2 → issue-02**（`issue-02-thread-lock.md`）：reject 时把含 reason 的事件追加到 `log`（append-only，实证：state.py:56 归约），并发判据改为「最终 `log` 各且仅各含一条 `r0`/`r1`」；串行两次 reject 与 barrier 并发两次 reject 都断言 `attempts == N+2`。保持 20 次反例有效性证明。
- **B3 → issue-04**（`issue-04-llm-resilience.md`）：失败快照边界扩为 `get_llm → build_graph → graph.invoke`（在 state/thread 已初始化之后，实证：runner.py:208-220、runner.py:237-260）。判据：有效 task + `BUGFIX_LLM_PROVIDER=bogus` → CLI 退出 1、stdout 空、stderr 无 traceback，且 `state.json` 存在、`status == "failed"`、log 含原始异常；401 与 invoke 内异常同口径。
- **B4 → issue-05**（`issue-05-apply-patch.md`）：写死唯一策略（见上表）：支持 modify + create，拒绝 delete/rename/copy/mode/symlink/binary（在任何备份/写入前）。manifest 每项含：相对路径、`existed_before`、文件类型、原始 sha256 / 备份路径、mode；新建路径回滚时删除。判据至少三例：新建成功后 revert（路径消失）、先新建再第二文件失败（第一处新文件被删）、拒绝类补丁（delete/rename）在写入前失败且仓库不变。
- **B5 → issue-05 + 00-iteration-map**：`#05` 依赖字段 `#02` → `#02, #07`；地图 §2 表格与 §4 依赖图、拓扑序同步更新并验证无环。

## 3. 真值表 T8…T11（编排层已核实）

| # | 事实 | 实证 |
|---|---|---|
| T8 | `safe_repo_path` 先 resolve 再 containment，因此 `b/../outside.txt` 会被放过 | tools.py:40-46 |
| T9 | reject 的 reason 写入 `verify_output`，而 verify 整体替换该字段 | runner.py:248-256, nodes.py:212-218 |
| T10 | `get_llm()` 与 `build_graph()` 在 `graph.invoke` 之前调用 | runner.py:218-220, runner.py:258-260 |
| T11 | `log` 是 `operator.add` 归约（append-only），`artifacts` 同理 | state.py:55-56 |

## 4. 纪律

1. 只改 B1…B5 涉及的位置；其余一字不动（含已判真修的条目）。就地改原稿，不新建 v2。
2. 每条 B# 完成后逐条回报：B# → 文件:行 → 一句话。不许只写「已修」。
3. 每份 issue ≤120 行，全中文；引用 F/T/R 编号不得改名。
4. 完成后 `status.json` → `{"status":"ready_for_review"}`，并输出每份文档路径与行数。
