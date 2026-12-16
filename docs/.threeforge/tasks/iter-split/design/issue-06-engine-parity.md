# 测试：LangGraph 真机一致性验证与双引擎 parity 矩阵

标签建议: testing
依赖: #01
规模: M（新增引擎解析函数、parity 测试模块与 CI parity job）

## 背景

项目自称 LangGraph 项目、minigraph 只是离线兜底，但真机路径长期没有被验证：

- `runtime.py` 在导入时二选一：优先 `langgraph.graph`，`ImportError` 才降级 `minigraph`（实证：runtime.py:9-18；F1）。
- 本机当前 `ENGINE == "minigraph"`（langgraph 未安装，F1）。
- 唯一的跨引擎一致性测试被 `HAS_LANGGRAPH` 门控，离线永远 skip（实证：tests/test_bugfix_loop.py:270-277）。
- 两套引擎的语义差异只在 minigraph 侧有单测（实证：tests/test_bugfix_loop.py:235、244、251、259），LangGraph 侧没有对应断言。
- 递归上限是手算的 `16 + max_attempts * 6`（实证：runner.py:130-133；F12），公式是否正确只有真机跑过才知道。
- CLI 顶层就直接 import 引擎（实证：cli.py:15-20），若在 `runtime` 里抛错，会绕过 `main()` 的无 traceback 错误处理（实证：cli.py:107-112）。

后果：装了 langgraph 的用户可能踩到 minigraph 上从未出现的行为差异，而 CI 永远绿。

## 目标

1. 能在同一份代码上强制选择引擎，便于对照。
2. 一组固定场景在两个引擎下产出可比较的结果，差异有断言、已知分歧有清单。
3. CI 有一个装了 `.[langgraph]` 的 job 真跑 parity；离线 job 仍然全绿且恰好多 1 个 skip。

## 范围（做什么）

- `runtime.py` 把解析延迟到可捕获函数：
  - `resolve_engine()`：读 `BUGFIX_ENGINE`（`minigraph` / `langgraph`；未设时保持现有自动选择，F1），返回 `(name, END, StateGraph)`（均为新增符号，待验证：`grep -rn "resolve_engine\|BUGFIX_ENGINE" src` 当前无匹配）。
  - 强制 `langgraph` 但未安装 → `RuntimeError`（消息含 `BUGFIX_ENGINE=langgraph` 与安装提示）。
  - 非法值 → `ValueError`（消息含该值）。
  - 模块导入永不因引擎选择抛错；`HAS_LANGGRAPH` 常量保留（实证：tests/test_bugfix_loop.py:29 引用它），`ENGINE` 常量删除（唯一口径是 `resolve_engine()`）。
- `graph.py`：删除模块级 `from .runtime import END, StateGraph`（实证：graph.py:12），在 `build_graph` 内调 `resolve_engine()`。
- `cli.py`：删除模块级 `from .runtime import ENGINE`（实证：cli.py:19），`engine` 子命令在 `main()` 的 try 内调 `runtime.resolve_engine()` 并输出 `{"engine": name}`（实证：cli.py:105-106）。
- 新增 `tests/test_engine_parity.py`：
  - **单一顶层 test** `test_engine_parity`（`@unittest.skipUnless(HAS_LANGGRAPH, ...)`），内部用 `with self.subTest(scenario=...)` 覆盖 ≥5 场景。
  - 通过子进程跑 CLI（`PYTHONPATH=src`、`BUGFIX_ENGINE=<engine>`），读 `state.json` 后归一化比较。
  - 归一化：去掉 `artifacts_dir`、`thread_id`；`artifacts` 只取 basename；其余 `_RESULT_FIELDS` 原样比较（实证：runner.py:29-40）。
  - 场景：① 正常到门禁 `awaiting_approval`；② `--auto-approve` → `done` 且 `approved`；③ verify 连续失败 → `failed` 且 `attempts == max_attempts`；④ intake 非法任务 → `failed` 且无补丁；⑤ 门禁驳回后重跑 → `attempts` 递增且最终 escalate。
  - 递归场景单独断言：两引擎「是否超限」布尔必须相等；都超限时只把异常类型差异记入已知分歧表（`RuntimeError` vs `GraphRecursionError`），**不得**把单侧超限归一化为相等。
- CI（#01 的 workflow）增加 `parity` job：`pip install -e ".[langgraph]"` 后跑 `python -m unittest tests.test_engine_parity -v`。
- README「快速开始」补 `BUGFIX_ENGINE` 用法（实证：README.md:28-33 现有引擎切换说明）。

## 非目标（明确不做）

- 不要求两引擎 `log` 文本逐字相同（只比较语义字段）。
- 不把 langgraph 变成必装依赖（F14：`dependencies = []`，它是可选 extra）。
- 不重写 minigraph 去模仿 LangGraph 的全部 API。
- 不在离线环境跑 parity（必须 skip，保持基线绿）。
- 不迁移现有 smoke（理由见验收第 5 条）。

## 验收判据

- [ ] `BUGFIX_ENGINE=minigraph bugfix-loop engine` → `{"engine": "minigraph"}`。
- [ ] `BUGFIX_ENGINE=langgraph` 已安装 → `{"engine": "langgraph"}`；未安装 → 退出码 1、stderr 含说明、**stdout 为空且无 `Traceback`**。
- [ ] `BUGFIX_ENGINE=bogus bugfix-loop engine` → 退出码 1、stderr 含 `bogus`、无 `Traceback`、stdout 为空。
- [ ] 未设 `BUGFIX_ENGINE` 时行为与今天一致（F1）。
- [ ] 离线：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → `OK` 且 skipped 恰为 2（R4/R5：现有 smoke 1 + parity 模块 1）。**现有 smoke 保留不迁**：迁走会变成 1 skipped，违反 R4。
- [ ] `grep -c "def test_" tests/test_engine_parity.py` == 1，且模块内 subTest 场景 ≥5。
- [ ] 已装 langgraph：`python -m unittest tests.test_engine_parity -v` 全场景通过，每场景两引擎归一化 dict 相等。
- [ ] 递归场景：单侧超限即失败；双侧超限只记录异常类型差异。
- [ ] 已知分歧表（测试文件顶部注释）至少记录一条：递归超限异常类型不同（`RuntimeError` vs `GraphRecursionError`）。
- [ ] CI `parity` job 存在且只在安装 extra 后运行。

## 实施提示

- 落点：`runtime.py:9-18`、`graph.py:12`、`cli.py:15-20`、`tests/test_engine_parity.py`（新增）、`.github/workflows/ci.yml`（#01 产出）、`README.md:28-33`。
- 陷阱：`ENGINE` 现在是导入期常量（实证：runtime.py:13、runtime.py:18），测试必须用子进程或 `importlib.reload`，不能只改环境变量后继续用已导入模块。
- 陷阱：两引擎的 artifacts 路径前缀不同（各自 home），比较前统一成 basename。
- 陷阱：parity 必须用确定性的 `MockLLM`（实证：llm.py:52-109），不能用真实 provider。
- 相关测试位置：`tests/test_bugfix_loop.py:270-277` 保留为 smoke（见验收）。

建议索引: 双引擎一致性验证 → 墨典:_KnowledgeBase/memory/ 下 LangGraph条目#minigraph兼容
