# bugfix-loop 迭代拆分窄复核（Codex rev1）

## 1. 定案建议

**needs_revision**：上轮 5 类致命问题的主方向均已改正，但 rev1 仍有 4 个会让实现或验收得到错误结果的批次级阻断：#07 的路径预检与 `patch -p1` 落点不一致、#02 的 reject 记录会被 verify 覆盖、#04 的快照边界漏掉非法 provider、#05 的事务清单无法明确恢复新建/rename。

## 2. 逐条核对表

| 上轮条目 | 结论 | 修订后原文证据 | 实仓证据与核对结论 |
|---|---|---|---|
| P0 假绿：补丁从未进入被测代码 | **真修** | #07 明确“副本先红 → 应用 patch → build/test 后绿”，原本就绿记 `cannot_prove_fix`，并要求原仓库不变（`issue-07-patch-verify-isolation.md:16-18,26-33,45-51`）。 | 当前确实是 `fix` 只产 diff、`verify` 对原 repo 直接跑命令（`src/bugfix_loop/nodes.py:178-185,190-219`），现有夹具也只测本来就绿的非空输入（`tests/test_bugfix_loop.py:31-45`）；#07 已正面封住该假绿。其沙箱路径安全另见新阻断 B1，不否定本条主缺口已修。
| #04 终止路径无效：`phase` 只在 entry 读 | **真修** | 删除节点内改 `phase`，改为 `run_task` / `resume` 在 `graph.invoke` 边界捕获、保存后原样重抛，runner 不重试（`issue-04-llm-resilience.md:48-54`）；并断言后续节点零调用（`:74-75`）。 | `phase` 只由 entry 路由消费，后续为固定边/条件边（`src/bugfix_loop/nodes.py:67-73`、`src/bugfix_loop/graph.py:49-75`）；边界重抛能立即离开本次 invoke，不再误走后续节点。
| #04 退出码越权：401 被改成 0 | **真修** | 分类表明确 401/403、非法 provider、配置错误为运行错误退出 1；只有 verify/review 超预算为业务失败退出 0（`issue-04-llm-resilience.md:26-34,74-77`）。 | 真源规定业务失败可退出 0、运行错误退出 1（`README.md:53`），CLI 异常路径当前返回 1（`src/bugfix_loop/cli.py:107-112`）；rev1 已与契约一致。
| #05 信错数据：校验 `patch_files` 却应用 `patch` | **真修** | 要求从 patch 本体解析 old/new path、`/dev/null`、rename/copy/mode/binary，并与 `patch_files` 交叉验证；`fix` 也改用同一解析器生成声明（`issue-05-apply-patch.md:33-44`），恶意不一致有负例（`:70-73`）。 | 当前 `patch_files` 的确只由 `+++` 正则生成（`src/bugfix_loop/nodes.py:178-185`），路径约束只有通用 `safe_repo_path`（`src/bugfix_loop/tools.py:40-46`）；rev1 已不再把声明当安全真源。
| #05 默认 dry-run 自相矛盾 | **真修** | CLI 无 `--write` 即预览，runner 签名统一为 `dry_run=True`；`--write` 才落盘（`issue-05-apply-patch.md:27-31`），验收覆盖默认字节不变与 `allow_write=false`（`:68,78`）。 | 当前 CLI 尚无 apply（`src/bugfix_loop/cli.py:57-75`），因此不存在必须兼容的旧默认；rev1 给出的新增口径单一且可实现。
| R4 skipped 数未真正落实 | **真修** | R5 明确 `1 + parity 测试方法数`，本轮强制单一顶层 test + subTest，因此离线恰为 2（`requirements.md:108-109`）；#06 同步要求一个 `def test_` 和精确 `skipped=2`（`issue-06-engine-parity.md:35-40,58-62`）。 | 当前唯一真机 smoke 是一个被 `HAS_LANGGRAPH` 门控的测试方法（`tests/test_bugfix_loop.py:268-277`）；亲验当前基线为 21 tests、1 skipped，新增一个被 skip 的顶层方法后口径确为 2。
| #02 并发 barrier | **真修** | 两个真进程各写 `ready-<i>` 并等待双方就绪；无锁版 20 次至少红 1 次、加锁版 20 次全绿，否则必须扩大竞态窗口（`issue-02-thread-lock.md:46-50`）。 | 当前 resume 的读、改、invoke、写完全无互斥（`src/bugfix_loop/runner.py:228-262`）；该反例判据足以防止“调度恰好串行”的假绿。
| #02 reject 语义与证据保留 | **部分修** | 已限定“两进程都 reject”且要求 `attempts == N+2`、`r0/r1` 都保留，但把保留位置写成 `verify_output`（`issue-02-thread-lock.md:48`）。 | reject 先把 reason 拼进 `verify_output`（`src/bugfix_loop/runner.py:248-256`），随后的 verify 会用命令输出覆盖整个字段（`src/bugfix_loop/nodes.py:212-218`）。亲验单次 reject 后 `r0` 已不在最终 `verify_output`；还差把 reject 事件写入 append-only `log`（或明确定义不会被覆盖的历史字段）并据此断言。
| #01 范围过宽 | **真修** | 范围收敛为 test/package 两个 job + LICENSE；ruff/mypy/CHANGELOG 明确后移（`issue-01-engineering-baseline.md:22-29,31-36`）。 | wheel 入口与零运行时包依赖分别来自 `pyproject.toml:10,15-16`；修订范围直接验证可安装产物，没有继续夹带类型/lint 建设。
| #03 提前建设 | **真修** | 候选池标为“砍（下轮）”，并说明无真实字段演进时迁移链先行无收益（`00-iteration-map.md:26,49-50`）；`design/` 下已无 issue-03 文件。 | 当前状态仍是无 schema version 的 `TypedDict(total=False)`（`src/bugfix_loop/state.py:14-56`），也没有本轮真实迁移需求；后移符合上轮裁定。
| 依赖边 | **部分修** | 已写 `#05 → #02`、`#06 → #01`（`00-iteration-map.md:44-45,63-72`），但 #05 又明确“复用 #07 的 `patch_target_paths`”（`issue-05-apply-patch.md:35`），依赖字段却只有 #02（`:4`）。 | 当前仓内不存在 `patch_target_paths`（`src/bugfix_loop/tools.py:1-114`）；还差给 #05 增加 #07 依赖，或把 #05 写成不依赖该新增符号的自包含实现。
| 落点交叠 | **部分修** | 原 #02/#03 重叠随 #03 删除而消失，#01/#06 已用依赖排序；但 #02 要包住 runner 的 load→save（`issue-02-thread-lock.md:31-32`），#04 又在同一 invoke/save 区段插失败快照（`issue-04-llm-resilience.md:48-52`），地图仍把二者都列为独立（`00-iteration-map.md:42-43,63-65`）。 | 两票都落在 `run_task` / `resume` 的同一段（`src/bugfix_loop/runner.py:185-225,228-262`）。这不单独阻断 freeze，但实施时必须保证 #04 的异常 `save_state` 也发生在线程锁内，不能因合并顺序把失败写移到锁外。

## 3. 新阻断

### B1. #07 的安全预检检查错了 `patch -p1` 的真实目标

- **问题**：票面先对原始 header 路径调用 `safe_repo_path`，随后用 `patch -p1`。对 `+++ b/../outside.txt`，预检看到的是 `<sandbox>/b/../outside.txt`（仍在 sandbox），而 `-p1` 去掉 `b/` 后实际写的是 `<sandbox>/../outside.txt`。票面甚至要求该用例被拒绝，但按现方案不会拒绝。
- **落点**：`issue-07-patch-verify-isolation.md:25,28-30,50`；实际 containment 只做 `(base / rel).resolve()`（`src/bugfix_loop/tools.py:40-46`）。
- **修法**：安全解析必须与 apply 使用完全相同的 strip 语义；先拒绝绝对路径、盘符和**任一** `..` 组件，再规范化允许的 `a/`、`b/` 前缀，对 strip 后路径做 containment。不要拿未 strip 的 header 路径代替真实写入路径。
- **判据**：old/new 两端分别覆盖 `b/../outside.txt`、`a/../../x`、绝对路径、symlink parent；均在调用 patch 前失败，sandbox 外与原 repo 的全量 sha256/存在性快照完全不变。

### B2. #02 的并发验收要求了一个会被正常流程抹掉的证据

- **问题**：两个 reject reason 即使在锁内依次写入 `verify_output`，每次 rework 后的 verify 都会替换该字段，最终无法证明两次决定均未丢失；这不是竞态，而是确定性覆盖。
- **落点**：`issue-02-thread-lock.md:48`；写入发生在 `src/bugfix_loop/runner.py:248-256`，覆盖发生在 `src/bugfix_loop/nodes.py:212-218`。
- **修法**：reject 时把包含 reason 的事件追加到 `log`，并把并发判据改为最终 append-only log 同时含 `r0/r1`；`reject_reason` 可继续只表示最新一次决定。
- **判据**：串行两次 reject 与 barrier 并发两次 reject 都满足 `attempts == N+2`，最终 `log` 各且仅各含一条 `r0/r1`，去锁实现仍能被 20 次反例抓红。

### B3. #04 声称非法 provider 会落失败快照，但捕获范围碰不到它

- **问题**：分类表把非法 provider/配置错误列为“失败快照 + 退出 1”，实现范围却只包 `graph.invoke`；当前 `get_llm()` 与 `build_graph()` 都在 invoke 前执行，非法 provider 在 `get_llm` 直接抛错，因此不会进入该快照逻辑。
- **落点**：`issue-04-llm-resilience.md:28-34,48-53`；当前调用顺序见 `src/bugfix_loop/runner.py:218-220,258-260`，非法 provider 抛点见 `src/bugfix_loop/llm.py:192-214`。
- **修法**：在 state/thread 已初始化后，把 `get_llm → build_graph → graph.invoke` 放进同一失败快照边界；或收窄分类表，明确 pre-invoke 配置错误不承诺 state 快照。按本票目标建议前者。
- **判据**：有效 task + `BUGFIX_LLM_PROVIDER=bogus` 时 CLI 退出 1、stdout 空、stderr 无 traceback，同时对应 `state.json` 存在且 `status == "failed"`、log 含原始异常；401 与 invoke 内异常保持同口径。

### B4. #05 对新建/删除/rename 的支持策略与回滚清单不闭合

- **问题**：解析器建模新建、删除、rename/copy，拒绝表没有拒绝它们；事务 manifest 却只写“相对路径 + 原始 sha256”。新建文件没有原始 sha256，rename 的目标可能原本不存在，仅靠该清单无法规定失败/`--revert` 时应删除哪些新路径、恢复哪些旧路径。验收又写成“按策略接受或拒绝”，没有给实现者唯一策略。
- **落点**：`issue-05-apply-patch.md:35-44,46-52,72,75-76`；当前状态只持久化 patch 与声明文件集（`src/bugfix_loop/state.py:38-40`），仓内也没有可复用的 apply/backup 语义（`src/bugfix_loop/cli.py:57-75`）。
- **修法**：二选一写死：若支持，manifest 对每个 old/new path 记录 `existed_before`、类型、内容备份/hash、mode，并规定新建路径回滚时删除；若本批不支持，则在任何备份/写入前明确拒绝 create/delete/rename/copy。
- **判据**：至少覆盖“新建成功后 revert”“先新建再在第二文件失败”“rename 目标原不存在后失败”三例；结束后路径存在性、文件类型、mode 与 sha256 均逐项等于操作前。

## 4. 按批收口清单

| 问题 | 建议批次 | 依据 |
|---|---|---|
| #05 对 #07 的代码依赖未写入依赖字段/地图 | #05 开工前 | #05 明说复用 `patch_target_paths`（`issue-05-apply-patch.md:35`），地图只列 #02（`00-iteration-map.md:44,71`）。补边即可，不必重拆票。 |
| #02 与 #04 同改 runner 临界区，失败快照必须留在线程锁内 | #04 合入 #02 后的集成批 | 两票落点分别为 `issue-02-thread-lock.md:31-32` 与 `issue-04-llm-resilience.md:48-52`；实仓同区段为 `runner.py:185-225,228-262`。 |
| #01 的 YAML 解析只能证明语法，不能证明 GitHub Actions schema/触发器有效 | #01 | 当前判据把 PyYAML 解析作为首选、GitHub workflow 校验写成兜底但未给可执行命令（`issue-01-engineering-baseline.md:40`）。实现批补一个明确的 Actions 校验或真实触发证据即可，非本轮设计阻断。 |

## 5. 一行总评

rev1 已把上轮核心方向扳正，但 B1–B4 仍会让实现出现越界写、证据必丢、快照漏记或回滚不完整；修清后即可 freeze，无需重开整体设计。
