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

# 修复轮 2（X1 Windows 并发 apply / X2 macOS 挂起）

输入：run 49838780576。Windows job 实读 `FAILED (failures=1, skipped=4)`，唯一失败仍是
`test_concurrent_applies_are_serialized` 的 manifest sha 断言；macOS 三个 job 各 15m1s 后失败，
日志丢失。

## X1 并发 apply 仍失败

根因（实证，不是并发）：

- manifest 里的 sha `5259d46a...` = `sha256(b"one\r\n")`，而测试期望的常量 `2c8b08da...` =
  `sha256(b"one\n")`。Windows 的文本模式写入把 `\n` 翻译成 `\r\n`，所以 manifest 记录的是
  **真实的原始字节**，错的只是测试里的 POSIX 常量。互斥本身没有失效。
- 票面三个怀疑点核对：① `_process_lock_for` 的 key = `normcase(abspath(path))`；`repo_lock_path`
  对两边都先 `resolve()`，主线程与 worker 得到同一路径 → 同一把锁（短名/大小写被 resolve+normcase 抹平）。
  ② `apply()` 在 `with file_lock(repo_lock_path(...))` 内调用 `_apply_locked`（runner.py:1118-1138），
  读状态→校验→备份→写入→回写状态整段都在 repo 锁内。③ `thread_lock` 按线程 id 加锁，确实不互斥两个
  worker；互斥由 repo 锁负责。

改动：

- `tests/test_patch_apply.py:1283,1337`：期望值改为 `hashlib.sha256((self.repo / "a.txt").read_bytes())`
  （写入后实测字节），断言 manifest 记录的是写入前内容。
- `tests/test_patch_apply.py:1286-1320`：把 `time.sleep(0.4); assertEqual(results, {})`（只能证明「没跑完」，
  慢机器上会假绿）换成 `entered` 探针：mock `_apply_locked` 记录进入临界区的线程；两个 worker 用
  `ready` Event 证明已到达起点，主线程持锁期间断言 `entered == []`。worker 线程 `daemon=True`，
  join 后断言不存活。
- `src/bugfix_loop/runner.py:53,262`：`file_lock` 的进程内 mutex 等待加 `_MAX_MUTEX_WAIT=3600s`
  上限（`threading.Lock.acquire` 对巨大有限值会 OverflowError，见 X2）。

判据读数：

- 未变异连跑 20 次：`runs=20 failures=0`（macOS）。
- 变异（`_process_lock_for` 每次返回新锁 + `_try_lock`/`_release_lock` no-op）连跑 20 次：
  `runs=20 failures=20`，失败在 `entered == []` 探针 → 去掉互斥必红。
- Windows 20 次与 CI 绿：待 CI 验证。

## X2 macOS 挂起

CI 证据：三个 macOS job 的 annotation 均为「The job was not acquired by Runner of type hosted
even after multiple attempts」，另有 GitHub 的 macOS arm64 容量提示。即 job 很可能根本没拿到
runner（基础设施排队），而不是测试挂起；日志丢失无法进一步证明。无法本地复现，按票面做防御性加固：

- ① Process 生命周期：`tests/test_bugfix_loop.py:930-946`（`test_concurrent_rejects_are_serialized`）
  改为 try/finally `kill()+join(5)`。全仓审计：其余每个 `ctx.Process` 块（test_bugfix_loop.py:672-692,
  701-715, 722-734, 758-781, 813-835, 850-873；test_patch_apply.py:1263-1274）都已有 finally kill+join。
- ② Thread：`tests/test_bugfix_loop.py:636`（mutex 用例）与 `tests/test_patch_apply.py:1309`
  （并发 apply）加 `daemon=True`；HTTP stub server 线程原本就是 daemon。
- ③ 等待上限审计：`_wait_for` 有 15/20s deadline；`_reject_worker` 的屏障有 15s deadline；
  `_acquire_lock` 与 mutex 都受 deadline 约束；`_coerce_timeout` 拒收 inf/nan/负数；所有 `join()` 均带
  超时；原 `start.wait()`（无上限）已随 X1 重写删除。
- ④ 同线程嵌套同一路径 mutex：审计无此用法。唯一一处是
  `test_non_finite_explicit_lock_timeout_still_expires`（test_bugfix_loop.py:899）有意在持锁线程再取
  同一路径，`threading.Lock` 不可重入 → 0.2s 后超时，测试期望的正是 TimeoutError，有上限。
- ⑤ 发现并修掉一个无上限/溢出点：`threading.Lock.acquire(timeout=1e308)` 会 OverflowError；
  `runner.py:53,262` 加 clamp，`tests/test_bugfix_loop.py:876-881` 新增
  `test_huge_finite_timeout_does_not_overflow`。

判据读数（macOS 本机）：

```
PYTHONPATH=src python3 -m unittest discover -s tests -q
Ran 120 tests in 26.893s
OK (skipped=2)
```

全量连跑 10 次：10/10 `OK (skipped=2)`（`TOTAL failures=0`）。

CI macOS 三个 job 恢复：待 CI 验证（若再次 15m 超时且 annotation 仍是 runner 未获取，则属基础设施而非代码）。
