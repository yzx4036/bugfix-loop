# 编码结果：迭代 #03 补丁闭环（隔离验证 → 人审后安全应用）

> 权威需求：`design/issue-03-patch-verify-and-apply.md`。本文件只记录实现、读数、变异检查、自决点与未完成项。
> 结论：§范围 A/B/C 全部落地；基线 `Ran 93 tests ... OK (skipped=2)`；变异检查 4 组全部抓到缺陷。

## 1. 改动清单（file:line）

### `src/bugfix_loop/tools.py`（新增 345 行）

| 位置 | 改动 |
|---|---|
| tools.py:30-59 | `run_cmd(..., input_text=None)`：可选 stdin 文本，用于把补丁喂给 `patch` / `git apply`；其余行为不变 |
| tools.py:75-88 | 新增 `PatchEntry`（frozen dataclass）：`old_path` / `new_path` / `kind` / `mode` |
| tools.py:91-150 | `_unquote_c`（Git C-style 引号路径）、`_header_path`（`---`/`+++` 尾部取路径，未引号按首个空白截断）、`_take_path`（`diff --git` 双路径） |
| tools.py:153-301 | `parse_patch(patch) -> list[PatchEntry]`：建模 `---`/`+++`、`/dev/null`、`new file mode`、`deleted file mode`、`rename from/to`、`copy from/to`、`old mode`/`new mode`、`GIT binary patch`、`Binary files ... differ`；按 hunk 头计数消费 hunk 体（删除行 `--- x` 不会被误判成新文件段）；`diff --git` 路径只作无 `---/+++` 条目的兜底 |
| tools.py:304-328 | `patch_real_path(header)`：与 `patch -p1` 相同的 strip 语义——先拒绝绝对路径/盘符/任一 `..` 组件，再去掉第一级组件；strip 结果为空或仍带盘符（`a/C:/x`）也拒绝 |
| tools.py:331-341 | `patch_target_paths(patch)`：old/new 两端非 `/dev/null` 目标去重（均过 `patch_real_path`） |
| tools.py:344-360 | `check_rel_path(rel)`：校验已是根相对形式的路径（空/绝对/盘符/`..` 全拒绝），返回 `a/b` 归一化 |
| tools.py:363-385 | `repo_sandbox(repo)`：`mkdtemp(prefix="bugfix-sandbox-")` + `copytree(symlinks=True, ignore=.git/.bugfix-loop/__pycache__/*.pyc)`，`finally` 中 `rmtree` |

### `src/bugfix_loop/nodes.py`

| 位置 | 改动 |
|---|---|
| nodes.py:16-25 | 从 tools 引入 `check_rel_path` / `patch_target_paths` / `repo_sandbox` |
| nodes.py:169-198 | `fix`：删除 `+++` 正则，`patch_files = patch_target_paths(patch)`；不可解析时 `files=[]` 并在 log 记原因（节点不抛异常） |
| nodes.py:200-299 | `verify` 重写：repo/patch 为空 → 失败且不跑命令；无 `test_cmd` → `cannot_prove_fix`；在 `repo_sandbox` 副本内先校验全部目标（`patch_real_path` 归一化 + `patch_files` + `safe_repo_path`），再跑缺陷测试（退出 0 → `cannot_prove_fix`），`patch -p1 --batch --forward` 应用，随后 `build_cmd`（若配置）与 `test_cmd` 全 0 才算绿；所有失败 `attempts+1`；log 含 `pre-patch red` / `post-patch green` |
| nodes.py:301-306 | `route_verify` 语义不变 |

### `src/bugfix_loop/runner.py`（新增 417 行）

| 位置 | 改动 |
|---|---|
| runner.py:570-574 | `repo_lock_path(home, repo)` = `<home>/.bugfix-loop/locks/repo-<sha256(resolve(repo))[:16]>.lock` |
| runner.py:577-615 | `_sha256_file` / `_file_mode` / `_assert_no_symlink`（逐段 lstat）/ `_entry_category`（delete/rename/copy/mode/binary/symlink/submodule/非法 mode） |
| runner.py:618-660 | `_validate_patch_for_apply`：类别 → 支持策略（modify 必须 old==new、create 必须 old 端 `/dev/null`）→ 路径校验 → 与 `patch_files` 集合交叉验证（错误同时列出两个集合） |
| runner.py:663-675 | `_run_patch_cmd`（命令回显进 output）；`_patch_commands`：git 工作树 `git apply --check`/`git apply`，否则 `patch --dry-run -p1`/`patch -p1`（安全旗标见自决点 2） |
| runner.py:678-708 | `_manifest_item`：`path/existed_before/type/sha256/backup/mode` + `created_dirs`（额外字段，见自决点 3） |
| runner.py:711-747 | `_rollback`（逆序恢复）与 `_restore_file`（先加写位再 copy2，恢复 mode 后校验 sha256） |
| runner.py:750-823 | `_revert_locked`：校验 manifest/repo/路径/symlink/备份路径不逃逸 → 恢复既有文件（sha256+mode 校验）、删除新建路径、逆序 rmdir → 清 `applied` |
| runner.py:825-932 | `_apply_locked`：前置校验（done/approved/allow_write）→ 解析全量校验 → dry-run → manifest 先落盘 → 备份 → 建目录 → 真实应用 → create 的 mode 精确 chmod+stat 复核 → 成功后回写 `applied/applied_files/apply_output/backup_dir`；任一步失败按清单逆序回滚（失败保留备份） |
| runner.py:935-946 | `apply(thread_id, home=".", dry_run=True, revert=False)`：`thread_lock` → `load_state` → repo resolve → `file_lock(repo_lock_path)`，锁顺序恒为 thread → repo |

### `src/bugfix_loop/cli.py`

| 位置 | 改动 |
|---|---|
| cli.py:16-18 | 引入 `apply as apply_thread` |
| cli.py:75-86 | `apply THREAD_ID [--write \| --revert]`（互斥组） |
| cli.py:117-125 | 分派：`dry_run = not (--write or --revert)`，`_emit(result)` |

### `src/bugfix_loop/state.py`

| 位置 | 改动 |
|---|---|
| state.py:52-56 | `BugFixState` 新增 `applied` / `applied_files` / `apply_output` / `backup_dir` |

### `README.md`

- L49：命令表新增 `apply THREAD_ID [--write | --revert]`。
- L57：`apply` 输出字段 `thread_id, applied, dry_run, files, output`。
- L65-68：状态目录新增 `backup/<apply_id>/` 与仓库级锁路径。
- L91-96：「安全与边界」改为隔离验证语义、apply 门禁/备份/回滚/拒绝清单，并声明外部前提（系统 `patch`，git 工作树优先 `git`）。

### 测试

- `tests/test_bugfix_loop.py`：`COMPUTE_PY` 增加尾随函数、`TEST_PASS` 改为真空输入断言（补丁前必红）、新增 `TEST_ALWAYS_GREEN`；`test_no_test_cmd_reaches_gate` 改写为 `test_no_test_cmd_cannot_prove_fix`（L441）；新增 `test_verify_proves_red_then_green`（L454）、`test_verify_green_before_patch_cannot_prove_fix`（L466）、`test_apply_after_auto_approve_writes_and_reverts`（L477）。
- `tests/test_patch_apply.py`（新增，36 个测试）：解析 A 组、verify B 组、apply/revert C 组。

### 验收判据 → 测试映射（摘要）

正例→`test_verify_proves_red_then_green`/`test_apply_after_auto_approve_writes_and_reverts`；负例→`test_verify_green_before_patch_cannot_prove_fix`；仓库不变→`test_verify_leaves_repo_unchanged`/`test_verify_leaves_git_worktree_and_index_unchanged`；应用失败→`test_verify_patch_apply_failure`；空 patch→`test_verify_empty_patch_skips_test_cmd`；路径逃逸→`test_verify_path_escape_rejected_before_patch`；无 test_cmd→`test_no_test_cmd_cannot_prove_fix`；沙箱清理→`test_verify_sandbox_cleanup`；预览/写入→`test_preview_then_write`；git --check→`test_git_backend_runs_check_first`；伪造 patch_files→`test_forged_patch_files_rejected`；本体逃逸→`test_patch_body_escape_rejected`；新建 revert→`test_create_then_revert_removes_file_and_dirs`；半失败回滚→`test_partial_failure_rolls_back`；delete/rename→`test_reject_delete_patch`/`test_reject_rename_patch`；symlink/binary→`test_reject_symlink_and_binary_patches`；repo 内 symlink→`test_reject_target_or_parent_symlink_inside_repo`；umask 双后端→`test_create_mode_ignores_umask`；并发→`test_concurrent_applies_are_serialized`；write→revert→`test_apply_then_revert_restores_sha_and_mode`；重复 apply→`test_duplicate_apply_fails_without_state_change`；allow_write→`test_write_requires_allow_write`；awaiting_approval→`test_requires_done_status`；持锁超时→`test_apply_times_out_when_thread_locked`；基线→全量命令。

## 2. 命令读数（本机亲跑）

1. 基线（任务书验收命令）：
   ```
   $ PYTHONPATH=src python3 -m unittest discover -s tests -q
   Ran 93 tests in 25.308s
   OK (skipped=2)
   ```
   两个 skip 恰为 `test_bugfix_loop...test_langgraph_engine_consistency` 与 `test_engine_parity...test_engine_parity`（langgraph 未安装），即 R4/R5 的预期 `1 + parity 方法数(1) = 2`。
2. `PYTHONPATH=src python3 -m unittest tests.test_patch_apply -q` → `Ran 36 tests ... OK`。
3. `PYTHONPATH=src python3 -m unittest tests.test_bugfix_loop -q` → `Ran 56 tests ... OK (skipped=1)`。
4. `PYTHONPATH=src python3 -m bugfix_loop apply --help` → 列出 `--write` / `--revert`（互斥）。

## 3. 变异检查（改坏实现 → 对应测试必须红；检查后已全部还原）

| # | 变异 | 变红的测试 | 读数 |
|---|---|---|---|
| 1 | `nodes.verify` 删掉「补丁前测试已绿 → cannot_prove_fix」早退 | `VerifySandboxTests.test_verify_green_before_patch_cannot_prove_fix` | `AssertionError: True is not false` |
| 2 | `runner._apply_locked` 删掉 create 的 chmod/stat 落地循环 | `ApplyCommandTests.test_create_mode_ignores_umask`（plain+git 两个 subTest） | `AssertionError: 384 != 420`（umask 077 下 0600） |
| 3 | `runner._apply_locked` 删掉目标/父级 symlink 逐段检查 | `ApplyCommandTests.test_reject_target_or_parent_symlink_inside_repo` | `AssertionError: 'symlink' not found in ...`（退化为 dry-run 失败） |
| 4 | `runner._validate_patch_for_apply` 删掉 `patch_files` 交叉验证 | `ApplyCommandTests.test_forged_patch_files_rejected` | `AssertionError: 0 != 1`（apply 竟成功） |

## 4. 自决点

1. **`/dev/null` 建模**：`parse_patch` 把 `+++ /dev/null` 记为 `new_path=None`、`kind="delete"`，以便 apply 报出 `delete` 类别名；`patch_real_path` 则一律拒绝 `/dev/null`（它就是绝对路径），因此删除的 new 端永远不会成为目标。设计稿括号里的「只允许新建的 old 端；删除的 new 端一律拒绝」按此落地。
2. **patch 安全旗标**：非 git 后端用 `patch -p1 -N --batch --no-backup-if-mismatch --reject-file=-`（dry-run 同套）。实测：不带 `-N` 时，已应用的补丁会被**自动反向应用且退出 0**，「重复 apply 必须失败」的判据无法成立；不带后两个旗标会在仓库留下 `.rej`/`.orig`。git 后端保持设计稿的 `git apply --check` / `git apply`。
3. **`created_dirs`**：manifest 每项在最小字段之外多记 `created_dirs`（apply 前不存在的父目录，外层到内层）。revert/回滚时逆序 `rmdir`，才能满足「目录回到操作前」；不记录就无法区分「本来就有」与「patch 新建」的空目录。
4. **create 的 mode**：声明了 `new file mode` 才 chmod（100644→0644、100755→0755）并 stat 复核；未声明则保留 patch/umask 的结果（不臆造默认 mode）。
5. **revert 的状态字段**：除 `applied=False` 外同时清 `applied_files`、更新 `apply_output`，`backup_dir` 保留供审计；重复 revert 幂等。
6. **`--revert` 也要求 `allow_write`**：按设计稿「写操作要求 allow_write is True」的字面理解；纯预览（含 revert 预览，runner API 支持）不要求。
7. **revert 纵深防御**：manifest 的 repo 必须等于当前 repo；每个路径再过 `check_rel_path` / `safe_repo_path` / symlink 逐段检查；`backup` 相对路径不得逃出备份目录；恢复后校验 sha256。
8. **引号路径**：Git C-style 引号按 `_unquote_c` 解码；未引号路径在首个空白处截断（与 patch 的取名词法一致），避免 manifest 与 patch 实际目标不一致。
9. **`apply` 的线程锁**用 `cleanup_if_unused=True`，线程不存在时不留下野 `.lock` 目录。
10. **verify 的 patch 调用**保持设计稿原文 `patch -p1 --batch --forward`。

## 5. 未完成 / 未验证项

- **`tests/test_engine_parity.py` 未改（不在本票白名单）——CI parity job 会因此变红**：parity 场景的 `test_cmd` 是恒绿命令（`python3 -c "print('verify ok')"`），在新 verify 语义（补丁前测试必须为红）下会走 `cannot_prove_fix` 并最终 escalate，`gate` / `auto_approve` / `reject_then_escalate` 三个场景的断言（`awaiting_approval` / `done` / 首次 `awaiting_approval`）会在装有 langgraph 的 CI 里失败。离线基线不受影响（该测试 skip）。建议后续票修法：parity 的 `COMPUTE_PY` + `TEST_PASS` 换成与 `tests/test_bugfix_loop.py` 相同的真红测试，`test_cmd` 改成真实测试命令（或给 parity 注入一个能修复缺陷的确定性 LLM 补丁）。
- 本机未安装 langgraph：`test_engine_parity` 与 `test_langgraph_engine_consistency` 仍是 skip；LangGraph 引擎下的 `verify`/`apply` 未实跑（`apply` 只读 `state.json`，不依赖引擎）。
- Windows 分支（`msvcrt` 锁、盘符路径）未验证（CI 只跑 ubuntu/macos，与 #01 相同）。
