# 编码结果：迭代 #02 CI 门禁与双引擎 parity 验证

> 权威需求：`design/issue-02-ci-and-engine-parity.md`。本文件只记录实现、读数、自决点与未完成项。

## 1. 改动清单（file:line）

### 修改

- `src/bugfix_loop/runtime.py`
  - L6-8：模块 docstring 说明「引擎解析延迟到 resolve_engine()，导入期永不因选择抛错」。
  - L13：新增 `import os`。
  - L15-22：保留导入期 `try: from langgraph.graph import END, StateGraph` / `ImportError` 降级 minigraph 与 `HAS_LANGGRAPH`；**删除** `ENGINE` 常量。
  - L24-30：新增 `ENGINES = ("minigraph", "langgraph")`、`ENGINE_ENV = "BUGFIX_ENGINE"`、`_INSTALL_HINT`。
  - L33-61：新增 `resolve_engine() -> (name, END, StateGraph)`：读 env（strip + lower，空值保持自动选择）；非法值 `ValueError`（消息含该值）；强制 langgraph 未安装 `RuntimeError`（消息含 `BUGFIX_ENGINE=langgraph` 与安装提示）；强制 minigraph 时从 `.minigraph` 局部导入。
  - L64-71：`__all__` 移除 `ENGINE`，加入 `ENGINES` / `ENGINE_ENV` / `resolve_engine`。
- `src/bugfix_loop/graph.py`
  - L11：`from . import nodes` + `from .runtime import END, StateGraph` → `from . import nodes, runtime`。
  - L44：`build_graph()` 内首行 `_name, END, StateGraph = runtime.resolve_engine()`。
- `src/bugfix_loop/cli.py`
  - L15：`from . import __version__` → `from . import __version__, runtime`；删除 `from .runtime import ENGINE`。
  - L104-106：`engine` 子命令在 `main()` 的 try 内 `name, _end, _graph = runtime.resolve_engine()` 后 `_emit({"engine": name})`。
- `README.md` L28-38：「快速开始」补充 `BUGFIX_ENGINE` 用法（强制 minigraph / 强制 langgraph 未安装退出码 1）与自动选择说明。
- `pyproject.toml` L11-12：许可证占位注释（类型未定，不擅自选型；确定后在此加 `license` 字段）。

### 新增

- `.github/workflows/ci.yml`
  - L8-25 `test` job：矩阵 `os: [ubuntu-latest, macos-latest]` × `python-version: ["3.10", "3.12", "3.13"]`，命令恰为 `PYTHONPATH=src python3 -m unittest discover -s tests -q`；无 Windows runner（测试写死 `python3`，Windows 不在本票范围）。
  - L27-47 `package` job：`python3 -m build` → 临时 venv → `pip install dist/*.whl` → `bugfix-loop --version` → `pip show bugfix-loop | grep -Eq '^Requires: *$'`（断言零运行时依赖）。
  - L49-60 `parity` job：`pip install -e ".[langgraph]"` 后才跑 `python3 -m unittest tests.test_engine_parity -v`。
- `LICENSE`：根目录许可证占位文件（版权行 + 明确「许可证类型未定、保留所有权利」+ TODO 替换）。
- `tests/test_engine_parity.py`
  - L1-15：模块 docstring，含**已知分歧表**（递归超限：minigraph `RuntimeError` vs LangGraph `GraphRecursionError`；只比较「是否超限」布尔，不把单侧超限归一化为相等）。
  - L53：`_KNOWN_DIVERGENCES = {("RuntimeError", "GraphRecursionError")}`。
  - L64-84：`_recursion_outcome(engine)`：内存里建自环图，`invoke(..., config={"recursion_limit": 3})`，返回 `{exceeded, type}`。
  - L128-146：`cli()` 子进程跑 CLI（`PYTHONPATH=src`、`BUGFIX_ENGINE=<engine>`、`BUGFIX_LLM_PROVIDER=mock`，清掉 API key）。
  - L151-158：`normalized()` 去掉 `artifacts_dir` / `thread_id`，`artifacts` 只取 basename，其余按 `runner._RESULT_FIELDS` 取字段。
  - L161-180：场景① 正常到门禁 `awaiting_approval`。
  - L167-180：场景② `--auto-approve` → `done` 且 `approved`。
  - L182-196：场景③ verify 连续失败 → `failed` 且 `attempts == max_attempts == 2`。
  - L198-209：场景④ intake 非法任务（缺 `bug`）→ `failed` 且无补丁。
  - L211-246：场景⑤ 门禁驳回后重跑 → `attempts` 递增且最终 escalate（`failed`）。
  - L247-283：**唯一顶层 test** `test_engine_parity`，`@unittest.skipUnless(runtime.HAS_LANGGRAPH, ...)`，5 个场景用 `subTest`，递归场景单独断言。

### 未改

- `tests/test_bugfix_loop.py`：无需适配（只引用保留的 `HAS_LANGGRAPH`，L46；现有跨引擎 smoke 仍保留在 L1093-1094）。
- `minigraph.py` / `runner.py` / `llm.py` / `nodes.py` / `state.py`。

## 2. 命令读数（本机亲跑）

1. `PYTHONPATH=src python3 -m unittest discover -s tests -q`
   ```
   Ran 54 tests in 18.448s
   OK (skipped=2)
   ```
   两个 skip 分别是 `test_bugfix_loop...test_langgraph_engine_consistency` 与 `test_engine_parity...test_engine_parity`（均因未安装 langgraph），即 `1 + parity 方法数(1) = 2`，符合 R4/R5。
2. `BUGFIX_ENGINE=minigraph PYTHONPATH=src python3 -m bugfix_loop engine`
   → `{"engine": "minigraph"}`，exit=0。
3. `BUGFIX_ENGINE=bogus PYTHONPATH=src python3 -m bugfix_loop engine`
   → exit=1；stdout 为空；stderr：`bugfix-loop: error: unknown BUGFIX_ENGINE: 'bogus' (expected one of: minigraph, langgraph)`；无 `Traceback`。
4. `BUGFIX_ENGINE=langgraph PYTHONPATH=src python3 -m bugfix_loop engine`（未安装）
   → exit=1；stdout 为空；stderr：`bugfix-loop: error: BUGFIX_ENGINE=langgraph requested but langgraph is not installed; install it with: pip install -e ".[langgraph]"`；无 `Traceback`。
5. 未设 `BUGFIX_ENGINE`：`PYTHONPATH=src python3 -m bugfix_loop engine` → `{"engine": "minigraph"}`，exit=0（与 F1 一致）。
6. YAML 校验：本机无 PyYAML（`python3 -c "import yaml"` 失败），验收命令短路不输出 `YAML_OK`；改用系统 Ruby 解析：
   `ruby -ryaml -e 'YAML.load_file(".github/workflows/ci.yml")["jobs"].keys'` → `["test", "package", "parity"]`。
7. `grep -c "def test_" tests/test_engine_parity.py` → `1`；文件内 `subTest` 场景 5 个。
8. 额外自检（临时脚本，未落盘改动）：直接以 minigraph 逐个执行 5 个场景函数 → gate=`awaiting_approval`、auto_approve=`done`、verify=`failed`(attempts=2/2)、intake=`failed`(无 patch/patch_files)、reject_then_escalate=`failed`(attempts 0→2，report 为 escalated)；`_recursion_outcome("minigraph")` → `{'exceeded': True, 'type': 'RuntimeError'}`。

## 3. 自决点

- **LICENSE 类型**：属项目所有者裁定，未擅自选型。写入占位文本（版权行 + 未授权声明 + TODO），`pyproject.toml` 同步加注释占位而非真实 `license` 字段；类型确定后替换两处即可。
- **递归场景的驱动方式**：不用子进程跑 CLI，而在进程内用 `resolve_engine()` 建自环图并 `invoke(config={"recursion_limit": 3})`。原因：只需比较「是否超限」布尔与异常类型，进程内更直接、无外部状态目录。
- **parity 场景的确定性 LLM**：子进程环境显式 `BUGFIX_LLM_PROVIDER=mock` 并删除 `BUGFIX_LLM_API_KEY`，保证两引擎走同一个 `MockLLM`。
- **runtime 仍保留导入期 END/StateGraph**：设计稿只要求保留 `HAS_LANGGRAPH`、删除 `ENGINE`；自动选择路径需要这两个符号，故只在选择逻辑上延迟。
- **YAML 校验兜底**：PyYAML 不可用时按设计稿「用 GitHub 的 workflow 校验」的替代方案，用 Ruby 的 YAML 解析器做结构校验（本机可行、不联网）。

## 4. 未完成 / 未验证项

- **langgraph 侧 parity 实跑**：本机未安装 langgraph 且禁止联网安装，`python -m unittest tests.test_engine_parity -v` 本地为 `OK (skipped=1)`；两引擎归一化 dict 相等的断言只能由 CI `parity` job（`pip install -e ".[langgraph]"`）验证。
- **package job 本地复现**：本机无 `build` / `setuptools`，且不得联网安装，故 wheel 构建、clean venv 安装、`bugfix-loop --version` 与 `pip show` 的 Requires 为空均未本地实跑，交由 CI `package` job。
- **PyYAML 缺失**：`python3 -c "import yaml; yaml.safe_load(...)"` 形式的验收未能在本机执行，已用 Ruby YAML 解析替代（见 §2.6）。
