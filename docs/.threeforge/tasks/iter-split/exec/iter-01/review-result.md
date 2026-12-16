# 对抗代码审查：迭代 #01 线程状态持久化健壮性

## 总体裁决

**adjust** — 核心方案方向正确，但仍有 5 个阻断项：`resume` 存在锁前判定竞态、锁超时可被配置成无限、Anthropic 响应结构错误未统一分类、HTTP 状态分类扩大了权威重试集合，并发验收测试还会随机假红；当前不可提交。

## 致命问题（不改不能提交）

### 1. `resume` 在取锁前作状态存在性判定，同线程 `run` / `resume` 未完全串行化

- **问题**：`resume` 在进入 `thread_lock` 前读取 `state.json` 是否存在并据此直接失败；真正的 `load_state` 虽在锁内，但锁外读已经决定了控制流，违背“同一线程所有读-改-写入口串行化”的目标。
- **实证**：`src/bugfix_loop/runner.py:393-397`；权威目标与范围见 `docs/.threeforge/tasks/iter-split/design/issue-01-thread-state-robustness.md:22,37`。
- **失效场景**：同线程 `run` 已取得 `.lock`、尚未完成首次 `save_state` 时，并发 `resume` 不等待锁而立即报不存在。本审查用“持锁但尚无 state”复现：`resume` 在 0.001s 内抛 `FileNotFoundError`；首次状态写入位于 `src/bugfix_loop/runner.py:346-368`。
- **修法**：把有决定作用的存在性检查放进 `thread_lock`，确保等待正在初始化的 `run` 后再 `load_state`；若要避免不存在 ID 留下锁目录，应在锁原语层设计无竞态的清理/打开策略，不能用锁外早退替代互斥。
- **判据**：新增真进程用例：进程 A 取得同线程锁后阻塞在首次 `save_state` 前，进程 B 调 `resume`；解除 A 后，B 必须在 A 释放锁后读取状态并继续，而不是提前 `FileNotFoundError`。证据入口应覆盖 `tests/test_bugfix_loop.py:168-177` 同类真进程夹具。

### 2. 超时解析接受 `inf`，锁等待不再“有上限”

- **问题**：`float("inf") >= 0`，因此环境变量或显式参数可进入 `deadline = monotonic() + inf`，竞争时永久轮询；LLM 单次请求超时同样可被解析为 `inf`。
- **实证**：线程超时解析与 deadline 位于 `src/bugfix_loop/runner.py:127-135,149-162`，显式 `thread_lock(timeout=...)` 位于 `src/bugfix_loop/runner.py:172-184`；LLM 数值解析位于 `src/bugfix_loop/llm.py:98-114`。权威要求锁等待有上限见 `docs/.threeforge/tasks/iter-split/design/issue-01-thread-state-robustness.md:22,35-36`。
- **失效场景**：本审查实跑 `BUGFIX_THREAD_LOCK_TIMEOUT=inf BUGFIX_LLM_TIMEOUT=inf`，两个解析结果均为 `inf` 且 `math.isfinite(...) == False`；若锁被占用，线程锁永不超时，CLI 退出码 1 契约也永远无法发生。
- **修法**：环境解析和公开锁参数都要求 `math.isfinite(value) and value >= 0`；非法值按既定策略回退默认值或明确抛配置错误。
- **判据**：覆盖 `inf`、`-inf`、`nan`、`1e309`；断言线程锁等待仍在有限时间内结束，`llm_timeout()` 也只返回有限非负数。现有测试仅覆盖正常的 `0.2`，见 `tests/test_bugfix_loop.py:459-481`。

### 3. Anthropic 结构错误没有统一抛 `LLMResponseError`

- **问题**：Anthropic 解码器对缺失 `text` 使用默认空串，对空 `content` 返回空串，对非字符串 `text` 则由 `"".join` 泄漏原生 `TypeError`；这与权威要求“缺 `content[].text` 等结构错误 → `LLMResponseError` 且不重试”不符，也造成两个 provider 行为漂移。
- **实证**：`src/bugfix_loop/llm.py:217-230`；OpenAI 对缺字段/非字符串作了显式校验，见 `src/bugfix_loop/llm.py:199-214`；权威分类见 `docs/.threeforge/tasks/iter-split/design/issue-01-thread-state-robustness.md:46-53`。
- **失效场景**：本审查直接调用解码器得到：`{"content":[{}]}` 返回 `''`，`{"content":[]}` 返回 `''`，`{"content":[{"text":42}]}` 抛 `TypeError`。上层只捕获 `LLMResponseError`，见 `src/bugfix_loop/llm.py:191-196`，因此错误类型、provider/attempts 标注均不一致。
- **修法**：严格验证 `content` 为非空列表，预期文本块的 `text` 存在且为字符串；所有形状/类型错误统一包装为 `LLMResponseError`。
- **判据**：OpenAI/Anthropic 参数化覆盖缺字段、空数组、错误类型和非法 JSON；两者都只请求 1 次并抛带正确 `provider`、`attempts == 1` 的 `LLMResponseError`。当前 malformed 测试只覆盖 OpenAI 的 `not-json`，见 `tests/test_bugfix_loop.py:747-754`。

### 4. HTTP 分类把所有未列明 5xx 都当瞬时错误，扩大了权威重试集合

- **问题**：权威清单只把 500/502/503/504 等列为瞬时错误，当前 `status >= 500` 使 501、505、507 等也重试；例如 501 Not Implemented 并不会因退避而恢复。
- **实证**：权威集合见 `docs/.threeforge/tasks/iter-split/design/issue-01-thread-state-robustness.md:46-53`；实现见 `src/bugfix_loop/llm.py:67-70,129-134`。本审查直接验证 501/505/507 均返回 `LLMTransientError`。
- **失效场景**：永久能力/协议错误被重复发送，增加延迟和调用成本，并使 `attempts` 与“永久错误立即失败”契约不一致。
- **修法**：按权威集合精确分类；若确需“所有 5xx 瞬时”策略，应先修改权威需求，而不能以执行体自决扩大范围。
- **判据**：参数化断言 500/502/503/504 会重试，501/505 等未列状态只请求一次并按既定默认类别失败；当前测试只覆盖 500 与 401，见 `tests/test_bugfix_loop.py:685-727`。

### 5. 并发验收测试按任意子串计数，随机临时路径会造成假红

- **问题**：测试用 `"r0"/"r1" in line` 扫描整个日志，而日志包含随机临时 repo 路径；路径偶然含 `r1` 时会多计。该断言既没有限定审计事件前缀，也没有做精确匹配。
- **实证**：脆弱断言位于 `tests/test_bugfix_loop.py:543-545,567-569`；repo 路径进入 intake 日志位于 `src/bugfix_loop/nodes.py:84-90`，随机临时目录来自 `tests/test_bugfix_loop.py:192-201`。
- **失效场景**：全量测试本审查首跑为 44 tests `OK (skipped=1)`，但随后单独重复并发用例第一次即在 `tests/test_bugfix_loop.py:569` 失败：`r1` 计数为 2。故“加锁后 20/20 全绿”不是稳定可复现的验收证据；权威要求稳定 20/20 见 `docs/.threeforge/tasks/iter-split/design/issue-01-thread-state-robustness.md:88-89`。
- **修法**：对精确审计事件（例如完整 `resume: rejected by reviewer: r1`）计数，或先按固定前缀筛选再比较 reason；不要搜索任意日志行的短子串。
- **判据**：修复后独立进程重复 20 次全绿；无锁变异仍至少 1 次红。现存无锁变异日志 `/private/tmp/mut_run_1.log` 至 `/private/tmp/mut_run_20.log` 可证明竞态反例，但不能消除当前正实现测试的随机假红。

## 非阻断建议

1. **明确不可重入语义并为后续 repo 锁固化顺序**：`file_lock` 每次打开新 fd 且无所有者/递归计数，见 `src/bugfix_loop/runner.py:145-168`；本审查嵌套获取同一 `thread_lock` 在 0.05s 后超时。当前没有第二类锁，尚无现行死锁环；后续 `apply` 必须统一执行 thread → repo，避免任何 repo → thread 路径。权威已预告该顺序，见 `docs/.threeforge/tasks/iter-split/design/issue-01-thread-state-robustness.md:116`。
2. **强化 Windows 与崩溃恢复用例的表述**：当前后端测试只把 `_LOCK_IMPL` 与当前 `os.name` 对照，见 `tests/test_bugfix_loop.py:431-433`；SIGKILL 用例杀进程后只重新获取原语，没有真正调用 `resume`，见 `tests/test_bugfix_loop.py:508-529`。README 已正确声明 Windows 未在 CI 验证，见 `README.md:62`，但编码结果不应把这两项描述成更强的端到端覆盖。
3. **补 checked-in 的快照二次失败测试**：实现确实在 `save_state` 失败时写 stderr 并保留原异常，见 `src/bugfix_loop/runner.py:316-327`；本审查注入 `RuntimeError("primary boom")` + 第二次保存 `OSError("snapshot disk full")`，最终仍抛原 `RuntimeError`。建议把该验证固化，防止以后误把保存异常 re-raise。
4. **补连接重置与 `Retry-After > 8` 测试**：传输归一覆盖 `URLError`、`TimeoutError`、`ConnectionError`、`HTTPException`，见 `src/bugfix_loop/llm.py:174-187`；`Retry-After` 数值截断实现正确，见 `src/bugfix_loop/llm.py:117-126`，本审查验证 `999 → 8.0`、`-3 → 0.0`，但现有测试只覆盖 `0`，见 `tests/test_bugfix_loop.py:704-716`。

## 逐项攻击面核对表

| 攻击面 | 结论 | 证据 |
|---|---|---|
| 1. 异常路径释放锁 | 通过 | `yield` 外层有解锁 `finally`，fd 另有关闭 `finally`：`src/bugfix_loop/runner.py:147-168`。SIGKILL 后重新获取测试：`tests/test_bugfix_loop.py:508-529`。 |
| 1. `run_task` 读-改-写范围 | 通过 | 非空判断、建目录、首次保存、invoke、最终保存均在锁内：`src/bugfix_loop/runner.py:345-381`。 |
| 1. `resume` 读-改-写范围 | **问题** | 主体在锁内：`src/bugfix_loop/runner.py:396-428`；但决定性存在性读取在锁外：`src/bugfix_loop/runner.py:393-395`，见阻断 1。 |
| 1. 同线程/不同线程并发 | **问题** | 每线程路径独立：`src/bugfix_loop/runner.py:89-90,179-184`；两个 reject 可串行，但 run 初始化窗口中的 resume 会锁外早退，见阻断 1。 |
| 1. 锁超时/退出码 | **问题** | 正常有限值会在 `src/bugfix_loop/runner.py:149-162,183-189` 抛 `TimeoutError`，CLI 在 `src/bugfix_loop/cli.py:107-112` 转退出码 1；`inf` 可绕过上限，见阻断 2。 |
| 1. SIGKILL 残留 | 通过 | 锁由 OS fd 持有，文件关闭路径在 `src/bugfix_loop/runner.py:147-168`；崩溃测试见 `tests/test_bugfix_loop.py:508-529`，`.lock` 文件残留但不残留锁。 |
| 2. 当前死锁/锁顺序 | 通过（有后续风险） | 当前只有线程锁，`run`/`resume` 各只获取一次：`src/bugfix_loop/runner.py:346,396`；同锁不可重入及未来 thread → repo 顺序见非阻断建议 1。 |
| 3. 快照保存失败不遮蔽原异常 | 通过 | 二次保存异常被捕获且不 re-raise：`src/bugfix_loop/runner.py:316-327`；调用方随后裸 `raise` 原异常：`src/bugfix_loop/runner.py:376-379,424-426`。 |
| 3. `_llm` 剔除 | 通过 | 图只向节点的复制 state 注入 `_llm`：`src/bugfix_loop/graph.py:32-35`；持久化过滤所有 `_` 前缀字段：`src/bugfix_loop/runner.py:267-275`。 |
| 3. `log` 归约/失败追加 | 通过 | `log` 是 append reducer：`src/bugfix_loop/state.py:55-56`；失败快照复制旧日志后只追加一条：`src/bugfix_loop/runner.py:309-313`；reject 审计追加：`src/bugfix_loop/runner.py:414-418`。 |
| 3. pre-invoke 错误快照 | 通过 | `get_llm` 与 `build_graph` 都在锁内 try：`src/bugfix_loop/runner.py:370-379,420-426`；bogus provider 用例检查落盘：`tests/test_bugfix_loop.py:599-616`。 |
| 3. 退出码分类 | 通过 | README 契约：`README.md:46-53`；401 运行错误用例：`tests/test_bugfix_loop.py:618-647`；verify 超预算仍返回 0：`tests/test_bugfix_loop.py:665-676`。 |
| 4. HTTPError 先读 body 再分类 | 通过 | 先 `exc.read()`，再 `_classify_status`：`src/bugfix_loop/llm.py:157-168`。 |
| 4. `Retry-After` 截断 | 通过 | 数值限制在 0..8：`src/bugfix_loop/llm.py:117-126`；0 秒用例：`tests/test_bugfix_loop.py:704-716`。 |
| 4. 退避注入走生产路径 | 通过 | 模块注入点 `_sleep`：`src/bugfix_loop/llm.py:72-73`；生产重试分支直接调用它：`src/bugfix_loop/llm.py:173,187`。 |
| 4. 超时/连接重置归一 | 通过 | `URLError`、`TimeoutError`、`ConnectionError`、`HTTPException` 统一转瞬时错误：`src/bugfix_loop/llm.py:174-187`；超时耗尽测试：`tests/test_bugfix_loop.py:729-745`。 |
| 4. 解码结构错误不重试 | **问题** | OpenAI 正确：`src/bugfix_loop/llm.py:199-214`；Anthropic 漂移：`src/bugfix_loop/llm.py:217-230`，见阻断 3。 |
| 4. 两 provider 共用路径 | **问题** | 两者都调用 `_post_with_retry`：`src/bugfix_loop/llm.py:332-334,377-379`；但 decoder 行为不一致，见阻断 3；HTTP 分类另见阻断 4。 |
| 4b. 非幂等重试语义 | 通过（已知成本风险） | 重试仅位于两个 `complete` POST：`src/bugfix_loop/llm.py:312-334,360-379`；节点在补全返回后才写产物，例如 `src/bugfix_loop/nodes.py:157-162,178-186`。本地无副作用型调用被重试，但响应丢失时 provider 侧可能重复计费。 |
| 5. CLI stdout JSON 字段 | 通过 | 输出格式：`src/bugfix_loop/cli.py:38-42`；结果字段：`src/bugfix_loop/runner.py:36-48,305-306`；精确字段集合测试：`tests/test_bugfix_loop.py:363-393`。 |
| 5. README 退出码 | 通过 | 契约位于 `README.md:53`，CLI 错误处理位于 `src/bugfix_loop/cli.py:107-113`，任务域失败用例位于 `tests/test_bugfix_loop.py:665-676`。 |
| 5. 禁改文件 | 通过 | `git diff --quiet -- graph.py minigraph.py nodes.py state.py cli.py` 返回 0；相关现行内容锚点：`src/bugfix_loop/graph.py:43-81`、`src/bugfix_loop/minigraph.py:107-127`。 |
| 6. 基线测试 | 通过但不能作为提交门禁 | 本审查全量首跑 44 tests、`OK (skipped=1)`；测试入口与预期见 `tests/test_bugfix_loop.py:1-7,805-813`。并发单测随后随机红，见阻断 5。 |
| 6. 并发/变异有效性 | **问题** | 真进程与文件屏障存在：`tests/test_bugfix_loop.py:168-177,547-565`；无锁变异 20 次红有日志，但正实现断言会随机假红：`tests/test_bugfix_loop.py:567-569`，见阻断 5。 |
| 6. LLM 负样本覆盖 | **问题** | 500/401/超时/not-json 覆盖见 `tests/test_bugfix_loop.py:685-766`；缺 Anthropic 结构错误和未列 5xx，分别对应阻断 3、4。 |
| 7. 白名单 | 通过 | 审查前 `git status --porcelain` 仅有 `README.md`、`src/bugfix_loop/{llm,runner}.py`、`tests/test_bugfix_loop.py` 与 `docs/.threeforge/tasks/iter-split/exec/`；白名单定义见 `docs/.threeforge/tasks/iter-split/exec/iter-01/task-brief.md:11-21`。本报告与 `verdict.json` 也是用户明确要求的 `exec/` 产物。 |

## 审查实跑摘要

- `PYTHONPATH=src python3 -m unittest discover -s tests -q`：44 tests，`OK (skipped=1)`；测试入口见 `tests/test_bugfix_loop.py:1-7`。
- 并发用例重复命令第一次即失败：`tests/test_bugfix_loop.py:569`，`AssertionError: 2 != 1`；原因见阻断 5。
- Anthropic 最小结构反例：解码实现 `src/bugfix_loop/llm.py:217-230` 返回空串或泄漏 `TypeError`；原因见阻断 3。
- 快照二次保存失败仍保留原 `RuntimeError`；对应实现 `src/bugfix_loop/runner.py:316-327,376-379`。
- `git diff --check` 无输出；改动范围证据见白名单核对项。
