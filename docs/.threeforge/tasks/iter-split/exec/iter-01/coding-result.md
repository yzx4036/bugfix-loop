# 编码结果：迭代 #01 线程状态持久化健壮性（跨进程文件锁 + 失败快照）

> 任务书：`exec/iter-01/task-brief.md` · 权威需求：`design/issue-01-thread-state-robustness.md`
> 结论：§范围 A/B/C 全部落地，§验收判据逐条有测试；基线 `OK (skipped=1)`；变异检查 4 组全部抓到缺陷。

## 1. 改动文件（file:line 级）

### `src/bugfix_loop/runner.py`（446 行）

| 位置 | 改动 |
|---|---|
| runner.py:31,34 | 新增常量 `LOCK_FILENAME = ".lock"`、`DEFAULT_THREAD_LOCK_TIMEOUT = 10.0` |
| runner.py:62-78 | `validate_thread_id` 增加长度检查：> `THREAD_ID_MAX_LEN`(60) 抛 `ValueError`，消息含实际长度与上限 |
| runner.py:89-90 | 新增 `thread_lock_path(home, thread_id)` = `<thread_dir>/.lock` |
| runner.py:99-124 | 锁后端分支：`os.name == "nt"` → `msvcrt.locking(LK_NBLCK/LK_UNLCK, 1)`（`_LOCK_IMPL = "msvcrt"`，未在 CI 验证）；POSIX → `fcntl.flock(LOCK_EX|LOCK_NB / LOCK_UN)`（`_LOCK_IMPL = "fcntl"`） |
| runner.py:127-136 | `_thread_lock_timeout()`：读 `BUGFIX_THREAD_LOCK_TIMEOUT`，缺省/非法/负数回退 10s |
| runner.py:139-169 | 新增 `file_lock(path, *, timeout)`：非阻塞轮询（10ms 起指数到 200ms 封顶），超时抛 `TimeoutError`（消息含路径）；进程死亡由 OS 释放 |
| runner.py:172-190 | 新增 `thread_lock(home, thread_id, *, timeout=None)`：薄封装；超时 `TimeoutError` 消息含线程 id 与锁文件路径 |
| runner.py:241-244 | `new_thread_id` 为固定长度后缀（`-stamp-uuid8`）预留预算，保证生成 id ≤ 60 |
| runner.py:286-297 | `_thread_not_found` 抽出；`load_state` 复用；`resume` 在加锁前预检存在性（不产生野目录） |
| runner.py:309-327 | 新增 `_failed_snapshot` / `_save_failure_snapshot`（快照 save 再失败只写 stderr，不掩盖原始异常） |
| runner.py:330-382 | `run_task`：整个流程包进 `thread_lock`；非空检查排除 `.lock`；初始 state 先落盘；`get_llm → build_graph → invoke(含 auto-approve 二次 invoke)` 包进 `try/except Exception` 快照边界（try 在锁内），异常时落 `status="failed"` + `invoke_error: <Type>: <msg>` 后原样 re-raise |
| runner.py:385-434 | `resume`：`load_state → 改 phase/attempts/verify_output/log → invoke → save_state` 整段包进 `thread_lock`；同一边界 + 快照；reject 追加含 reason 的 log 事件（append-only），`reject_reason` 仍只存最新值 |

### `src/bugfix_loop/llm.py`（411 行）

| 位置 | 改动 |
|---|---|
| llm.py:64-65 | `DEFAULT_LLM_TIMEOUT = 120.0`、`DEFAULT_LLM_MAX_RETRIES = 2` |
| llm.py:68-70 | 瞬时状态集 {408,425,429,500,502,503,504}、永久状态集 {400,401,403,404,422} |
| llm.py:73 | `_sleep = time.sleep`：测试注入点（不真睡） |
| llm.py:76-95 | `LLMError(RuntimeError)`（带 `provider/status/attempts`）+ `LLMTransientError` / `LLMPermanentError` / `LLMResponseError` |
| llm.py:98-121 | `_env_number`、`llm_timeout()`、`llm_max_retries()`：读 `BUGFIX_LLM_TIMEOUT` / `BUGFIX_LLM_MAX_RETRIES`，非法回退默认 |
| llm.py:117-127 | `_backoff_delay(attempt, retry_after)`：`min(8, 0.5*2**attempt)+抖动`；429 带 `Retry-After` 时以其为准（0..8 截断） |
| llm.py:129-142 | `_classify_status`（未列出的状态：5xx→瞬时，其余→永久）与 `_annotate` |
| llm.py:144-197 | 公共 `_post_with_retry(req, timeout, *, provider, decoder)`：HTTPError 先 `read()` 再分类/关闭；仅瞬时错误重试；超时/连接重置/`URLError`/`HTTPException` 归一为瞬时；响应错误不重试 |
| llm.py:199-230 | `_decode_openai`（`choices[0].message.content`）与 `_decode_anthropic`（`content[].text`），结构错误抛 `LLMResponseError` |
| llm.py:297-341 | `OpenAICompatLLM` 改走 `_post_with_retry`；`timeout` 默认 120 |
| llm.py:341-384 | `AnthropicLLM` 改走 `_post_with_retry`；新增 `base_url` 关键字（默认 `ANTHROPIC_BASE_URL`）供本地桩测试 |
| llm.py:386-411 | `get_llm()` 读 `llm_timeout()` 并传给两个 provider；provider 行为与默认值不变 |

### `README.md`

- README.md:62 已知限制改为「线程锁串行化 + `BUGFIX_THREAD_LOCK_TIMEOUT` + inspect 纯读 + NFS 不保证 + Windows 分支未在 CI 验证」。
- README.md:74-75 「LLM 配置」表新增 `BUGFIX_LLM_TIMEOUT`、`BUGFIX_LLM_MAX_RETRIES` 两行。

### `tests/test_bugfix_loop.py`（281 → 816 行，21 → 44 个测试）

新增模块级辅助：`_StubHandler` + `stub_llm_server`（http.server 本地桩，计数/计划回放/延迟）、`_wait_for`、`_lock_is_held`（第二 fd flock 探针）、`_hold_lock_worker` / `_reject_worker`（spawn 真进程）、`_AlwaysTransientLLM`。

| 验收判据 | 测试（行号） |
|---|---|
| 并发 reject attempts == N+2，log 各含一次 r0/r1（串行 + 文件屏障并发） | `test_serial_rejects_accumulate_attempts`(:533)、`test_concurrent_rejects_are_serialized`(:547) |
| inspect 持锁时 1s 内返回 | `test_inspect_not_blocked_by_lock`(:487) |
| run 仍拒绝非空目录；只有 `.lock` 不算非空 | 既有 `test_existing_thread_dir_rejected`(:317) + `test_run_allows_thread_dir_with_only_lock_file`(:435) |
| SIGKILL 后锁可再获取 | `test_lock_released_after_crash`(:508) |
| 线程 ID 60 通过 / 61 ValueError / CLI 61 → 退出 1 且 stderr 含上限 | `test_thread_id_length_limit`(:397)、`test_cli_rejects_overlong_thread_id`(:409)、`test_generated_thread_id_respects_limit`(:404) |
| Windows 分支选择单测 | `test_lock_backend_selection`(:431) |
| 500→200 成功，桩收到 2 次；OpenAI/Anthropic 参数化 | `test_retry_on_500_then_success`(:685) |
| 429 + Retry-After: 0 → 重试成功、退避可注入不真睡 | `test_retry_after_header_is_honoured`(:704) |
| 401 立即 `LLMPermanentError`，桩只 1 次 | `test_401_fails_fast_without_retry`(:718) |
| 一直超时 → `LLMTransientError`，attempts == max_retries+1 | `test_timeout_exhausts_retries`(:729) |
| `not-json` → `LLMResponseError` 不重试 | `test_invalid_json_response_is_not_retried`(:747) |
| `BUGFIX_LLM_MAX_RETRIES=0` → 只请求 1 次 | `test_max_retries_zero_single_request`(:756) |
| 总抛瞬时错误的桩 → 快照 failed + invoke_error + 退出 1 + stdout 空 + stderr 无 Traceback + 桩仅 1 次调用 | `test_invoke_failure_writes_snapshot_and_exits_1`(:579) |
| bogus provider → 退出 1 + 快照含原始异常 | `test_unknown_provider_snapshot_and_exit_1`(:599) |
| 401 与 invoke 异常同口径 | `test_http_401_snapshot_and_exit_1`(:618) |
| 快照落盘时锁仍被持有 | `test_failure_snapshot_is_saved_while_lock_is_held`(:649) |
| 任务域失败不回归（CLI 退出 0） | `test_verify_failure_cli_exit_0`(:665)（+ 既有 `test_verify_failure_exhausts_budget`） |
| stdout JSON 字段集合不变（F11） | `test_result_and_inspect_field_sets_unchanged`(:363) |
| `.lock` 不进 state/artifacts/inspect 摘要 | `test_lock_file_not_in_state_or_inspect_summary`(:446) |
| 锁超时消息含线程 id + 锁路径（env 生效） | `test_thread_lock_timeout_reports_thread_and_path`(:459) |

## 2. 命令与读数

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -q
# 改动前基线: Ran 21 tests ... OK (skipped=1)
# 改动后:      Ran 44 tests in 8.485s
#              OK (skipped=1)
```

- skipped=1 与预期一致（#02 之前；唯一的 skip 是 `test_langgraph_engine_consistency`，本机未装 langgraph）。
- 环境：darwin / Python 3.14.6。

## 3. 变异检查（去掉关键实现行 → 测试必须变红）

| # | 变异 | 结果 |
|---|---|---|
| 1 | `resume` 去掉 `thread_lock`（换成 `if True:`），并发 reject 用例连跑 **20 次** | **20/20 红**：12 次 `AssertionError: 1 != 2`（attempts 被覆盖），8 次子进程 exitcode≠0（两进程同写 `state.json.tmp` 的次生竞态）。日志 `/private/tmp/mut_run_*.log` |
| 1b | 恢复锁后同一用例连跑 **20 次** | **20/20 绿**（`OK`，单次约 0.7s） |
| 2 | `_save_failure_snapshot` 直接 `return`（不落快照） | 4 红：`test_invoke_failure...`、`test_unknown_provider...`、`test_http_401...`（ERROR）+ `test_failure_snapshot_is_saved_while_lock_is_held`（FAIL） |
| 3 | `_classify_status` 把 401 改成瞬时 | 2 红：`test_401_fails_fast_without_retry`（ERROR）、`test_http_401_snapshot_and_exit_1`（FAIL） |
| 4 | `validate_thread_id` 长度检查改成 `if False:` | 2 红：`test_thread_id_length_limit`、`test_cli_rejects_overlong_thread_id` |

所有变异均已恢复，`grep -rn MUTATION src tests` 无残留；恢复后全量重跑 `OK (skipped=1)`。

## 4. 自决点（设计稿未覆盖的歧义，按最小改动处理）

1. **生成 id 的长度预算**：加长度校验后，原 `new_thread_id`（base 最多 60 + 时间戳 + uuid）会超过 60 导致 `run` 自拒。改为给固定后缀预留预算（runner.py:241-244）。
2. **`AnthropicLLM` 增加 `base_url` 关键字**（默认官方地址）：否则 Anthropic 响应路径无法用本地桩参数化测试。生产行为不变。
3. **`resume` 加锁前预检线程存在**：避免对不存在的线程留下 `<thread_id>/.lock` 空目录；错误消息与 `load_state` 共用 `_thread_not_found`。
4. **`run_task` 在 invoke 前先落一次初始 state**：对应任务书「首次 save_state 在锁内」，崩溃时至少留下 checkpoint（随后被失败快照覆盖）。
5. **`BUGFIX_THREAD_LOCK_TIMEOUT` 非法/负值** → 回退默认 10s（不报错）。
6. **未列出的 HTTP 状态分类**：5xx → 瞬时，其余 → 永久。
7. **退避 attempt 从 1 起**：`0.5 * 2**attempt` 按设计稿原文；抖动 `uniform(0, 0.1)`。
8. **`LLMError` 继承 `RuntimeError`**：落进 CLI 既有的 `RuntimeError` 分支，退出码 1，不新增 CLI 代码（cli.py 未改）。
9. **锁超时消息**：`file_lock` 含路径；`thread_lock` 用 `ExitStack` 包裹并重建含线程 id + 路径的 `TimeoutError`，两个公开签名与设计稿一致。

## 5. 未完成项 / 待验证

- **Windows `msvcrt` 锁分支**：已实现并有分支选择单测，但**未在 CI 验证**（CI 矩阵只跑 ubuntu/macos；README.md:62 已声明）。Windows 手跑待验证。
- 跨机器共享目录（NFS 等）上的锁语义：设计稿明确为非目标。
- cli.py、graph.py、minigraph.py、state.py、nodes.py 均未改动（不需要）。
