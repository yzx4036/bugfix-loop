# Iter-04 修复轮记录（Windows CI 真机）

输入：`/private/tmp/opencode/ci-win-failed.log`（windows-latest / py3.12）。
实读：`FAILED (failures=7, skipped=5)`。日志中 `skipped=5` 说明该 runner **自带 `patch`**
（2 个引擎 skip + 2 个 Windows 锁语义 skip + 当时的 `test_create_mode_ignores_umask` skip），
因此上一轮「Windows 无 patch」的预期不成立；本文件按实际读数记录。
7 个失败按票面归并：W1 覆盖 5 个（`test_create_then_revert_removes_file_and_dirs`、
`test_space_path_create_roundtrip`、`test_restore_temp_file_unique_on_{revert,rollback,restore_error}`），
W2 一个（`test_corrupted_backup_blocks_revert`），W3 一个（`test_concurrent_applies_are_serialized`）。

## W1 mode 语义（Windows）

- `src/bugfix_loop/runner.py:630-642`：新增 `_mode_matches(path, mode)`。POSIX 比较完整
  `S_IMODE`；Windows 只比较只读位（`S_IWRITE`），因为 `chmod` 在 Windows 上只映射只读标志，
  `stat` 返回合成 mode（可写 0o666 / 只读 0o444）。
- `src/bugfix_loop/runner.py:1077-1085`（`_apply_locked`）：落地 mode 仍是 `os.chmod(target, expected)`
  （Windows 上即 0o644/0o755→可写、0o444→只读的映射），复核改用 `_mode_matches`，不再因
  Windows 无法表达完整 mode 而误报 `failed to set mode`。
- `src/bugfix_loop/runner.py:885`（`_restore_file`）：恢复临时文件的 mode 复核同样改用 `_mode_matches`。
- `tests/test_patch_apply.py:652-660`：`ApplyTestBase.assert_mode()`；Windows 比较只读位，POSIX 比较完整 mode。
- `tests/test_patch_apply.py:962`：`assert_user_restore_files_intact` 改用 `assert_mode`（修 438 != 416）。
- `tests/test_patch_apply.py:1125,1153-1154`：`test_create_mode_ignores_umask` 去掉整条
  `skipIf(nt)`，mode 断言改走 `assert_mode`，核心行为（plain/git 后端、umask、revert）在 Windows 继续跑。
- `tests/test_patch_apply.py:669-684`：新增 `test_mode_matches_compares_readonly_bit_on_windows`，
  用 `mock.patch.object(runner_mod.os, "name", "nt")` + mock `_file_mode` 离线验证 Windows 分支
  （0o666 对 0o644/0o755 通过、对 0o444 失败；0o444 对 0o444 通过、对 0o644 失败）。
- `README.md:53`：已知限制改为「Windows 只断言只读位」。

判据读数：macOS 全量绿（见下）；Windows 5 个用例 —— 待 CI 验证。

## W2 路径规范化（8.3 短名）

- `src/bugfix_loop/runner.py:1091-1093`：`state["backup_dir"]` 落盘改为 `str(backup_dir.resolve())`
  （对外输出的路径规范化；`_revert_locked` 本来就 resolve 后使用）。
- `tests/test_patch_apply.py:935`：`assertIn(str(bad), err)` → `assertIn(str(bad.resolve()), err)`，
  期望值与错误信息按同一规范化比较（Windows 临时目录是 `RUNNER~1` 短名）。

判据读数：macOS 上该用例绿；Windows `test_corrupted_backup_blocks_revert` —— 待 CI 验证。

## W3 并发 apply 互斥

调查结论（按票面三个怀疑点核对代码）：

1. `_same_inode`：`os.stat`/`os.fstat` 在 Windows 用 `st_dev`+`st_ino`（文件索引），即使不可用也只会
   退化为「恒真」，不会造成互斥失效；且它只影响 `_acquire_lock` 的重试，不授予锁。
2. cleanup：只有带 `cleanup_if_unused` 的线程锁会删除锁文件；repo 级锁不经过 `_remove_unused_thread_dir`。
3. 真正的缺口：OS advisory lock 不是进程内互斥。`flock` 按 open file description，
   而 Windows `msvcrt` 字节区间锁按句柄授予；同一进程两个线程各开一个 fd 时不能保证互斥。
   `test_concurrent_applies_are_serialized` 用线程（不是进程），所以在 Windows 上两个 apply 重叠。

修法（平台无关）：

- `src/bugfix_loop/runner.py:158-178`：每路径一个 `threading.Lock`（`_process_lock_for`，键为
  `normcase(abspath(path))`，Windows 大小写不敏感）。
- `src/bugfix_loop/runner.py:243-270`（`file_lock`）：先取进程内互斥量（共享同一 deadline），
  再取 OS 锁；释放顺序为 OS 锁 → 互斥量。POSIX 语义不变（多一层同路径互斥）。
- `tests/test_bugfix_loop.py:615-640`：新增
  `test_file_lock_serialises_threads_even_without_os_lock`：把 `_try_lock`/`_release_lock` 变异为
  no-op（模拟 Windows 上 OS 锁不排除同进程线程），第二个线程必须在 0.2s 后超时。

判据读数：

- macOS 单用例连跑 20 次：`runs=20 failures=0`。
- 变异验证（同一用例，`_process_lock_for` 变异为每次返回新锁）：
  `AssertionError: Lists differ: ['acquired'] != ['timeout']` → 无互斥时必红。
- Windows 上该用例连跑 20 次 —— 待 CI 验证。

## 附带（非失败项）

- `tests/test_bugfix_loop.py:130-135`：stub LLM server 的 `wfile.write` 捕获追加
  `ConnectionAbortedError`（Windows `WinError 10053`），消除日志中的线程异常堆栈。

## 命令读数（macOS 本机）

```
PYTHONPATH=src python3 -m unittest discover -s tests -q
Ran 119 tests in 26.083s
OK (skipped=2)
```

patch 缺失模拟（PATH 遮蔽，仍用于验证 fail-closed 不回归）：

```
Ran 119 tests in 17.200s
OK (skipped=46)
```

## 待 CI 验证 / 未完成项

- windows-latest 真机读数：W1（5 个用例）、W2（1 个）、W3（1 个，建议连跑）全部标注待 CI 验证。
- 下一轮 Windows skip 预期：`skipped=4`（2 引擎 + 2 锁语义；`test_create_mode_ignores_umask` 不再 skip）。
- `_restore_file` 在 Windows 上对只读目标 `os.replace` 可能失败：本轮未涉及，未处理。
