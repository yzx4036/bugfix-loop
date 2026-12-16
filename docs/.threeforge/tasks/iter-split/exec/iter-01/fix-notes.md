# 修复记录：迭代 #01 对抗审查（adjust）→ 5 个阻断项

> 权威清单：`review-result.md`「致命问题」1…5 · 裁决：adjust（5 项全部经编排层亲验成立，全部接受，无驳回）
> 纪律：不删测试、不弱化判据、不改 docs/**（本文件是任务书要求的 `exec/` 产物）。

## F1 resume 的存在性判定不得在取锁前决定控制流

- **文件:行**：`src/bugfix_loop/runner.py:460-473`（`resume`）、`src/bugfix_loop/runner.py:128-138`（`_coerce_timeout` 同区）、`src/bugfix_loop/runner.py:144-206`（`_same_inode` / `_acquire_lock` / `file_lock`）、`src/bugfix_loop/runner.py:207-258`（`_remove_unused_thread_dir` / `thread_lock`）。
- **改了什么**：
  - 删除 `resume` 里取锁前的 `if not state_path(...).is_file(): raise` 早退；存在性判定完全交给锁内的 `load_state`。
  - `thread_lock` 新增 `cleanup_if_unused`（`resume` 传 True）：锁内失败退出时，若线程目录只有 `.lock` 且无 `state.json`，则删除 `.lock` 并 `rmdir` 线程目录。
  - 清理的「无竞态」保证：`_acquire_lock` 每次拿到锁后做 inode 复核（`os.fstat(fd)` vs `os.stat(path)`）；若等待期间锁文件被清理（inode 已变/已删），释放旧 inode 并在路径上新开重试。这样等待者不会拿着已被 unlink 的旧 inode 与新建锁的进程并行进入临界区。
- **判据读数**：
  - 新增 `tests/test_bugfix_loop.py:568` `test_resume_waits_for_initializing_run`：真进程 A 持锁并阻塞在首次 save 前，真进程 B 调 resume；A 放行后 B 读到状态继续。通过（attempts +1，审计事件 `["late"]`，两子进程 exitcode 0）。
  - 变异回放：恢复旧「锁外早退」→ 用例红（`proc_b.exitcode 1 != 0`，B 提前 FileNotFoundError）；恢复实现后绿。
  - 新增 `tests/test_bugfix_loop.py:617` `test_resume_missing_thread_leaves_no_directory`：不存在的 ID resume 抛 FileNotFoundError 且线程目录不存在。通过。
  - 变异回放：`cleanup_if_unused=True` → 去掉清理 → 用例红（目录残留）；恢复后绿。

## F2 非有限超时必须被拒

- **文件:行**：`src/bugfix_loop/runner.py:128-141`（`_coerce_timeout` / `_thread_lock_timeout`）、`runner.py:190-205`（`file_lock`）、`runner.py:231-258`（`thread_lock` 显式 timeout 校验）；`src/bugfix_loop/llm.py:99-119`（`_env_number` / `_finite_timeout`）、`llm.py:155-163`（`_post_with_retry` 入口兜底）。
- **改了什么**：统一判定 `math.isfinite(value) and value >= 0`，否则回退默认（线程锁 10s、LLM 120s）。覆盖环境变量、显式 `thread_lock(timeout=...)`、`file_lock` 与构造时传入的 LLM timeout。
- **判据读数**：
  - 新增 `tests/test_bugfix_loop.py:623` `test_non_finite_timeout_values_are_rejected`：`inf/-inf/nan/1e309` × `BUGFIX_THREAD_LOCK_TIMEOUT`、`BUGFIX_LLM_TIMEOUT` → 解析结果均有限且 ≥0。通过。
  - 新增 `tests/test_bugfix_loop.py:639` `test_non_finite_explicit_lock_timeout_still_expires`：锁被占用时显式 timeout 传 `inf/-inf/nan/1e309`，均在 <2s 内抛 `TimeoutError`。通过。
  - 变异回放：去掉 `isfinite` 判定 → `inf`、`1e309` 两个子用例红；恢复后绿。

## F3 Anthropic 解码器与 OpenAI 同口径

- **文件:行**：`src/bugfix_loop/llm.py:229-246`（`_decode_anthropic`）。
- **改了什么**：`content` 必须为非空列表；每项必须为对象；`text` 必须存在且为字符串；否则统一抛 `LLMResponseError`（不再返回空串，也不泄漏 `TypeError`）。`_post_with_retry` 统一补齐 `provider` / `attempts` 标注。
- **判据读数**：
  - 新增 `tests/test_bugfix_loop.py:888` `test_malformed_responses_are_llm_response_errors`：OpenAI/Anthropic 参数化缺字段、空数组、错误类型、非法 JSON；均只请求 1 次、不睡、抛 `LLMResponseError` 且 `provider` 正确、`attempts == 1`。通过。
  - 变异回放：Anthropic 恢复旧宽松取 `text` → `missing field` / `wrong type` 两子用例红；恢复后绿。

## F4 HTTP 分类精确按权威集合

- **文件:行**：`src/bugfix_loop/llm.py:141-144`（`_classify_status`）。
- **改了什么**：只有 `_TRANSIENT_STATUSES`（408/425/429/500/502/503/504）为瞬时；其余状态（含未列出的 5xx，如 501/505/507）一律永久错误，只请求一次。不再有 `status >= 500` 的自行扩大。
- **判据读数**：
  - 新增 `tests/test_bugfix_loop.py:927` `test_transient_statuses_retry`：500/502/503/504 → 桩收到 2 次请求、成功、退避 1 次。通过。
  - 新增 `tests/test_bugfix_loop.py:939` `test_unlisted_5xx_is_permanent`：501/505 → 只请求 1 次、不睡、抛 `LLMPermanentError`（status/attempts 正确）。通过。
  - 变异回放：恢复 `or status >= 500` → 501/505 两个子用例 ERROR；恢复后绿。

## F5 并发测试断言精确化

- **文件:行**：`tests/test_bugfix_loop.py:205-214`（`_REJECT_EVENT_PREFIX` + `_audit_reasons`）、`:666`（串行断言）、`:689`（并发断言）。
- **改了什么**：不再用 `"r0" in line` 扫全日志；先按固定前缀 `resume: rejected by reviewer: ` 过滤审计事件，再精确比较 reason 列表（串行断言顺序 `["r0","r1"]`，并发断言排序后相等）。随机临时路径不再可能造成假红/假绿。
- **判据读数**：
  - 修复后并发用例连跑 20 次：**20/20 绿**（`OK`，日志 `/private/tmp/fix_green_1..20.log`）。
  - 无锁变异（resume 去掉 `thread_lock`）连跑 20 次：**20/20 红**（如 `AssertionError: 1 != 2`，日志 `/private/tmp/fix_mut_1..20.log`）；恢复后绿。
  - 全量：`Ran 51 tests ... OK (skipped=1)`。

## N1（rev1 窄复核新增阻断）：空线程目录清理可让并发取锁者泄漏 FileNotFoundError

- **文件:行**：`src/bugfix_loop/runner.py:154-206`（`_acquire_lock`）、`runner.py:208-221`（`file_lock` 不再在循环外建目录）、`runner.py:224-246`（清理路径不变）、`runner.py:248-291`（`thread_lock` 不变）。
- **改了什么**：把父目录创建移入 `_acquire_lock` 的重试循环，每次尝试先 `path.parent.mkdir(parents=True, exist_ok=True)` 再 `os.open(.lock)`；`os.open` 因父目录被并发清理而抛 `FileNotFoundError` 时，按同一 deadline 退避重试（不进入临界区、不放宽互斥），超时统一抛 `TimeoutError`。重开后仍走原有 inode 复核（`_same_inode`），旧 inode 被 unlink 的情形继续由复核路径处理。
- **判据读数**：
  - 新增确定性屏障用例 `tests/test_bugfix_loop.py:643` `test_lock_acquisition_survives_directory_cleanup`（夹具 `_cleanup_race_worker`，tests:205）：子进程通过 gated `os.open` 停在 `mkdir` 后、`os.open` 前；父进程持旧锁执行 `_remove_unused_thread_dir`（unlink `.lock` + rmdir），放行后取锁者重试成功、在锁内写下 done。通过（子进程 exitcode 0，done 文件存在）。
  - 变异回放：去掉 `FileNotFoundError` 重试（直接 `os.open`）→ 用例红，子进程 exitcode 1 且 stderr 为 `FileNotFoundError: .../.lock`（与审查复现一致）；恢复后绿。
  - 回归：`resume` 初始化等待（tests:588）、缺失线程清理（tests:637）包含在全量中通过；并发 reject 连跑 20 次 **20/20 绿**。
  - 全量：`Ran 52 tests ... OK (skipped=1)`。

## N1b（rev2 窄复核）：mkdir 内部 EEXIST→is_dir 窗口泄漏 FileExistsError

- **文件:行**：`src/bugfix_loop/runner.py:154-180`（`_acquire_lock`）。
- **改了什么**：把 `path.parent.mkdir(parents=True, exist_ok=True)` 移入归一化 `try`，与 `os.open` 同一有限 deadline 重试循环；`except (FileNotFoundError, FileExistsError)` 统一退避重试（重建目录、重开锁文件），超时抛 `TimeoutError`。覆盖 pathlib `mkdir(exist_ok=True)` 内部「`os.mkdir` 已 EEXIST、`is_dir()` 尚未确认」时目录被清理者 rmdir 的窗口。重开后仍走 inode 复核，未放宽互斥。
- **判据读数**：
  - 新增确定性屏障用例 `tests/test_bugfix_loop.py:694` `test_lock_acquisition_survives_mkdir_exists_race`（夹具 `_mkdir_exists_race_worker`，tests:225：gated `Path.is_dir` 停在 mkdir 内部；父进程持旧锁 unlink `.lock` + rmdir）。通过：子进程 exitcode 0、done 文件存在，取锁者在锁内完成串行执行。
  - 变异回放：把 mkdir 移回 try 外且只捕获 `FileNotFoundError` → 用例红，子进程 exitcode 1，stderr 为 `FileExistsError: [Errno 17] File exists: .../mkdir-exists-race`（与审查复现一致）；恢复后绿。
  - 回归：全量 `Ran 53 tests ... OK (skipped=1)`；并发 reject 连跑 20 次 **20/20 绿**；N1 原屏障用例（tests:661）、resume 初始化等待、缺失线程清理均在全量中通过。

## 备注

- 变异复跑时发现 Python 的 pyc 失效判定只到秒级：同一秒内连续改写源码可能命中旧字节码。以上变异结论均在清除 `__pycache__` 后复跑确认；无变异结果依赖旧字节码。
- 非阻断建议（锁不可重入/Windows 表述/快照二次失败/连接重置与 Retry-After>8）本轮未改，留待后续。
