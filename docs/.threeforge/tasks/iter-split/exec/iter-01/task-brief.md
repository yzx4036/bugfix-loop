# 编码任务书：迭代 #01 线程状态持久化健壮性

> 权威需求：`docs/.threeforge/tasks/iter-split/design/issue-01-thread-state-robustness.md`（先全文读完，不得改写判据）
> 事实表/裁定：`docs/.threeforge/tasks/iter-split/requirements.md`
> 角色：coder 只改代码并自跑测试；**不得** git add/commit/push（权限层会拒绝），不写 README 之外的设计文档。

## 1. 范围

实现设计稿的 §范围 A（线程锁）、B（LLM 层）、C（失败快照与退出码）全部内容，并让 §验收判据 的每一条都有对应测试。

## 2. 文件白名单（只允许改这些）

- `src/bugfix_loop/runner.py`
- `src/bugfix_loop/llm.py`
- `src/bugfix_loop/nodes.py`（仅当快照/日志需要）
- `src/bugfix_loop/state.py`（仅当需要新字段，且不得改既有字段语义）
- `src/bugfix_loop/cli.py`（仅当退出码契约需要）
- `README.md`（已知限制、LLM 配置表）
- `tests/test_bugfix_loop.py`

**禁改**：`graph.py`、`minigraph.py`、`pyproject.toml`、`docs/**`（含设计稿与审查报告）、`.github/**`。

## 3. 验收命令（必须亲跑并贴读数）

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -q   # 期望 OK 且 skipped 数等于预期
```

- 每个新测试都要能证明它抓得住缺陷：至少对关键测试做一次「变异检查」（临时去掉实现中的关键行 → 测试必须红；恢复后绿），把变异结果写进结果文件。
- 并发测试必须用真进程（`multiprocessing` / `subprocess`），不许用 threading 糊。
- `BUGFIX_LLM_PROVIDER=bogus`、401、超时重试等用例走本地桩（`http.server`），不联网。

## 4. 纪律

1. 先读设计稿与现有代码，再动手；小步改，每步跑测试。
2. 不得为过测试改判据或删测试；实现与测试冲突时以设计稿为准并在结果里记录冲突。
3. 遇到设计稿未覆盖的歧义：按最小改动原则自决，并在结果文件里单列「自决点」。
4. 完成后写 `docs/.threeforge/tasks/iter-split/exec/iter-01/coding-result.md`：改了哪些文件（file:line 级）、跑了哪些命令与读数、变异检查结果、自决点、未完成项（若有）。
5. 所有读写用 UTF-8。
