# 对抗窄复核 rev1：迭代 #01 线程状态持久化健壮性

## 定案建议

**adjust** — 上轮 F1～F5 均已真修，但 F1 的空线程目录清理新增了一个可确定复现的 `mkdir` / `os.open(.lock)` 竞态，会使同线程并发入口泄漏 `FileNotFoundError`。

## 逐条核对表

| 阻断 | 结论 | 修复后证据 |
|---|---|---|
| F1 `resume` 锁前存在性判定竞态 | **真修** | `resume` 先进入 `thread_lock`，再由锁内 `load_state` 判定存在性：`src/bugfix_loop/runner.py:468-474`。真进程用例在无 `state.json` 的初始化窗口启动并发 `resume`，解除持锁进程后断言成功及状态累加：`tests/test_bugfix_loop.py:568-615`；本次定向实跑通过。注意下述新增阻断发生在为缺失线程清理目录的附加路径，不是原锁前判定仍然存在。 |
| F2 非有限超时（`inf`） | **真修** | 线程锁统一用 `math.isfinite(number) and number >= 0` 收口，环境与显式参数均经过该转换：`src/bugfix_loop/runner.py:128-141,189-199,247-251`；LLM 环境值和请求入口同样有限化：`src/bugfix_loop/llm.py:99-126,155-163`。`inf/-inf/nan/1e309` 环境值及显式锁参数用例：`tests/test_bugfix_loop.py:623-651`；本次定向实跑通过。 |
| F3 Anthropic 结构错误未统一为 `LLMResponseError` | **真修** | Anthropic 解码器显式拒绝非对象、空/非列表 `content`、非对象 block、缺失或非字符串 `text`，全部抛 `LLMResponseError`：`src/bugfix_loop/llm.py:229-247`；公共请求路径补齐 `provider/attempts` 后原样抛出：`src/bugfix_loop/llm.py:203-208`。双 provider 的缺字段、空数组、错误类型、非法 JSON 用例：`tests/test_bugfix_loop.py:888-925`；本次定向实跑通过。 |
| F4 未列 5xx 被当成瞬时错误 | **真修** | 瞬时状态精确限定为 `408/425/429/500/502/503/504`：`src/bugfix_loop/llm.py:68-71,141-145`。500/502/503/504 重试与 501/505 立即永久失败用例：`tests/test_bugfix_loop.py:927-951`；本次定向实跑通过。 |
| F5 并发测试用任意子串计数造成随机假红 | **真修** | 审计提取只接受精确前缀 `resume: rejected by reviewer: `：`tests/test_bugfix_loop.py:205-214`；串行与并发断言比较提取后的完整 reason：`tests/test_bugfix_loop.py:655-689`。本次独立重复并发用例 20 次，20/20 通过。 |

## 新阻断

### N1. 空线程目录清理可让并发取锁者泄漏 `FileNotFoundError`

- **问题**：`file_lock` 只在调用 `_acquire_lock` 前创建一次父目录；若并发取锁者恰好在该 `mkdir` 之后、`os.open(.lock)` 之前暂停，另一个缺失线程的 `resume` 会在持有旧锁时 unlink `.lock` 并删除父目录。取锁者恢复后对已消失父目录执行 `os.open`，异常未被重试或归一为锁超时，导致合法的同线程并发 `run/resume` 偶发失败，不能产出预期状态。
- **落点**：单次建目录后调用 acquisition：`src/bugfix_loop/runner.py:196-199`；未处理父目录消失的 `os.open`：`src/bugfix_loop/runner.py:154-160`；删除锁文件和目录：`src/bugfix_loop/runner.py:207-227`；`resume` 启用该清理：`src/bugfix_loop/runner.py:469-474`。本次用屏障把取锁者停在 `mkdir` 后、`os.open` 前，清理后观测到 `directory_exists_after_cleanup=False`，取锁者稳定得到 `FileNotFoundError: .../.lock`。
- **修法**：把父目录创建与 `os.open` 纳入 `_acquire_lock` 的同一有限 deadline 重试循环；遇到父目录被并发删除的 `FileNotFoundError` 时重新 `mkdir` 并开锁文件，再继续现有 inode 复核。不得放宽为绕过互斥直接进入临界区。
- **判据**：新增确定性屏障用例复现上述窗口；修复后取锁者必须获得同一逻辑线程锁并完成串行执行，或按有限 deadline 抛 `TimeoutError`，不得泄漏 `FileNotFoundError`。同时保留 `resume` 初始化等待、缺失线程清理和并发 reject 20/20 全绿。

## 复核实跑

- F1～F5 定向用例：8 项全部通过。
- `PYTHONPATH=src python3 -m unittest discover -s tests -q`：51 项通过，跳过 1 项。
- F5 真进程并发用例独立重复 20 次：20/20 通过。
- `git diff --check`：通过。

## 一行总评

上轮五项阻断全部真修，但修复轮新增 1 条锁目录删除竞态，当前仍需 `adjust`。
