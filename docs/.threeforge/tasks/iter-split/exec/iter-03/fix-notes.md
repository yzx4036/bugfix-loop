# 修复轮记录：迭代 #03（审查 no-go → 5 个阻断 + 6 个非阻断）

> 权威清单：`exec/iter-03/review-result.md`。全部阻断均已修复；非阻断项一并处理。
> 最终读数：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → `Ran 109 tests ... OK (skipped=2)`（skip 仍为 langgraph 未安装的 2 个，R5 不变）。

## 阻断项

### M1 空格路径：解析与后端实际写入集合漂移

- **文件:行**
  - `src/bugfix_loop/tools.py:136-148` `_header_path`：未引号 `---`/`+++` 只在**制表符**处截断时间戳，普通空格保留在文件名中；C-style 引号仍整体解引号。
  - `src/bugfix_loop/tools.py:161-190` `_split_git_diff_paths`：`diff --git` 无显式头时按镜像形式 `a/<p> b/<p>` 定位唯一切分；带引号则两段都必须带引号；无法无歧义切分即 `ValueError`（fail closed）。
  - `src/bugfix_loop/tools.py:193-226` `_split_binary_paths`：`Binary files ... differ` 同理，歧义即拒绝。
  - `src/bugfix_loop/runner.py:685-695` `_tree_snapshot`；`runner.py:697-724` `_backend_targets`：在一次性副本里用**真实后端命令**应用补丁，比较前后快照的变更集合与解析集合，不一致即拒绝。
  - `src/bugfix_loop/runner.py:943` 在真实仓库 dry-run 通过后、备份/写入前调用 `_backend_targets`。
- **改了什么**：文件名中的空格不再被当成分隔符；`diff --git` 兜底路径不再靠猜；apply 不再用同一个自研解析器自证，而是让后端在副本里真实落盘后比对集合。
- **判据读数**
  - `tests/test_patch_apply.py:641 test_space_path_modify_roundtrip`：真实 `git diff` 生成含空格文件的 modify 补丁；plain 与 git 两后端 `patch_files`/`files`/manifest 均为 `foo bar.txt`，apply 后只改该文件，revert 后 sha256 与 mode 等于原值。**PASS**
  - `tests/test_patch_apply.py:699 test_space_path_create_roundtrip`：create 形态，manifest `existed_before=false`，revert 后路径消失。**PASS**
  - `tests/test_patch_apply.py:685 test_c_style_quoted_path_git_backend`：C-style 引号路径在 git 后端端到端。**PASS**（本机 Apple patch 不识别引号名，非 git 后端因此由 dry-run 直接 fail closed，见自决点）
  - `tests/test_patch_apply.py:214 test_tab_separated_timestamp_keeps_spaces`：`foo bar.txt\t<时间戳>` → `foo bar.txt`。**PASS**
  - `tests/test_patch_apply.py:717 test_backend_target_guard_rejects_parser_drift`：人为让解析集合指向 `a.txt` 而补丁实际改 `b.txt` → 退出 1、`target mismatch`、两文件都未变。**PASS**

### M2 备份完整性：坏备份先覆盖再报错

- **文件:行**
  - `src/bugfix_loop/runner.py:726-744` `_verify_backup`：校验备份存在、sha256、mode。
  - `src/bugfix_loop/runner.py:967-975` 备份阶段：每份 `copy2` 后立即 `_verify_backup`，**在任何仓库写入之前**；坏备份直接中止，不触发回滚（避免用坏备份覆盖原文件）。
  - `src/bugfix_loop/runner.py:797-818` `_restore_file`：先验备份，再写同目录临时文件，校验 hash/mode 后 `os.replace` 原子替换；失败清理临时文件，目标保持原样。
  - `src/bugfix_loop/runner.py:776-795` `_rollback` 与 `runner.py:867-885` revert 循环均改用 `_restore_file`，并捕获 `(OSError, ValueError)`。
- **改了什么**：备份在可信之前必须通过校验；恢复动作绝不写入未校验字节，也不再「先覆盖、后报错」。
- **判据读数**
  - `tests/test_patch_apply.py:746 test_corrupted_backup_aborts_before_repo_write`：备份阶段注入 `CORRUPT` → 退出 1、stderr 含 `backup corrupted` 与坏备份路径、仓库快照字节+mode 不变、state 无 `applied`/`backup_dir`。**PASS**
  - `tests/test_patch_apply.py:771 test_corrupted_backup_blocks_rollback_restore`：真实 apply 后篡改 `b.txt` 备份再强制失败 → 退出 1、`rollback was incomplete`、a.txt 由完好备份还原为 `one`、b.txt 保持补丁后的字节（绝不为 `CORRUPT`）、state 不更新。**PASS**
  - `tests/test_patch_apply.py:811 test_corrupted_backup_blocks_revert`：revert 前篡改备份 → 退出 1、stderr 含 `backup corrupted` 与坏备份路径、仓库快照不变、state 仍 `applied=true`。**PASS**

### M3 rename/copy 带 hunk 被拆成两个 entry

- **文件:行**
  - `src/bugfix_loop/tools.py:151-159` `_meta_path`：扩展头路径与 raw header 路径分开保存（`meta_old/meta_new` vs `raw_old/raw_new`）。
  - `src/bugfix_loop/tools.py:243-296` `flush()`：同一 `diff --git` 区段只 flush 一次；`kind` 为 rename/copy 时用元数据路径，忽略同一文件的 `---/+++`；其他类型才使用 raw header / `diff --git` 兜底。
  - `src/bugfix_loop/tools.py:435-450` `patch_target_paths`：rename/copy 的元数据路径按仓库相对路径校验（`check_rel_path`），不再做 `-p1` strip。
- **改了什么**：rename/copy 的元数据与 unified diff 头分离；一个文件严格一个 entry。
- **判据读数**
  - `tests/test_patch_apply.py:240 test_rename_and_copy_single_entry`：rename/copy × {纯元数据、带 hunk、C-style/空格} 共 6 例，每例 `len(entries)==1`，kind/old/new 正确，`patch_target_paths` 返回两侧真实路径。**PASS**

### M4 `patch_real_path('./x')` 不等价于 `patch -p1`

- **文件:行**：`src/bugfix_loop/tools.py:405-433`。先按原始组件做安全检查（绝对路径/盘符/`..`），**删除第一级组件**，然后只对剩余部分消去空组件与 `.`。
- **改了什么**：不再在 strip 前丢掉 `.`；`./x` → `x`、`a/./x` → `x`、`a//x` → `x`；`a/C:/x` 在 strip 后仍按盘符拒绝。
- **判据读数**
  - `tests/test_patch_apply.py:182 test_patch_real_path_matches_patch_p1`：表驱动对照真实 `patch --dry-run -p1 --batch`，`./x`、`a/./x`、`a//x`、`a/b/x`、`other/x` 五个目标全部一致。**PASS**
  - `tests/test_patch_apply.py:169 test_patch_real_path_strips_p1`：绝对路径、`//x`、盘符（含 `a/C:/x`）、任意层级 `..`、strip 后为空全部拒绝。**PASS**

### M5 parity 回归（已提交的 parity job 必红）

- **文件:行**
  - `tests/test_engine_parity.py:39-71`：`COMPUTE_PY` 增加尾随函数（MockLLM 补丁上下文可干净落地），`TEST_PASS` 改为真实缺陷测试（空输入断言），新增 `TEST_FAIL`。
  - `tests/test_engine_parity.py:139`：默认 `test_cmd` 改为 `python3 -m unittest discover -s tests -q`。
  - `tests/test_engine_parity.py:231-262`：reject 场景先重置缺陷测试，首次 gate 后写入 `TEST_FAIL`，使补丁后仍失败并耗尽预算。
  - 保持单一顶层 test + `subTest`，离线 skipped 数不变。
- **判据读数（minigraph 手跑五场景）**
  ```
  gate: OK status=awaiting_approval
  auto_approve: OK status=done
  verify_exhausts_budget: OK status=failed
  intake_invalid: OK status=failed
  reject_then_escalate: OK status=failed
  ```
  全量：`Ran 109 tests ... OK (skipped=2)`（`test_engine_parity` 仍因未装 langgraph 跳过 1 个，R5 不变）。

## 非阻断项

- **N1** `tests/test_patch_apply.py:197 test_parse_malformed_and_empty`（空串/空白/非 diff/仅头部）、`:206 test_parse_c_style_quoted_header`、`:214`（空格+tab）、`:222 test_diff_git_fallback`（纯 `diff --git` 兜底、镜像空格可解析、非镜像 fail closed）、`:240`（rename/copy-with-hunk）。全部 **PASS**。
- **N2** `tests/test_patch_apply.py:399 test_verify_patch_apply_failure` 改为 `attempts=2 → 3`；`:410 test_verify_cannot_prove_increments_attempts` 同样 `2 → 3`。实现改成「失败永远写 1」会被这两条抓红。**PASS**
- **N3** `tests/test_patch_apply.py:619 test_git_backend_runs_check_first`：记录 `_run_patch_cmd` 调用序列，断言 `calls.index("git apply --check") < calls.index("git apply")`（不再只看字符串出现）。**PASS**
- **N4** `tests/test_patch_apply.py:592 test_preview_then_write`：preview 与 write 都冻结 exact key set `{thread_id, applied, dry_run, files, output}`；revert 输出在 M1/M2 用例中断言同集合。**PASS**
- **N5** `src/bugfix_loop/runner.py:820-833`：`backup_dir.resolve()` 必须落在当前线程 `<thread_dir>/backup/` 根下；`tests/test_patch_apply.py:832 test_revert_rejects_backup_dir_outside_thread_root` 把 state 指向拷贝出去的目录 → 退出 1、stderr 含 `escapes`。**PASS**
- **N6** `README.md:99`：改为「系统 `patch`（本机实证为 Apple patch 2.0；所用参数需在 CI 平台验证）」。

## 自决点（本轮新增）

- **C-style 引号路径的端到端范围**：本机 Apple patch 2.0 不识别 C-style 引号文件名（实测 `"a/sp ace.txt"` 被当成 `sp`），而 `git apply` 支持。因此端到端只断言 git 后端；非 git 后端在 dry-run 阶段即失败（fail closed，不写仓库）。解析层（`_header_path`/`_meta_path`）对引号路径有独立单测。
- **`diff --git` 兜底路径**：镜像形式 `a/<p> b/<p>` 的唯一匹配可证唯一（不存在第二个可行切分）；非镜像且无元数据时直接 `ValueError`，不猜测。
- **后端一致性校验的实现方式**：不用 `patch`/`git apply` 的文本输出（不同实现格式不同），而是在 `repo_sandbox` 副本里用真实后端应用补丁，再比对前后文件快照集合；这也是「不得自证」的直接落法。
- **备份损坏时的回滚行为**：坏备份对应的目标保持现状（可能是补丁后的内容），绝不写入坏字节；其余条目继续用完好备份恢复，错误汇总为 `rollback was incomplete` 并列出坏备份。

## 定点修复轮 rev2（窄复核 adjust → 3 阻断 + N4b）

> 权威清单：`exec/iter-03/review-result-rev1.md`。
> 全量读数：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → `Ran 112 tests in 30.524s`，`OK (skipped=2)`；`git diff --check` 通过。

### M2b 批次级备份预检（全有或全无）

- **文件:行**
  - `src/bugfix_loop/runner.py:777-792` 新增 `_precheck_backups`：在任何目标写入前校验**全部** `existed_before` 备份的 sha256/mode，汇总所有坏备份并附带其路径。
  - `src/bugfix_loop/runner.py:795-801` `_rollback`：先预检；任一坏备份直接返回错误，**不恢复任何目标**。
  - `src/bugfix_loop/runner.py:887-892` `_revert_locked`：路径校验后、dry-run/写入前预检；坏备份即 `ValueError`（`revert aborted before writing (bad backup): ...`）。
  - `_restore_file` 内的单文件校验保留为纵深防御。
- **改了什么**：把「逐项恢复时才逐项验备份」改成「批次预检通过后才开始恢复」；revert/rollback 均为全有或全无。
- **判据读数**
  - `tests/test_patch_apply.py:771 test_corrupted_backup_blocks_rollback_restore`（旧断言「a=one,b=two 半恢复」已改为全有或全无）：真实 apply 后篡改 `b.txt` 备份再强制失败 → 退出 1、`a.txt` 与 `b.txt` 均保持补丁后字节 `two`、state 未应用、stderr 含坏备份路径。**PASS**
  - `tests/test_patch_apply.py:811 test_corrupted_backup_blocks_revert`：两文件场景，revert 前破坏 `a.txt` 备份 → 退出 1、`a.txt`/`b.txt` 均为 `two`、仓库快照不变、state 仍 `applied=true`、stderr 含坏备份路径。**PASS**

### M5b parity 归一化（瞬态 sandbox 路径）

- **文件:行**：`tests/test_engine_parity.py:77` 新增 `_SANDBOX_PATH_RE = bugfix-sandbox-[A-Za-z0-9_.-]+`；`tests/test_engine_parity.py:175-190` `normalized()` 对所有字符串字段做替换为 `bugfix-sandbox-<tmp>`（含 escalate report 内嵌的 `verify_output`）。
- **改了什么**：归一化不再只删 home/thread 字段，还清洗一次性验证副本的随机路径。
- **判据读数**
  - 本机无网络，langgraph 装不上（`import langgraph` ImportError），按任务书要求做 minigraph 侧证明：
    ```
    raw sandbox paths in report: 1 ['bugfix-sandbox-bmqe1oor']
    normalized equal across two runs: True
    random sandbox paths left after normalization: []
    M5b minigraph-side proof: OK
    ```
    即：原始 state 确有随机路径，归一化后两次独立运行的归一化结果完全相等且不含随机路径。
  - LangGraph 侧待 CI `parity` job 验证（`python3 -m unittest tests.test_engine_parity -v` 五场景全绿）。
  - 离线 skipped 数不变：全量仍为 2。

### R1 唯一恢复临时文件

- **文件:行**：`src/bugfix_loop/runner.py:819-846` `_restore_file` 改用 `tempfile.mkstemp(prefix=".<target>.bugfix-restore-", suffix=".tmp", dir=<目标同目录>)` 排他创建；写入备份 → `chmod` → 校验 sha256 与 mode → `os.replace`；成功或异常都只清理本次创建的路径。`src/bugfix_loop/runner.py:19` 新增 `import tempfile`。
- **改了什么**：不再使用固定名 `.<target>.bugfix-restore.tmp`，不可能覆盖/移走用户同名文件。
- **判据读数**（目标同目录预置旧固定名 + 两个相似前缀用户文件，记录操作前全量文件集合）
  - `tests/test_patch_apply.py:867 test_restore_temp_file_unique_on_revert`：revert 成功、目标恢复、三个用户文件字节/mode/存在性不变、无临时文件残留、revert 输出 exact key set 为五字段。**PASS**
  - `tests/test_patch_apply.py:889 test_restore_temp_file_unique_on_rollback`：apply 失败回滚路径同样恢复目标且用户文件完好、无残留。**PASS**
  - `tests/test_patch_apply.py:916 test_restore_temp_file_unique_on_restore_error`：打桩 `os.replace` 失败 → 退出 1、目标保持原样、唯一临时文件被清理、用户文件完好、state 仍 applied。**PASS**

### N4b revert 输出 exact key set

- **文件:行**：`tests/test_patch_apply.py:867-887`（R1 revert 用例）与 `test_apply_then_revert_restores_sha_and_mode` 均断言 `set(json.loads(out)) == {thread_id, applied, dry_run, files, output}`，并断言 `applied=false`、`dry_run=false`。
- **判据读数**：两处 revert 输出冻结为精确五字段。**PASS**

## rev2 自决点

- **M2b 的 dry-run revert**：备份预检放在 dry-run 返回之前，因此 `runner.apply(..., dry_run=True, revert=True)` 也会因坏备份失败（预览不谎报可恢复）。
- **R1 的临时文件前缀**：保留 `.<target>.bugfix-restore-` 前缀便于识别，随机后缀由 `mkstemp` 排他生成；测试用「操作前后全量文件集合相等」证明无残留，而不是只匹配前缀。

## O1（编排层直改）：CI 平台回归 —— MockLLM 补丁 hunk 头错误

- **现象**：GitHub CI 上 ubuntu 矩阵 3 个 job 与 parity job 全红，断言均为 `'failed' != 'awaiting_approval'` / `'failed' != 'done'`；macOS 矩阵绿。
- **根因**：`src/bugfix_loop/llm.py` 的 `MockLLM` fix 补丁 hunk 头写 `@@ -1,3 +1,5 @@`，但实际上下文位于 `COMPUTE_PY` 第 4-5 行且只声明了 2 行旧内容。Apple patch 2.0 宽容通过（静默 offset），GNU patch 严格拒绝 → verify 失败 → 全链路 `failed`。
- **修法**：hunk 头改为精确的 `@@ -4,2 +4,4 @@`；`.github/workflows/ci.yml` 增加 probe 诊断步骤（ubuntu/3.12，`always()`），打印 `patch --version` 与一次最小 `run_task` 的 log/verify_output，防同类回归。
- **证据**：修复前 CI run 49776646346 红；修复后 CI run 49777954875 **全部 8 个 job 绿**（test×6、package、parity）。本地 `112 tests OK (skipped=2)`。
- **残余**：此前在本地装了 langgraph 的环境里观察到 8 次全量中的 1 次偶发 failure（未捕获名字，之后 7 次复跑全绿）；CI 多轮全绿后仍登记为观察项。
