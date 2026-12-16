# 缺陷：线程状态持久化健壮性（跨进程文件锁 + 失败快照）

标签建议: bug, security, enhancement
依赖: 无
规模: XL（由两张 L 合并：锁原语 + 3 入口接入 + 快照边界 + 错误分类 + 双 provider 测试；R7）

## 背景

线程状态是全流程唯一的跨进程检查点，但并发访问没有互斥、失败时又不落盘：

- 已知限制原文：「并发 resume 同一线程没有文件锁（`state.json` 单次写入是原子的，但「读-改-写」整体不互斥）」（实证：README.md:62；F6）。
- `save_state` 用同目录 `.tmp` + `os.replace`，只保证**单次写入**原子（实证：runner.py:148-164）。
- `resume` 是典型读-改-写：`load_state` → 改 `phase/attempts/verify_output` → `invoke` → `save_state`（实证：runner.py:228-262）；并发时后写者覆盖先写者。
- `run_task` 先检查目录非空再 `mkdir`（实证：runner.py:201-206），存在 TOCTOU 窗口（F13）。
- 线程 ID 长度约束落空：`THREAD_ID_MAX_LEN = 60` 只在 sanitize 时截断（实证：runner.py:24-26、runner.py:117-121），`validate_thread_id` 从不检查长度（实证：runner.py:54-65）。
- 失败不落盘：`run_task` / `resume` 都在 `graph.invoke` 成功后才首次 `save_state`（实证：runner.py:218-225、runner.py:243-262），异常穿到 CLI 最外层（实证：cli.py:107-112），本次运行的状态与人审决定全部丢失。
- 终止路径现稿无效：`phase` 只在 entry 路由时读一次（T2，实证：nodes.py:67-73、graph.py:49-54），节点内改 `phase=finalize` 不会跳到 finalize。
- LLM 层：超时写死（实证：llm.py:123、llm.py:161；F9）、一次 `urlopen` 失败即抛出（实证：llm.py:149、llm.py:183）、无错误分类、无观测。

## 目标

1. 同一线程的所有读-改-写入口（`run` / `resume`，后续 `apply`）串行化；`inspect` 纯读不被阻塞；锁等待有上限，超时走退出码 1 契约（F11）。
2. 线程 ID 超长在入口被拒绝。
3. LLM 超时与重试次数可由环境变量调整，默认超时保持 120s 不倒退。
4. 瞬时错误自动重试并退避；永久错误立即失败且信息明确。
5. `get_llm` / `build_graph` / `graph.invoke` 任一失败时线程状态仍落盘为失败快照；退出码分类与 README 契约一致。

## 范围（做什么）

### A. 线程锁（runner.py）

- 新增可复用锁原语 `file_lock(path, *, timeout)` 与薄封装 `thread_lock(home, thread_id, *, timeout=...)`（新增符号，待验证：`grep -rn "thread_lock\|file_lock" src` 当前无匹配）：
  - 锁文件 `<thread_dir>/.lock`（与 `state.json` 同目录；新增路径，待验证：持锁时文件存在、`inspect` 摘要不含它）。
  - POSIX：`fcntl.flock(fd, LOCK_EX | LOCK_NB)` 轮询；Windows：`msvcrt.locking`（待验证：当前 darwin 只能跑 fcntl 分支）。
  - 超时来自 `BUGFIX_THREAD_LOCK_TIMEOUT`（秒，默认 10）（待验证：`grep -rn BUGFIX_THREAD_LOCK_TIMEOUT src` 当前无匹配）。
  - 超时抛 `TimeoutError`，消息含线程 id 与锁文件路径。
- `resume`：把 `load_state` 到 `save_state` 的整段包进 `thread_lock`。
- `run_task`：把「目录非空检查 + `mkdir` + 首次 `save_state`」包进 `thread_lock`；非空判断排除 `.lock`（改 runner.py:201 的 `any(artifacts_dir.iterdir())`）。
- `inspect` 保持无锁纯读（实证：runner.py:265-279）。
- `validate_thread_id` 增加长度检查：超过 `THREAD_ID_MAX_LEN` 抛 `ValueError`（消息含上限），CLI `--thread-id` 经 `_thread_id` 自动走同一校验（实证：cli.py:31-35）。
- README.md:62 的已知限制改为「并发 resume 由线程锁串行化，超时见 `BUGFIX_THREAD_LOCK_TIMEOUT`」。
- `.lock` 不进 `artifacts`、不进 `state.json`、不出现在 `inspect` 摘要。

### B. LLM 层（llm.py）

- 新增错误类型（均继承 `LLMError`，带 `provider` / `status` / `attempts`；新增符号，待验证：`grep -rn "LLMTransientError\|LLMPermanentError\|LLMResponseError" src` 当前无匹配）：
  - `LLMTransientError`：408/425/429/500/502/503/504、`URLError`、socket 超时、连接重置。
  - `LLMPermanentError`：400/401/403/404/422。
  - `LLMResponseError`：响应不是 JSON、缺 `choices[0].message.content` / `content[].text` 等结构错误。
- 抽公共 `_post_with_retry(req, timeout, *, provider, decoder)`：
  - `BUGFIX_LLM_MAX_RETRIES`（默认 2）、`BUGFIX_LLM_TIMEOUT`（秒，默认 120）（待验证：`grep -rn "BUGFIX_LLM_MAX_RETRIES\|BUGFIX_LLM_TIMEOUT" src` 当前无匹配）。
  - 指数退避 `min(8, 0.5 * 2**attempt)` 加少量抖动；429 带 `Retry-After` 时以它为准（上限 8s）。
  - 只有 `LLMTransientError` 重试；永久错误与响应错误不重试。
- `get_llm()` 读取环境变量并传给两个 provider（实证：llm.py:192-214）。
- README「LLM 配置」表补两行环境变量（实证：README.md:68-74）。

### C. 失败快照与退出码（runner.py / cli.py）

退出码分类（票面契约）：

| 失败类别 | 例子 | state 落盘 | CLI 退出码 |
|---|---|---|---|
| 运行错误 | 401/403、配置错误、非法 provider、URL 错误、网络不可达 | `status="failed"` 快照 + `log` 错误行 | **1** |
| 任务域失败 | verify 超预算、review fail 超预算 | 图自己写 `status="failed"` | **0** |
| 成功 | gate / done | 正常 | 0 |

依据：README.md:53（T6）只把「成功执行」给 0；401/配置错误属于运行错误，不得改成 0。

- `run_task` / `resume` 在 state/thread 已初始化之后，把 `get_llm → build_graph → graph.invoke` 整段包进同一个 `try/except Exception` 快照边界（实证：runner.py:208-220、runner.py:237-260；T10）：
  - 异常时构造失败快照 `{**state, "status": "failed", "log": [...旧 log, f"invoke_error: {type(exc).__name__}: {exc}"]}`（pre-invoke 的配置 / 非法 provider 错误同用该格式，保留原始异常），调 `save_state` 后**原样 re-raise**（退出码仍由 CLI 决定）。
  - `save_state` 本身再失败时用 `try/except` 接住并写 stderr，不能掩盖原始异常。
- **票内硬约束（原两票的收口项）**：快照边界的 `try` 必须位于 `thread_lock` 之内，即失败快照的 `save_state` 在持锁区间完成。
- 不做节点内 `phase=finalize`（无效，T2）。
- 重试只在 LLM 层，runner 不重试。

## 非目标（明确不做）

- 不做分布式锁 / 跨机器共享目录的锁语义（NFS 上的 flock 不保证）。
- 不改 `state.json` 的字段与 JSON 结构；不改 `save_state` 的原子写实现（实证：runner.py:148-164 保持）。
- 不做锁的可观测性指标（日志一行 debug 即可）。
- 不承诺 Windows 锁分支已实测（见验收）。
- 不做多 provider 自动切换 / 负载均衡；不做流式输出；不改 `mock` 的确定性输出（实证：llm.py:52-109）。
- 不改 CLI 契约与 JSON 字段（F11）；不做 token 计费统计。
- 不从失败快照自动恢复（快照可被 `inspect` 读取，恢复策略另议）。

## 验收判据

- [ ] 并发 reject（两进程都 reject）：预造 `awaiting_approval` 线程（`attempts=N`），两个子进程用**文件屏障**同步（各写 `ready-<i>`，等两个都在才继续），分别执行 `resume --reject r0` / `--reject r1`；reject 时把含 reason 的事件追加到 `log`（append-only，实证：state.py:56 为 `operator.add` 归约；`reject_reason` 继续只表示最新一次决定）。断言最终 `attempts == N + 2`，且最终 `log` 各且仅各含一条 `r0`、`r1`；串行两次 reject 与屏障并发两次 reject 两种场景都断言 `attempts == N + 2`。
- [ ] 反例证明（证测试真能抓竞态）：在**未加锁实现**（本票改动前）上连跑上述并发用例 20 次，至少 1 次红并记录失败输出；加锁后同用例连跑 20 次全绿。若 20 次全绿，说明用例抓不住竞态，必须加宽屏障/窗口后重来。
- [ ] `inspect` 在锁被持有时 1s 内返回（纯读不加锁）。
- [ ] `run` 对已存在非空线程目录仍报错（F13，语义不变），且目录里只有 `.lock` 时不算非空。
- [ ] 崩溃恢复：持锁进程被 `SIGKILL` 后，下一次 `resume` 能获得锁（操作系统释放），无残留死锁（待验证：`multiprocessing.Process` + `os.kill` 集成测试）。
- [ ] 线程 ID 长度：61 字符 → `ValueError`；60 字符 → 通过；CLI `--thread-id <61 字符>` → 退出 1，stderr 含上限（实证：runner.py:24-26 常量为 60）。
- [ ] Windows 锁分支：实现 `msvcrt` 路径并声明「**未在 CI 验证**」——CI 矩阵只跑 ubuntu/macos，不得暗示已被覆盖；仅以分支选择单测 + Windows 手跑待验证。
- [ ] 新增测试（`http.server` 本地桩，不联网）：第一次 500、第二次 200 → `complete` 成功，桩记录到 2 次请求；OpenAI 与 Anthropic 两种响应分别参数化。
- [ ] 新增测试：429 + `Retry-After: 0` → 重试后成功；退避函数可注入，测试不真睡。
- [ ] 新增测试：401 → 立即抛 `LLMPermanentError`，桩只收到 1 次请求。
- [ ] 新增测试：一直超时 → 抛 `LLMTransientError`，`attempts == max_retries + 1`。
- [ ] 新增测试：响应体 `not-json` → 抛 `LLMResponseError`，不重试。
- [ ] 新增测试：`BUGFIX_LLM_MAX_RETRIES=0` → 只请求 1 次。
- [ ] 新增测试：注入总抛 `LLMTransientError` 的桩 LLM 跑 `run` → `state.json` 存在、`status == "failed"`、`log` 含 `invoke_error`、CLI 退出码 **1**、stdout 为空、stderr 无 `Traceback`。
- [ ] 新增测试：有效 task + `BUGFIX_LLM_PROVIDER=bogus` 跑 `run` → CLI 退出码 **1**、stdout 为空、stderr 无 `Traceback`，且 `state.json` 存在、`status == "failed"`、`log` 含原始异常（`get_llm` 抛错仍被快照边界捕获）。
- [ ] 故障桩只被调用 `max_retries + 1` 次，后续节点零调用（计数器断言）。
- [ ] 任务域失败不回归：verify 超预算用例（实证：tests/test_bugfix_loop.py:206-215）仍退出 0 且 `status == "failed"`。
- [ ] 401 与 invoke 内异常同口径：退出码 1、stdout 为空、stderr 无 `Traceback`、`state.json` 为 `status == "failed"` 的失败快照。
- [ ] 快照与锁的集成：在持锁区间内注入 invoke 异常 → 快照落盘后锁才释放（可用锁文件探针或 monkeypatch `save_state` 记录调用时的持锁状态）。
- [ ] 基线不回归：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → `OK` 且 skipped 数等于预期（#02 前 1，#02 之后含 parity 模块则为 2；F10，R4/R5）。
- [ ] `inspect` / `run` / `resume` 的 stdout JSON 字段集合不变（F11，实证：runner.py:29-40）。

## 实施提示

- 落点：`runner.py:148-262`（锁原语 + resume/run_task 接入 + 快照边界）、`llm.py:123-214`、`cli.py:107-112`（退出码）、`README.md:62,68-74`、`tests/test_bugfix_loop.py`。
- 陷阱：`os.replace` 在 Windows 上若目标文件被另一进程打开会失败；锁必须覆盖整个读-改-写，而不是只包 `save_state`。
- 陷阱：并发必须用 `multiprocessing` 或 `subprocess` 起真进程，`threading` 验证不了跨进程语义。
- 陷阱：锁文件放在线程目录内，`run_task` 首次建目录时 `.lock` 会让目录变「非空」；非空判断必须排除 `.lock`。
- 陷阱：后续补丁票会先取线程锁再取 repo 锁，顺序必须固定，避免死锁。
- 陷阱：并发用例的夹具必须满足补丁验证票的红→绿前提（缺陷测试在原代码上红、MockLLM 补丁后绿），否则 rework 后 verify 会额外消耗 attempts，`N + 2` 断言不成立。
- 陷阱：`HTTPError` 本身是文件对象，先 `exc.read()` 再分类，关闭后不要复用。
- 陷阱：退避要可注入（模块级符号），否则测试真睡。
- 陷阱：快照里含 `_llm`，`save_state` 会剔除以 `_` 开头的键（实证：runner.py:150-153），无需手动清理。
- 相关测试位置：`test_existing_thread_dir_rejected`（实证：tests/test_bugfix_loop.py:187）、`test_resume_requires_gate`（:166）、`FailingReviewLLM`（:153-164）。

建议索引: 线程并发锁与失败快照 → 墨典:_KnowledgeBase/memory/ 下并发安全条目#文件锁
