# 增强：LLM 重试与 invoke 边界失败快照

标签建议: enhancement
依赖: 无
规模: L（两个 provider 公共请求层 + 错误分类 + invoke 边界快照 + 退出码分类表 + 双 provider 测试）

## 背景

联网 provider 是最脆弱的一环：

- 超时写死：两个 provider 的构造默认 `timeout=120`，只能改代码（实证：llm.py:123、llm.py:161；F9）。
- 无重试：一次 `urllib.request.urlopen` 失败就抛出（实证：llm.py:149、llm.py:183）。
- 无错误分类：HTTP 429、5xx、超时、401、坏 JSON 全部以同一种原始异常冒泡。
- 失败不落盘：`run_task` / `resume` 都在 `graph.invoke` 成功后才首次 `save_state`（实证：runner.py:218-225、runner.py:243-262）；异常穿到 CLI 最外层（实证：cli.py:107-112），本次运行的状态与人审决定全部丢失。
- 终止路径现稿无效：`phase` 只在 entry 路由时读一次（T2，实证：nodes.py:67-73、graph.py:49-54），节点内改 `phase=finalize` 不会跳到 finalize。
- 无观测：不知道是哪家 provider、第几次、什么状态码失败。

## 目标

1. 超时与重试次数可由环境变量调整，默认超时保持 120s 不倒退。
2. 瞬时错误自动重试并退避；永久错误立即失败且信息明确。
3. `get_llm` / `build_graph` / `graph.invoke` 任一失败时线程状态仍落盘为失败快照；退出码分类与 README 契约一致。

## 范围（做什么）

### 退出码分类（票面契约）

| 失败类别 | 例子 | state 落盘 | CLI 退出码 |
|---|---|---|---|
| 运行错误 | 401/403、配置错误、非法 provider、URL 错误、网络不可达 | `status="failed"` 快照 + `log` 错误行 | **1** |
| 任务域失败 | verify 超预算、review fail 超预算 | 图自己写 `status="failed"` | **0** |
| 成功 | gate / done | 正常 | 0 |

依据：README.md:53（T6）只把「成功执行」给 0；401/配置错误属于运行错误，不得改成 0。

### LLM 层（llm.py）

- 新增错误类型（均继承 `LLMError`，带 `provider` / `status` / `attempts`；新增符号，待验证：`grep -rn "LLMTransientError\|LLMPermanentError\|LLMResponseError" src` 当前无匹配）：
  - `LLMTransientError`：408/425/429/500/502/503/504、`URLError`、socket 超时、连接重置。
  - `LLMPermanentError`：400/401/403/404/422。
  - `LLMResponseError`：响应不是 JSON、缺 `choices[0].message.content` / `content[].text` 等结构错误。
- 抽公共 `_post_with_retry(req, timeout, *, provider, decoder)`：
  - `BUGFIX_LLM_MAX_RETRIES`（默认 2）、`BUGFIX_LLM_TIMEOUT`（秒，默认 120）（待验证：`grep -rn "BUGFIX_LLM_MAX_RETRIES\|BUGFIX_LLM_TIMEOUT" src` 当前无匹配）。
  - 指数退避 `min(8, 0.5 * 2**attempt)` 加少量抖动；429 带 `Retry-After` 时以它为准（上限 8s）。
  - 只有 `LLMTransientError` 重试；永久错误与响应错误不重试。
- `get_llm()` 读取环境变量并传给两个 provider（实证：llm.py:192-214）。

### Runner 层（失败快照）

- `run_task` / `resume` 在 state/thread 已初始化之后，把 `get_llm → build_graph → graph.invoke` 整段包进同一个 `try/except Exception` 快照边界（实证：runner.py:208-220、runner.py:237-260；T10）：
  - 异常时构造失败快照 `{**state, "status": "failed", "log": [...旧 log, f"invoke_error: {type(exc).__name__}: {exc}"]}`（pre-invoke 的配置 / 非法 provider 错误同用该格式，保留原始异常），调 `save_state` 后**原样 re-raise**（退出码仍由 CLI 决定）。
  - `save_state` 本身再失败时用 `try/except` 接住并写 stderr，不能掩盖原始异常。
- 不做节点内 `phase=finalize`（无效，T2）。
- 重试只在 LLM 层，runner 不重试。
- README「LLM 配置」表补两行环境变量（实证：README.md:68-74）。

## 非目标（明确不做）

- 不做多 provider 自动切换 / 负载均衡。
- 不做流式输出。
- 不改 `mock` provider 的确定性输出（实证：llm.py:52-109）。
- 不改 CLI 契约与 JSON 字段（F11）。
- 不做 token 计费统计（只记尝试次数与状态码）。
- 不从失败快照自动恢复（快照可被 `inspect` 读取，恢复策略另议）。

## 验收判据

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
- [ ] 基线不回归：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → `OK` 且 skipped 数等于预期（#06 前 1，#06 后 2）（F10，R4/R5）。

## 实施提示

- 落点：`llm.py:123-190`（两个 provider）、`llm.py:192-214`（get_llm）、`runner.py:208-225` 与 `runner.py:237-262`（失败快照边界：state/thread 初始化后至 invoke）、`cli.py:107-112`（退出码）、`README.md:68-74`。
- 陷阱：`HTTPError` 本身是文件对象，先 `exc.read()` 再分类，关闭后不要复用。
- 陷阱：退避要可注入（模块级符号），否则测试真睡。
- 陷阱：`log` 是 `operator.add` 归约（F4，实证：state.py:56），节点/快照只追加，不返回整段旧日志。
- 陷阱：快照里含 `_llm`，`save_state` 会剔除以 `_` 开头的键（实证：runner.py:150-153），无需手动清理。
- 相关测试位置：`FailingReviewLLM`（实证：tests/test_bugfix_loop.py:153-164）可作桩模板。

建议索引: LLM 重试与失败快照 → 墨典:_KnowledgeBase/memory/ 下 LLM适配条目#重试退避
