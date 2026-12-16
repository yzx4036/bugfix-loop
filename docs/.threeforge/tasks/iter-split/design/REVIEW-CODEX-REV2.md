# bugfix-loop 迭代拆分窄复核（Codex rev2）

## 1. 定案建议

**needs_revision**：B1、B2、B3、B5 已真修；B4 仍漏掉仓内既有 symlink 的写前拒绝，且 rev2 新增的 create 策略会在非 Git 回退中把已接受的 `new file mode 100755` 错落为 0644，均会产生错误产物。

## 2. 逐条核对表

| 条目 | 结论 | 修订后原文证据 | 实仓证据与核对结论 |
|---|---|---|---|
| B1 #07 路径预检与 `patch -p1` strip 语义一致 | **真修** | #07 新增 `patch_real_path`：先拒绝绝对路径、盘符、任一 `..`，再剥第一级组件，并对 strip 后真实目标做 containment；验收覆盖 old/new、绝对路径与 symlink parent（`issue-07-patch-verify-isolation.md:25-31,51`）。 | 当前 `safe_repo_path` 只会对传入的 rel 做 resolve + containment（`src/bugfix_loop/tools.py:40-46`），旧 `verify` 也尚未应用补丁（`src/bugfix_loop/nodes.py:190-219`）；修订已明确不能把未 strip header 交给它，正面封住 rev1 的语义错位。
| B2 #02 reject 证据写入 append-only log | **真修** | reject 事件明确追加到 `log`，`reject_reason` 只保留最新决定；串行与屏障并发均断言 `attempts == N+2` 且 `r0/r1` 各且仅各一条，未加锁反例仍跑 20 次（`issue-02-thread-lock.md:48-49`）。 | `log` 确为 `operator.add` 归约（`src/bugfix_loop/state.py:55-56`）；当前 reason 写入 `verify_output` 后会被 verify 整体覆盖（`src/bugfix_loop/runner.py:248-256`、`src/bugfix_loop/nodes.py:212-218`），修订后的证据落点不再走该覆盖字段。
| B3 #04 快照边界覆盖 get_llm → build_graph → invoke | **真修** | 目标明确为三者任一失败均落快照；runner 在 state/thread 初始化后用同一边界包住 `get_llm → build_graph → graph.invoke`，保存失败快照后原样重抛；bogus provider、401、invoke 内异常均有同口径判据（`issue-04-llm-resilience.md:22,48-52,74-78,83`）。 | 当前 `run_task` 与 `resume` 都在 invoke 前构图（`src/bugfix_loop/runner.py:208-220,237-260`），非法 provider 在 `get_llm` 抛出（`src/bugfix_loop/llm.py:192-214`）；新边界已覆盖 rev1 指出的 pre-invoke 漏口。
| B4 #05 新建/rename 策略写死 + 事务 manifest 闭合 | **部分修** | 已写死只支持 modify + create，拒绝 delete/rename/copy/mode/symlink/binary；manifest 也补齐 `existed_before`、类型、sha256、备份、mode，并规定新建回滚删除（`issue-05-apply-patch.md:35-45,47-54,65,74-80`）。 | 还差“既有 symlink”的可执行拒绝：票面只按补丁 `mode 120000` 识别 symlink（`issue-05-apply-patch.md:41-43`），未要求对目标及父级逐段 `lstat`；当前 `safe_repo_path` 会 resolve 链接，只拒绝越界，指向 repo 内的链接会通过（`src/bugfix_loop/tools.py:40-46`）。按票面的非 Git `patch -p1`（`issue-05-apply-patch.md:54`）可把该链接替换为普通文件，而 manifest 只建模“普通文件 / 新建”（`:52`），revert 无法恢复链接类型。还需在任何 manifest/备份/写入前拒绝目标或父级中的任一 symlink，并增加“repo 内 symlink 目标”负例，断言路径类型与全量快照不变。
| B5 #05 依赖 #07 已入依赖字段与地图 | **真修** | #05 字段已为 `依赖: #02, #07`（`issue-05-apply-patch.md:4`）；地图表、依赖图、拓扑序和文字说明均同步了 `#07 → #05`（`00-iteration-map.md:38-45,59-72`）。 | 当前 `tools.py` 尚无 `patch_target_paths` / `parse_patch`（`src/bugfix_loop/tools.py:1-114`），#05 明确复用 #07 的新增解析能力（`issue-05-apply-patch.md:35`），因此这条真实代码依赖现已显式且拓扑无环。

## 3. 新阻断

### N1. 非 Git create 会丢失已接受的可执行位

- **问题**：#05 明确接受 create 的 `new file mode 100755`，非 Git 路径却直接用 `patch -p1`。本机按票面命令亲验，带 `new file mode 100755` 的新文件最终为 0644；`patch` 不替实现保留 Git 扩展头里的 mode。实现者照做会得到内容正确、权限错误的文件。
- **落点**：接受范围在 `issue-05-apply-patch.md:36-42`，非 Git 应用命令在 `issue-05-apply-patch.md:54`；仓内当前没有 apply 实现可补偿该差异（`src/bugfix_loop/cli.py:57-75`），README 也确认现状不会自动改仓库（`README.md:81-85`）。
- **修法**：应用成功后，对 create 按解析出的 100644/100755 显式设置 mode 并复核；modify 必须保持原 mode。该步骤纳入同一事务，失败即按 manifest 回滚。
- **判据**：非 Git 临时目录分别以 `umask 077` 应用 100644 与 100755 的 create 补丁，断言最终 mode 精确为 0644/0755；再执行 revert，两个新路径均消失。Git 路径跑同组断言，保证两条后端一致。

## 4. 按批收口清单

| 非阻断残留 | 建议批次 | 依据 |
|---|---|---|
| #02 与 #04 同改 runner 临界区，失败快照写入必须留在线程锁内 | #04 合入 #02 后的集成批 | #02 要锁住 load→save（`issue-02-thread-lock.md:31-32,64`），#04 在同一区间新增异常 `save_state`（`issue-04-llm-resilience.md:48-52`）；当前实仓对应 `src/bugfix_loop/runner.py:185-225,228-262`。这是合并顺序检查，不要求拆票。
| #01 的 YAML 解析仍不能单独证明 GitHub Actions schema/触发器有效 | #01 实施批 | 当前判据仍以 PyYAML 语法解析为主、GitHub workflow 校验未给具体命令（`issue-01-engineering-baseline.md:38-43`）；补真实 Actions 校验或触发证据即可，不阻断本轮其余设计。

## 5. 一行总评

rev2 已修清 B1、B2、B3、B5，B4 还差既有 symlink 的写前拒绝，并需补上 create mode 的事务化落地；两处窄修后即可 freeze，无需重开整体设计。
