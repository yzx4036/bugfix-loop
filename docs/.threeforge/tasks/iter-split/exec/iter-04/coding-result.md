# Iter-04 编码结果：跨平台支持（Windows + Linux）

任务书：`docs/.threeforge/tasks/win-linux/requirements.md`（F1-F6 / D1-D6）。
未做任何 git add/commit/push。

## 1. 改动清单（file:line）

### 源码（3 个文件）

| 位置 | 改动 |
|---|---|
| `src/bugfix_loop/tools.py:13` | 新增 `import sys`。 |
| `src/bugfix_loop/tools.py:65-67` | 新增 `find_patch()`：`shutil.which("patch")` 的薄封装（可 mock 的接缝）。 |
| `src/bugfix_loop/tools.py:70-97` | 新增 `patch_unavailable_reason()`：可用时返回 `None`；缺失时返回含 `sys.platform` 与分平台安装提示（Windows=Git for Windows 的 `usr/bin` / GNU patch；macOS=`xcode-select --install`；Linux=包管理器）的错误串。 |
| `src/bugfix_loop/nodes.py:21` | 从 `.tools` 引入 `patch_unavailable_reason`。 |
| `src/bugfix_loop/nodes.py:256-268` | `verify`：在缺陷测试确认为红之后、执行 `patch -p1 --batch --forward` 之前检测。缺失时返回 `verify_ok=False`、`attempts+1`、`verify_output` 含 `cannot prove fix: ...`、log 含 `cannot_prove_fix (patch unavailable)`，绝不落到 green。 |
| `src/bugfix_loop/runner.py:32` | 从 `.tools` 引入 `patch_unavailable_reason`。 |
| `src/bugfix_loop/runner.py:116` | 去掉 `# pragma: no cover`，改为平台注释 `# Windows branch: exercised by the windows-latest CI job`（D5）；`msvcrt` 实现本身未动。 |
| `src/bugfix_loop/runner.py:974-979` | `_apply_locked`：`_patch_commands` 判定为非 git 工作树时，`patch` 缺失直接 `ValueError("cannot apply patch: ...")`（fail closed，退出码 1）；git 后端（`git apply`）不受影响。 |

### CI

| 位置 | 改动 |
|---|---|
| `.github/workflows/ci.yml:14-24` | `test` 矩阵加 `windows-latest`，用 `exclude` 只保留 Python 3.12（D2）；其余版本仍由 ubuntu/macos 覆盖。 |
| `.github/workflows/ci.yml:30-32` | 测试步骤改为跨平台写法：`env: PYTHONPATH: src` + `run: python -m unittest discover -s tests -q`（原来的 `PYTHONPATH=src python3 ...` 是 bash 专属语法，Windows 默认 pwsh 会失败）。步骤名改为「skips are platform-dependent, see README」。 |

### 测试（3 个文件）

`tests/test_bugfix_loop.py`

| 位置 | 改动 |
|---|---|
| `:6-9` | 文档字符串保留 `python3` 示例并注明：POSIX 拼写，Windows 用 `python`；套件内子进程命令统一 `sys.executable`（D1）。 |
| `:21` | 新增 `import shutil`。 |
| `:54-58` | 新增 `requires_patch = unittest.skipUnless(shutil.which("patch"), ...)`（D4）。 |
| `:324`、`:452`、`:1016` | `test_cmd` 的 `python3` → `f'"{sys.executable}" ...'`（含 `-c` 形态；双引号在 sh 与 cmd.exe 下都成立）。 |
| `:165` | `_lock_is_held` 的 Windows 分支注释去掉「unverified」。 |
| `:766-773` | `test_resume_missing_thread_leaves_no_directory`：Windows 上锁文件打开时无法删除，改为断言「不留下 `state.json`」；POSIX 仍断言目录不存在。 |
| `:774-778`、`:811-815` | 两个「锁持有期间清理目录」的竞态用例加 `@unittest.skipIf(os.name == "nt", ...)`：Windows 上 unlink 打开的锁文件必失败，清理本就是 no-op（`_remove_unused_thread_dir` 文档已声明）。 |
| 其余 21 处 `@requires_patch` | 覆盖走到 verify 补丁应用/apply 的用例；`test_langgraph_engine_consistency` 叠加在原有 `skipUnless(HAS_LANGGRAPH)` 之下（仍只计 1 次 skip）。 |

`tests/test_engine_parity.py`

| 位置 | 改动 |
|---|---|
| `:15-18` | 文档字符串同上注明。 |
| `:23`、`:44-47` | `import shutil` + `requires_patch`。 |
| `:153`、`:228` | `test_cmd` 的 `python3` → `"{sys.executable}"`。 |
| `:290-291` | `test_engine_parity` 叠加 `@requires_patch`（其 5 个场景都会走 verify）。 |

`tests/test_patch_apply.py`

| 位置 | 改动 |
|---|---|
| `:3-6` | 文档字符串同上注明。 |
| `:40-44` | `requires_patch`（`shutil` 已在 import 列表）。 |
| `:97-107` | 新增 `_symlink_or_skip()`：Windows 需要 SeCreateSymbolicLinkPrivilege，创建失败即 skip（`target_is_directory` 在 POSIX 被忽略）。 |
| `:361`、`:456` | `test_cmd` 的 `python3` → `"{sys.executable}"`。 |
| `:328-338` | 新增 `PatchAvailabilityTests`：`shutil.which` 有值时 `None`；无值时错误串含平台、`patch`、`install`。 |
| `:385-406` | 新增 `test_verify_fails_closed_without_patch`：**PATH 遮蔽**（非 mock）后 verify 失败；断言缺陷测试命令已跑、`patch` 命令从未执行、log 为 `cannot_prove_fix`。 |
| `:1181-1206` | 新增 `test_apply_fails_closed_without_patch`（PATH 遮蔽，退出码 1、仓库未写、state 未 applied）与 `test_apply_git_backend_does_not_require_patch`（git 工作树即使探测说缺 patch 也能 `--write` 成功）。 |
| 其余 24 处 `@requires_patch` | 覆盖真实调用 `patch` 的解析对照、verify/apply/revert 用例；`test_create_mode_ignores_umask` 额外 `@skipIf(os.name == "nt", "POSIX mode bits...")`。 |

### README

| 位置 | 改动 |
|---|---|
| `README.md:40-50` | 新增「平台支持」：Linux/macOS/Windows 表格（CI 版本、锁实现）+ Windows 前提与已知限制（`patch`、`python` vs `python3`、锁文件不可删、POSIX 权限位）。 |
| `README.md:87` | 已知限制中「Windows 锁分支未在 CI 验证」→「由 windows-latest CI 真跑（3.12）」并补锁文件不可删的说明。 |
| `README.md:114` | 外部前提：明确 `patch` 缺失时 verify/apply 会明确失败，不会静默通过。 |

## 2. 命令读数

改动前基线（macOS，patch 可用）：

```
PYTHONPATH=src python3 -m unittest discover -s tests -q
Ran 112 tests ... OK (skipped=2)
```

改动后（macOS，patch 可用）：

```
PYTHONPATH=src python3 -m unittest discover -s tests -q
Ran 117 tests in 26.783s
OK (skipped=2)
```

patch 缺失模拟（`PATH` 只含一个放有 git 软链的目录，macOS 上等价于 Windows 无 patch 环境）：

```
PATH=<fakebin> PYTHONPATH=src <abs python3> -m unittest discover -s tests -q
Ran 117 tests in 15.155s
OK (skipped=46)
```

46 = 2（引擎相关基线）+ 20（test_bugfix_loop 的 patch 依赖）+ 24（test_patch_apply 的 patch 依赖），与装饰器数量逐一对应（`grep -c @requires_patch`：21/24/1，其中 2 个本来就因 HAS_LANGGRAPH 跳过）。

验收 grep：

```
grep -n "python3" tests/*.py
仅剩 3 处文档字符串示例 + 3 处说明文字；可执行代码中为 0。
```

CI YAML 用 ruby YAML 解析通过，矩阵为 `os=[ubuntu,macos,windows] × py[3.10,3.12,3.13]` 且 exclude 掉 windows 的 3.10/3.13。

新增 5 个用例：2 个 `patch_unavailable_reason`、1 个 verify fail-closed、2 个 apply（fail-closed + git 后端）。

## 3. 自决点

1. **fail-closed 检测位置**：verify 放在「缺陷测试已红」之后、真正执行 `patch` 之前（而不是一进入节点就检查）。这样 `no test_cmd`、`补丁前已绿` 两个短路仍不需要 `patch`，Windows 无 patch 时这两条语义不受影响；apply 只在非 git 后端检查，git 工作树继续用 `git apply`。
2. **skip 粒度**：逐用例 `@requires_patch`，不整类 skip。纯解析/纯校验用例（如伪造 `patch_files`、路径逃逸、delete/rename 拒绝）在 Windows 上仍然执行。
3. **`test_verify_failure_exhausts_budget` / `test_verify_failure_cli_exit_0` 不加 skip**：有 patch 时验证「补丁后仍红」，无 patch 时验证 fail-closed，两种平台最终都是 `status=failed`、`verify_ok=False`，断言不变；在 Windows 上正好覆盖 fail-closed 的成功路径。
4. **Windows 锁语义**：两个 unlink-while-locked 竞态用例在 Windows 必然失败（打开的锁文件不可删除），因此 `skipIf(os.name == "nt")`；缺失线程的 resume 用例改为平台分支断言，而不是整条 skip。
5. **symlink 用例**：不整条 skip，只在创建失败时 `skipTest`，保留有特权的 Windows runner 上的覆盖。
6. **`test_create_mode_ignores_umask`**：POSIX 权限位在 Windows 不存在，额外 skip。
7. **未动 `_apply_locked` 的 chmod/mode 校验**：超出任务书 §4 范围，按已知限制写入 README（见下）。

## 4. 预期 Windows CI 读数（真机由 CI 验证）

- `OK`；skipped = 2（引擎）+ 20 + 24（patch 依赖）+ 2（Windows 锁语义）= **48**（`patch` 不可用时）；若 runner 无 symlink 权限再 +2（至多 50）。若 Windows runner 自带 `patch`，则降到 **4**（±symlink）。
- `msvcrt` 分支由锁相关用例（超时、崩溃释放、非有限超时、apply 锁超时等）真实执行；`_LOCK_IMPL` 由 `test_lock_backend_selection` 在 Windows 上断言为 `msvcrt`。

## 5. 未完成项 / 已知限制

- windows-latest 真机未跑（本机 macOS），最终以 CI 结果为准。
- `apply --write` 对带 `new file mode` 的补丁在 Windows 上无法通过 mode 校验（`chmod` 只映射只读位）→ 会回滚并报错；已在 README 记为已知限制，未改代码（超出本任务书 §4 范围）。
- `bugfix-loop engine` 命令原本就没有独立用例；本次未新增（不在任务摘要要求的改动内），Windows 上的引擎选择由 `run` 类用例间接覆盖。
