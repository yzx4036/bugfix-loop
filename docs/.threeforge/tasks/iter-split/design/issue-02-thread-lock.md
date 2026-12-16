# 缺陷：线程状态读-改-写缺少跨进程文件锁

标签建议: bug, security
依赖: 无
规模: L（跨进程锁原语 + 3 个入口接入 + POSIX/Windows 分支 + 并发与崩溃测试）

## 背景

线程状态是全流程唯一的跨进程检查点，但并发访问没有互斥：

- 已知限制原文：「并发 resume 同一线程没有文件锁（`state.json` 单次写入是原子的，但「读-改-写」整体不互斥）」（实证：README.md:62；F6）。
- `save_state` 用同目录 `.tmp` + `os.replace`，只保证**单次写入**原子（实证：runner.py:148-164）。
- `resume` 是典型读-改-写：`load_state` → 改 `phase/attempts/verify_output` → `invoke` → `save_state`（实证：runner.py:228-262）。两个 resume 并发时后写者覆盖先写者，`attempts` 可能只加 1，人审结论也会丢。
- `run_task` 先检查目录非空再 `mkdir`（实证：runner.py:201-206），检查与创建之间有 TOCTOU 窗口（F13）。
- 线程 ID 长度约束落空：`THREAD_ID_MAX_LEN = 60` 只在 sanitize 时截断（实证：runner.py:24-26、runner.py:117-121），`validate_thread_id` 从不检查长度（实证：runner.py:54-65），显式超长 `--thread-id` 能创建超长路径。

## 目标

1. 同一线程的所有读-改-写入口（`run` / `resume`，后续 `apply`）串行化。
2. 纯读入口 `inspect` 不被阻塞，也不阻塞别人。
3. 锁等待有上限，超时给出明确错误并走既有退出码 1 契约（F11）。
4. 线程 ID 超长在入口被拒绝。

## 范围（做什么）

- `runner.py` 新增可复用锁原语 `file_lock(path, *, timeout)` 与薄封装 `thread_lock(home, thread_id, *, timeout=...)`（新增符号，待验证：`grep -rn "thread_lock\|file_lock" src` 当前无匹配）：
  - 锁文件 `<thread_dir>/.lock`（与 `state.json` 同目录；新增路径，待验证：持锁时文件存在、`inspect` 摘要不含它）。
  - POSIX：`fcntl.flock(fd, LOCK_EX | LOCK_NB)` 轮询；Windows：`msvcrt.locking`（待验证：当前 darwin 只能跑 fcntl 分支，Windows 分支见验收）。
  - 超时来自 `BUGFIX_THREAD_LOCK_TIMEOUT`（秒，默认 10）（待验证：`grep -rn BUGFIX_THREAD_LOCK_TIMEOUT src` 当前无匹配）。
  - 超时抛 `TimeoutError`，消息含线程 id 与锁文件路径。
- `resume`：把 `load_state` 到 `save_state` 的整段包进 `thread_lock`。
- `run_task`：把「目录非空检查 + `mkdir` + 首次 `save_state`」包进 `thread_lock`；非空判断排除 `.lock`（改 runner.py:201 的 `any(artifacts_dir.iterdir())`）。
- `inspect` 保持无锁纯读（实证：runner.py:265-279）。
- `validate_thread_id` 增加长度检查：超过 `THREAD_ID_MAX_LEN` 抛 `ValueError`（消息含上限），CLI `--thread-id` 经 `_thread_id` 自动走同一校验（实证：cli.py:31-35）。
- README.md:62 的已知限制改为「并发 resume 由线程锁串行化，超时见 `BUGFIX_THREAD_LOCK_TIMEOUT`」。
- `.lock` 不进 `artifacts`、不进 `state.json`、不出现在 `inspect` 摘要。

## 非目标（明确不做）

- 不做分布式锁 / 跨机器共享目录的锁语义（NFS 上的 flock 不保证）。
- 不改 `state.json` 的字段与 JSON 结构。
- 不改 `save_state` 的原子写实现（实证：runner.py:148-164 保持）。
- 不做锁的可观测性指标（日志一行 debug 即可）。
- 不承诺 Windows 分支已实测（见验收）。

## 验收判据

- [ ] 并发 reject（两进程都 reject）：预造 `awaiting_approval` 线程（`attempts=N`），两个子进程用**文件屏障**同步（各写 `ready-<i>`，等两个都在才继续），分别执行 `resume --reject r0` / `--reject r1`；reject 时把含 reason 的事件追加到 `log`（append-only，实证：state.py:56 为 `operator.add` 归约；`reject_reason` 继续只表示最新一次决定）。断言最终 `attempts == N + 2`，且最终 `log` 各且仅各含一条 `r0`、`r1`；串行两次 reject 与屏障并发两次 reject 两种场景都断言 `attempts == N + 2`。
- [ ] 反例证明（证测试真能抓竞态）：在**未加锁实现**（本票改动前）上连跑上述并发用例 20 次，至少 1 次红并记录失败输出；加锁后同用例连跑 20 次全绿。若 20 次全绿，说明用例抓不住竞态，必须加宽屏障/窗口后重来。
- [ ] `inspect` 在锁被持有时 1s 内返回（纯读不加锁）。
- [ ] `run` 对已存在非空线程目录仍报错（F13，语义不变），且目录里只有 `.lock` 时不算非空。
- [ ] 崩溃恢复：持锁进程被 `SIGKILL` 后，下一次 `resume` 能获得锁（操作系统释放），无残留死锁（待验证：`multiprocessing.Process` + `os.kill` 集成测试）。
- [ ] 线程 ID 长度：61 字符 → `ValueError`；60 字符 → 通过；CLI `--thread-id <61 字符>` → 退出 1，stderr 含上限（实证：runner.py:24-26 常量为 60）。
- [ ] 基线不回归：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → `OK` 且 skipped 数等于预期（#06 前 1，#06 后 2）（F10，R4/R5）。
- [ ] `inspect` / `run` / `resume` 的 stdout JSON 字段集合不变（F11，实证：runner.py:29-40）。
- [ ] Windows 分支：实现 `msvcrt` 路径并声明「**未在 CI 验证**」——#01 的 CI 矩阵只跑 ubuntu/macos，不得暗示已被覆盖；仅以分支选择单测 + Windows 手跑待验证。

## 实施提示

- 落点：`src/bugfix_loop/runner.py`（锁原语 + resume/run_task 接入）、`README.md:62`、`tests/test_bugfix_loop.py`（新增用例）。
- 陷阱：`os.replace` 在 Windows 上若目标文件被另一进程打开会失败；锁必须覆盖整个读-改-写，而不是只包 `save_state`。
- 陷阱：并发必须用 `multiprocessing` 或 `subprocess` 起真进程，`threading` 验证不了跨进程语义。
- 陷阱：锁文件放在线程目录内，`run_task` 首次建目录时 `.lock` 会让目录变「非空」；非空判断必须排除 `.lock`。
- 陷阱：后续 #05 会先取线程锁再取 repo 锁，顺序必须固定，避免死锁。
- 陷阱：并发用例的夹具必须满足 #07 的红→绿前提（缺陷测试在原代码上红、MockLLM 补丁后绿），否则 rework 后 verify 会额外消耗 attempts，`N + 2` 断言不成立。
- 相关测试位置：`test_existing_thread_dir_rejected`（实证：tests/test_bugfix_loop.py:187）、`test_resume_requires_gate`（:166）可作模板。

建议索引: 线程并发锁与 TOCTOU → 墨典:_KnowledgeBase/memory/ 下并发安全条目#文件锁
