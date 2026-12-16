# 最后一轮窄复核 rev2：N1 修复

## 定案建议

**adjust** — N1 只修住了 `os.open(.lock)` 遇父目录消失的窗口，`mkdir(exist_ok=True)` 与空目录清理之间仍可泄漏 `FileExistsError`，未满足“取得同一逻辑锁或按有限 deadline 抛 `TimeoutError`”。

## N1 核对

**部分修。**

- 已修部分：`_acquire_lock` 已把父目录创建放进重试循环，并在 `os.open(.lock)` 遇到 `FileNotFoundError` 时按同一 deadline 重试：`src/bugfix_loop/runner.py:154-177`；旧 inode 仍在取锁后复核：`src/bugfix_loop/runner.py:178-204`。现有确定性用例停在 `mkdir` 完成、`os.open` 之前并触发清理：`tests/test_bugfix_loop.py:643-674`。本次连同初始化等待、缺失线程清理共实跑 **3/3 通过**（1.691s）。
- 未修部分：`path.parent.mkdir(parents=True, exist_ok=True)` 位于异常归一化的 `try` 之外：`src/bugfix_loop/runner.py:165-169`。当取锁者的 `mkdir` 已收到 `EEXIST`、但 `pathlib` 尚未完成 `is_dir()` 确认时，持锁清理者可在 `src/bugfix_loop/runner.py:224-244` 删除 `.lock` 并 `rmdir`；随后取锁者从 `mkdir(exist_ok=True)` 直接泄漏 `FileExistsError`，不会进入 `os.open` 的重试。
- 本次确定性屏障实跑读数：`directory_exists_after_cleanup=False`、`worker_alive=False`、`worker_outcome=["FileExistsError: [Errno 17] File exists: '.../mkdir-exists-race'"]`。因此取锁者既未取得同一逻辑锁，也未按 `timeout=0.5s` 抛 `TimeoutError`。
- 回归读数：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → **Ran 52 tests，OK（skipped=1）**；`git diff --check` → 通过。现有测试 `tests/test_bugfix_loop.py:643-674` 只覆盖“`mkdir` 已返回后再删目录”，没有覆盖上述 `mkdir` 内部的 `EEXIST`/`rmdir` 窗口。

## 新阻断

无。当前唯一批次级阻断仍是 N1 的残余窗口；本轮未重审 F1～F5。

## 一行总评

N1 原 `FileNotFoundError` 复现窗口已修，但相邻 `mkdir` 竞态仍可泄漏非 deadline 异常，当前定案为 **adjust（1 条阻断）**。
