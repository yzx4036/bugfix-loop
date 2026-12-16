# 锻 B 审查结果：迭代 #03 补丁闭环

## 总体裁决

**no-go**：存在“预检/manifest 记录 A、`git apply` 实际写 B，且 revert 无法恢复”的路径建模漏洞，以及备份损坏时先覆盖原文件再验 hash 的数据破坏路径；同时已提交的 LangGraph parity 门禁必红，不能进入锻 C。

## 审查实跑

- `PYTHONPATH=src python3 -m unittest discover -s tests -q`：`Ran 93 tests`，`OK (skipped=2)`，符合 R4/R5 的离线口径（`docs/.threeforge/tasks/iter-split/requirements.md:108-109`）。
- `PYTHONPATH=src python3 -m unittest tests.test_patch_apply -q`：`Ran 36 tests`，`OK`；新增测试入口位于 `tests/test_patch_apply.py:101-752`。
- `PYTHONPATH=src python3 -m unittest tests.test_engine_parity -v`：本机按门控跳过 1 个测试（`tests/test_engine_parity.py:247-248`）；但手动执行其 minigraph 场景已稳定复现 gate、auto-approve、reject 三处旧断言分别得到 `failed != awaiting_approval`、`failed != done`、`failed != awaiting_approval`（场景断言见 `tests/test_engine_parity.py:161-180,211-239`）。
- `git diff --check`：无输出；格式层面通过。

## 致命问题

### 1. 含空格的标准 Git 路径会预检 A、实际写 B，备份与 revert 全部失真

- **问题**：`_header_path` 对未加 C-style 引号的头在“任意首个空白”截断（`src/bugfix_loop/tools.py:118-129`）。标准 `git diff` 对 `foo bar.txt` 生成 `--- a/foo bar.txt\t` / `+++ b/foo bar.txt\t`；解析器得到 `foo`，而 `git apply` 实际修改 `foo bar.txt`。`fix` 又直接把这一错误集合写入 `patch_files`（`src/bugfix_loop/nodes.py:180-196`），所以 apply 的集合交叉验证也会假通过（`src/bugfix_loop/runner.py:625-660`）。
- **file:line**：`src/bugfix_loop/tools.py:118-129,216-235`；`src/bugfix_loop/runner.py:678-708,850-918`。
- **失效场景**：端到端复现中 `parse_patch`/`patch_target_paths` 返回 `foo`，manifest 把 `foo` 记为 `existed_before=false`，`git apply` 修改真实的 `foo bar.txt`；随后 `--revert` 只尝试删除不存在的 `foo`，真实文件仍为补丁后内容。它直接违反“全量校验、完整备份、可回滚”的目标（`docs/.threeforge/tasks/iter-split/design/issue-03-patch-verify-and-apply.md:20-22,58-62`）。
- **修法**：未引号 `---/+++` 头以制表符分隔可选时间戳，保留文件名中的普通空格；`diff --git` 无显式头且路径词法有歧义时必须可靠解析或 fail closed。apply 前应让“解析目标集合”与后端实际识别的目标集合做一致性校验，不能只拿同一个自研解析器生成声明再自证。
- **判据**：用真实 `git diff` 生成含空格文件的 modify/create 补丁；断言 `patch_files`、manifest、`files` 都是完整文件名，apply 后只改该文件，revert 后 sha256/mode 恢复。另覆盖 C-style 引号、制表符时间戳与非 Git 后端；任何无法无歧义解析的形式必须在 dry-run/备份前拒绝。

### 2. 备份未在写仓库前校验，revert 对坏备份“先覆盖、后报错”

- **问题**：apply 只 `copy2` 备份，不把备份文件 hash 与 manifest 的原始 hash 比对（`src/bugfix_loop/runner.py:872-896`）；revert 的 `_restore_file` 先把备份覆盖目标，再校验目标 hash（`src/bugfix_loop/runner.py:732-747,788-809`）。
- **file:line**：`src/bugfix_loop/runner.py:678-708,732-747,872-918`。
- **失效场景**：故障注入令备份内容为 `CORRUPT`、原文件为 `one`：apply 仍成功并把仓库改成 `two`；revert 随后把仓库覆盖成 `CORRUPT`，才报 `sha256 mismatch`，state 仍为 `applied=True`。这不是安全失败，而是恢复动作本身造成二次数据破坏，违反事务与 sha256 恢复判据（`docs/.threeforge/tasks/iter-split/design/issue-03-patch-verify-and-apply.md:60-62,97-98`）。
- **修法**：每份备份落盘后、调用真实 patch 前立即校验 backup sha256/mode；revert/rollback 在覆盖目标前再次校验备份，校验失败必须保持仓库目标原样。恢复可先写同目录临时文件、验 hash/mode 后原子替换。
- **判据**：分别在 apply 备份阶段、rollback 前、revert 前篡改/截断备份；三条路径都应退出 1，仓库快照字节与 mode 不变，state 不半更新，并报告具体坏备份路径。

### 3. rename/copy 带内容 hunk 时被拆成两个 entry，模型不完整

- **问题**：`rename from/to`、`copy from/to` 直接占用 `old_path/new_path`（`src/bugfix_loop/tools.py:265-283`）；随后遇到同一文件的 `---` 时，解析器因为已有路径而提前 `flush`（`src/bugfix_loop/tools.py:223-230`）。标准 rename/copy-with-edit 因而变成一个 rename/copy entry 加一个伪 modify entry，而不是一个文件 entry。
- **file:line**：`src/bugfix_loop/tools.py:168-187,216-235,265-283`。
- **失效场景**：复现的 rename-with-hunk 与 copy-with-hunk 均返回两个 `PatchEntry`；随后 `patch_target_paths` 对扩展头里的 `old.txt` 执行 `-p1`，以“strip 后为空”抛错（`src/bugfix_loop/tools.py:304-341`）。`fix` 会把 `patch_files` 降级为空并记 unparsable（`src/bugfix_loop/nodes.py:183-196`），不符合完整建模要求（`docs/.threeforge/tasks/iter-split/design/issue-03-patch-verify-and-apply.md:28-33`）。
- **修法**：把 Git 扩展元数据与统一 diff 的 raw header 路径分开保存；同一个 `diff --git` 区段只 flush 一次，最终 kind 保留 rename/copy，old/new 使用可安全归一化的真实两端。
- **判据**：rename/copy 各覆盖纯元数据、带 hunk、C-style 引号/空格三种形态；每个文件严格得到一个 entry，kind/old/new/mode 正确，`patch_target_paths` 不因扩展头缺 `a/`/`b/` 而误报。

### 4. `patch_real_path('./x')` 不等价于 `patch -p1`

- **问题**：实现先过滤空组件和 `.`，再判断/删除第一级（`src/bugfix_loop/tools.py:312-328`）；这会把 `./x` 先压成单组件 `x` 并拒绝。实测本机 `patch --dry-run -p1` 对 `./x` 成功且目标正是 `x`。
- **file:line**：`src/bugfix_loop/tools.py:304-328`；现有用例只覆盖 `a/./`，未覆盖题目点名的 `./x`（`tests/test_patch_apply.py:161-168`）。
- **失效场景**：合法的 `-p1` 形式被 verify/apply 提前拒绝；实现没有达到需求要求的“完全相同 strip 语义”（`docs/.threeforge/tasks/iter-split/design/issue-03-patch-verify-and-apply.md:31`）。`//x`、`b/../x`、`a/C:/x` 继续按安全策略拒绝是合理的，即使底层 patch 在个别平台会归一化它们。
- **修法**：先按原始组件执行安全检查并删除第一级，再对剩余部分消除空组件/`.`；不要在 strip 前丢掉 `.` 这个待 strip 的组件。
- **判据**：表驱动同时对照 `patch --dry-run -p1` 与 `patch_real_path`：`./x`、`a/./x`、`a//x`、普通多级路径应得到同一目标；绝对路径、`//x`、盘符（含 `a/C:/x`）、任意层级 `..`、strip 后为空必须拒绝。

### 5. #03 已让已提交的 parity job 确定变红，属于本票阻断回归

- **问题**：parity fixture 的默认 `test_cmd` 恒绿（`tests/test_engine_parity.py:108-122`），而新 verify 明确在补丁前绿时直接 `cannot_prove_fix`（`src/bugfix_loop/nodes.py:245-252`）。gate、auto-approve、reject 三场景仍断言能先到 gate/done（`tests/test_engine_parity.py:161-180,211-239`）。CI parity job 会安装 LangGraph 后运行该文件（`.github/workflows/ci.yml:49-60`），因此不会被本机 skip 掩盖。
- **file:line**：`tests/test_engine_parity.py:46-49,108-122,161-180,211-239,247-263`；`.github/workflows/ci.yml:49-60`。
- **失效场景**：即使不安装 LangGraph，手动运行 minigraph 三个场景也已复现旧断言失败；安装 LangGraph 后顶层测试取消 skip，CI 必红。权威判据要求基线不回归（`docs/.threeforge/tasks/iter-split/design/issue-03-patch-verify-and-apply.md:103`），事实表又把双引擎一致性列为红线（`docs/.threeforge/tasks/iter-split/requirements.md:94-99`）。所以它不是“以后收口”，而是本票改变 verify 契约后必须同步迁移的回归；白名单冲突应扩白名单/回报阻塞，不能交付已知红 CI。
- **修法**：把 parity 默认 fixture 改成真实先红后绿测试，确定性 MockLLM 补丁必须能修复它；reject 场景在首次 gate 后再注入能让补丁后仍失败的条件。保持单一顶层 test + subTest，不改变 R5 的 skipped 数。
- **判据**：离线仍恰为 2 skipped；已安装 LangGraph 时 `python3 -m unittest tests.test_engine_parity -v` 五场景全绿，且 minigraph/langgraph 归一化结果相等。

## 非阻断建议

1. 36 个新增测试没有测试方法级的恒真断言；`assertTrue(True)` 只存在于“补丁前本来就绿”的受测 fixture（`tests/test_patch_apply.py:261-272`），用途合理。但解析组的 `test_parse_plain_modify`、`test_parse_git_extended_headers`、`test_multiple_files_without_git_headers`、`test_patch_target_paths` 基本都是正样本（`tests/test_patch_apply.py:102-175`），应补 malformed、C-style、空格+tab、rename/copy-with-hunk、纯 `diff --git` fallback 与空 patch。
2. verify 失败测试把初始 `attempts` 固定为 0，再断言绝对值 1（`tests/test_patch_apply.py:202-212,261-290`）；把实现变异成“失败永远写 1”仍能通过这些用例。至少加一个 `attempts=2 -> 3` 的增量断言。
3. git 后端测试只 `assertIn('git apply --check', output)`（`tests/test_patch_apply.py:446-459`），不能证明 `--check` 先于真实 apply；应对 `_run_patch_cmd` 记录调用序列或比较 output 中两个命令的位置。
4. apply JSON 实现当前恰好返回要求的五字段（`src/bugfix_loop/runner.py:863-870,919-925,816-822`），但测试未冻结 exact key set；仿照既有 run/inspect 契约测试（`tests/test_bugfix_loop.py:517-545`）补 `set(result)`，防字段漂移。
5. `_revert_locked` 只证明 item 的 backup 位于 state 指定的 `backup_dir` 下（`src/bugfix_loop/runner.py:753-778`），可再把 `backup_dir.resolve()` 约束在当前线程的 `backup/` 根下，降低 state/manifest 被篡改后的攻击面。
6. README 称系统前提为 GNU patch（`README.md:99`），但设计记录本机为 Apple patch 2.0（`docs/.threeforge/tasks/iter-split/design/issue-03-patch-verify-and-apply.md:43`）；应写“系统 patch，所用参数需在 CI 平台验证”，避免错误承诺。

## 测试有效性与变异复核

- 我用运行时替换复现了执行体列出的四类变异，不修改工作树源码：去掉 create mode 落地后 `test_create_mode_ignores_umask` 以 `0600 != 0644` 失败（断言在 `tests/test_patch_apply.py:518-551`）；跳过 symlink 逐段检查后对应测试因 stderr 无 `symlink` 失败（`tests/test_patch_apply.py:731-745`）；绕过 pre-green 早退后 `verify_ok` 变 True（`tests/test_patch_apply.py:261-272`）；绕过 `patch_files` 交叉验证后伪造声明用例得到 CLI 0（`tests/test_patch_apply.py:461-475`）。
- 当前强项是仓库快照、沙箱清理、mode、回滚、锁和拒绝类别都有实质断言（`tests/test_patch_apply.py:239-340,486-745`）；假绿主要集中在解析组合空间、备份完整性，以及“出现过 check 字符串”代替调用顺序。

## 攻击面核对表

| 攻击面 | 结论 | 证据 |
|---|---|---|
| 1. `parse_patch` | **问题** | hunk 体按计数消费，可避免 `--- ` 删除行误判（`src/bugfix_loop/tools.py:190-215`）；多文件/plain、`/dev/null`、mode/binary 基础建模存在（`src/bugfix_loop/tools.py:216-300`）。但空格+tab路径导致实际写入集合漂移（阻断 1），rename/copy-with-hunk 拆双 entry（阻断 3）；现有测试未覆盖 copy、C-style/空格组合（`tests/test_patch_apply.py:102-159`）。空字符串返回空列表（`src/bugfix_loop/tools.py:162-164`）。 |
| 2. `patch_real_path` | **问题** | 绝对路径、盘符、任一 `..`、strip 后为空均有显式拒绝（`src/bugfix_loop/tools.py:312-328`），但 `./x` 被错误拒绝（阻断 4）；测试矩阵遗漏 `./x`、`//x`、`a/C:/x`（`tests/test_patch_apply.py:161-168`）。 |
| 3. verify 沙箱 | **通过（受解析器阻断影响）** | copytree 忽略项与 finally 清理符合设计（`src/bugfix_loop/tools.py:363-385`）；所有目标校验先于 pre-test/patch（`src/bugfix_loop/nodes.py:230-256`）；顺序为 pre-test → patch → build → post-test（`src/bugfix_loop/nodes.py:245-290`）；无 test_cmd 明确 cannot_prove（`src/bugfix_loop/nodes.py:220-228`）。成功/失败/异常清理、原 repo/git 快照有测试（`tests/test_patch_apply.py:231-340`）。 |
| 4. apply 事务 | **问题** | manifest 确实在真实 patch 前落盘（`src/bugfix_loop/runner.py:872-896`），create chmod+stat 复核存在（`src/bugfix_loop/runner.py:901-911`），失败走逆序 rollback（`src/bugfix_loop/runner.py:711-729,926-932`）；revert 有 repo/path/symlink/backup containment 检查（`src/bugfix_loop/runner.py:750-809`），锁顺序为 thread→repo 且 hash 符合要求（`src/bugfix_loop/runner.py:570-574,935-958`）。但阻断 1 使 manifest 可记录错对象，阻断 2 使坏备份在发现前覆盖仓库。 |
| 5. 交叉验证 | **通过实现、系统层仍问题** | parsed 与 declared 集合严格相等，否则同时列两集合（`src/bugfix_loop/runner.py:618-660`）；`fix` 改由同一解析器生成 `patch_files`（`src/bugfix_loop/nodes.py:180-196`），modify 的下游语义不变。变异后伪造声明测试能抓红（`tests/test_patch_apply.py:461-475`）。但阻断 1 说明“两份声明同源”不能证明后端实际写集合相同。 |
| 6. 契约/离线基线 | **通过（parity job 除外）** | CLI apply 分派与错误退出 1 在 `src/bugfix_loop/cli.py:92-133`；输出对象为五字段（`src/bugfix_loop/runner.py:863-870,919-925`），README 记录于 `README.md:52-61`；业务失败退出 0 既有测试仍在 `tests/test_bugfix_loop.py:967-978`。实跑 93 tests、2 skipped 符合 R4/R5。 |
| 7. 跨迭代 parity | **问题（本票阻断）** | 新 pre-green 语义位于 `src/bugfix_loop/nodes.py:245-252`，旧恒绿 fixture 位于 `tests/test_engine_parity.py:108-122`，CI 会解除 skip 并运行（`.github/workflows/ci.yml:49-60`）；详见阻断 5。 |
| 8. 测试有效性 | **问题** | 四组关键变异可复现抓红；但解析正样本偏多（`tests/test_patch_apply.py:102-175`）、attempts 用绝对 1 而非非零起点增量（`tests/test_patch_apply.py:202-212,261-290`）、git check 仅查字符串存在（`tests/test_patch_apply.py:446-459`），且完全漏掉两个已复现的数据安全问题。 |
| 9. 白名单 | **通过** | 审查前 `git status --porcelain` 仅含 `README.md`、`src/bugfix_loop/{cli,nodes,runner,state,tools}.py`、`tests/test_bugfix_loop.py`、新增 `tests/test_patch_apply.py`，均在白名单（`docs/.threeforge/tasks/iter-split/exec/iter-03/task-brief.md:11-20`）；新增 `coding-result.md` 是任务书明确要求的结果产物（同文件 `:42`）。本报告与 verdict 是本轮用户指定输出。 |

