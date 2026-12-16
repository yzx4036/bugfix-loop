# 技术债：CI 门禁与双引擎 parity 验证

标签建议: tech-debt, testing
依赖: 无（原两票的 `#06 → #01` 依赖被合并吸收）
规模: L（由两张 M 合并：workflow 三 job + 引擎解析 + parity 模块 + LICENSE；R7）

## 背景

仓库没有任何自动化门禁，而自称 LangGraph 项目的真机路径又长期没被验证：

- 无 CI 配置：根目录没有 `.github/`（实证：`ls -a` 输出中无 `.github`）。
- 无 LICENSE：根目录只有 `.env.example`、`.gitignore`、`docs`、`examples`、`pyproject.toml`、`README.md`、`src`、`tests`（实证：`ls -a`）。
- 测试基线靠手跑：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → 21 tests OK（1 skipped）（F10）。
- 打包从未被验证：`pyproject.toml` 定义了 console script `bugfix-loop = "bugfix_loop.cli:main"`（实证：pyproject.toml:15-16），但没有「装进干净环境还能跑」的证明。
- `runtime.py` 在导入时二选一：优先 `langgraph.graph`，`ImportError` 才降级 `minigraph`（实证：runtime.py:9-18；F1）；本机当前 `ENGINE == "minigraph"`（F1）。
- 唯一的跨引擎一致性测试被 `HAS_LANGGRAPH` 门控，离线永远 skip（实证：tests/test_bugfix_loop.py:270-277）；minigraph 侧有单测（实证：tests/test_bugfix_loop.py:235、244、251、259），LangGraph 侧没有任何对应断言。
- 递归上限是手算的 `16 + max_attempts * 6`（实证：runner.py:130-133；F12），公式是否正确只有真机跑过才知道。
- CLI 顶层就直接 import 引擎（实证：cli.py:15-20），若在 `runtime` 里抛错，会绕过 `main()` 的无 traceback 错误处理（实证：cli.py:107-112）。

后果：回归靠自觉；装了 langgraph 的用户可能踩到 minigraph 上从未出现的行为差异，而 CI 永远绿。

## 目标

1. 每次 push / PR 自动跑离线测试基线；wheel 能被干净安装并执行。
2. 能在同一份代码上强制选择引擎，错误走 CLI 既有契约。
3. 一组固定场景在两个引擎下产出可比较的结果，差异有断言、已知分歧有清单；CI 有装了 `.[langgraph]` 的 job 真跑 parity，离线 job 仍全绿且恰好多 1 个 skip。
4. 发布前提 LICENSE 补齐。

## 范围（做什么）

### A. CI 与打包（.github/workflows/ci.yml、LICENSE）

- 新增 `.github/workflows/ci.yml`：
  - job `test`：矩阵 `os: [ubuntu-latest, macos-latest]` × `python-version: ["3.10", "3.12", "3.13"]`（下限来自 `requires-python = ">=3.10"`，实证：pyproject.toml:9）；步骤执行 `PYTHONPATH=src python3 -m unittest discover -s tests -q`。
  - 不含 Windows runner：测试里的 `test_cmd` 写死 `python3`（实证：tests/test_bugfix_loop.py:90），Windows 上不保证存在；Windows 支持不在本票范围（线程锁票的 Windows 分支因此标注「未在 CI 验证」）。
  - job `package`：`python3 -m build` → 建临时 venv → `pip install dist/*.whl` → `bugfix-loop --version`。
  - job `parity`：`pip install -e ".[langgraph]"` 后跑 `python -m unittest tests.test_engine_parity -v`（见 C）。
- 补 `LICENSE`：许可证类型属项目所有者裁定，不擅自选型；本票只要求根目录存在许可证文件，并在 `pyproject.toml` 增加一致的 `license` 声明（待验证：类型确定后检查 `python3 -m build` 产物的 METADATA）。
- 后续（本票不做）：ruff / mypy / CHANGELOG / README 开发说明。

### B. 引擎解析延迟（runtime.py / graph.py / cli.py）

- `runtime.py` 把解析延迟到可捕获函数：
  - `resolve_engine()`：读 `BUGFIX_ENGINE`（`minigraph` / `langgraph`；未设时保持现有自动选择，F1），返回 `(name, END, StateGraph)`（均为新增符号，待验证：`grep -rn "resolve_engine\|BUGFIX_ENGINE" src` 当前无匹配）。
  - 强制 `langgraph` 但未安装 → `RuntimeError`（消息含 `BUGFIX_ENGINE=langgraph` 与安装提示）。
  - 非法值 → `ValueError`（消息含该值）。
  - 模块导入永不因引擎选择抛错；`HAS_LANGGRAPH` 常量保留（实证：tests/test_bugfix_loop.py:29 引用它），`ENGINE` 常量删除（唯一口径是 `resolve_engine()`）。
- `graph.py`：删除模块级 `from .runtime import END, StateGraph`（实证：graph.py:12），在 `build_graph` 内调 `resolve_engine()`。
- `cli.py`：删除模块级 `from .runtime import ENGINE`（实证：cli.py:19），`engine` 子命令在 `main()` 的 try 内调 `runtime.resolve_engine()` 并输出 `{"engine": name}`（实证：cli.py:105-106）。
- README「快速开始」补 `BUGFIX_ENGINE` 用法（实证：README.md:28-33 现有引擎切换说明）。

### C. Parity 测试（tests/test_engine_parity.py）

- **单一顶层 test** `test_engine_parity`（`@unittest.skipUnless(HAS_LANGGRAPH, ...)`），内部用 `with self.subTest(scenario=...)` 覆盖 ≥5 场景（R5）。
- 通过子进程跑 CLI（`PYTHONPATH=src`、`BUGFIX_ENGINE=<engine>`），读 `state.json` 后归一化比较。
- 归一化：去掉 `artifacts_dir`、`thread_id`；`artifacts` 只取 basename；其余 `_RESULT_FIELDS` 原样比较（实证：runner.py:29-40）。
- 场景：① 正常到门禁 `awaiting_approval`；② `--auto-approve` → `done` 且 `approved`；③ verify 连续失败 → `failed` 且 `attempts == max_attempts`；④ intake 非法任务 → `failed` 且无补丁；⑤ 门禁驳回后重跑 → `attempts` 递增且最终 escalate。
- 递归场景单独断言：两引擎「是否超限」布尔必须相等；都超限时只把异常类型差异记入已知分歧表（`RuntimeError` vs `GraphRecursionError`），**不得**把单侧超限归一化为相等。

## 非目标（明确不做）

- 不引入 poetry / uv / hatch；不配置 PyPI 发布 workflow；不做覆盖率门禁。
- 不做 Windows runner（见范围）。
- 不改运行时行为、CLI 契约或 JSON 字段（F11）。
- 不要求两引擎 `log` 文本逐字相同（只比较语义字段）。
- 不把 langgraph 变成必装依赖（F14：`dependencies = []`，它是可选 extra）。
- 不重写 minigraph 去模仿 LangGraph 的全部 API。
- 不在离线环境跑 parity（必须 skip，保持基线绿）。
- 不迁移现有 smoke（理由见验收）。

## 验收判据

- [ ] `.github/workflows/ci.yml` 存在且 YAML 可解析（待验证：`python3 -c "import yaml; yaml.safe_load(open('.github/workflows/ci.yml'))"`；PyYAML 不可用时用 GitHub 的 workflow 校验）。
- [ ] `test` job 矩阵显式包含 ubuntu-latest / macos-latest 与 3.10 / 3.12 / 3.13，命令恰为 `PYTHONPATH=src python3 -m unittest discover -s tests -q`。
- [ ] 本地等价命令 → `OK` 且 skipped 数等于预期（parity 模块合入前 1，合入后 2；F10，R4/R5）。
- [ ] `package` job：`python3 -m build` 成功产出 `dist/*.whl`；clean venv 中 `pip install dist/*.whl` 后 `bugfix-loop --version` 退出 0，输出 `bugfix-loop 0.1.0`（实证：cli.py:55 的格式）。
- [ ] clean venv 中 `pip show bugfix-loop` 的 Requires 为空（F14：`dependencies = []`，实证：pyproject.toml:10）（待验证：安装后断言）。
- [ ] `LICENSE` 存在于根目录。
- [ ] 离线环境跑测试基线仍然全绿，不因 CI 文件新增运行时依赖。
- [ ] `BUGFIX_ENGINE=minigraph bugfix-loop engine` → `{"engine": "minigraph"}`。
- [ ] `BUGFIX_ENGINE=langgraph` 已安装 → `{"engine": "langgraph"}`；未安装 → 退出码 1、stderr 含说明、**stdout 为空且无 `Traceback`**。
- [ ] `BUGFIX_ENGINE=bogus bugfix-loop engine` → 退出码 1、stderr 含 `bogus`、无 `Traceback`、stdout 为空。
- [ ] 未设 `BUGFIX_ENGINE` 时行为与今天一致（F1）。
- [ ] `grep -c "def test_" tests/test_engine_parity.py` == 1，且模块内 subTest 场景 ≥5。
- [ ] 已装 langgraph：`python -m unittest tests.test_engine_parity -v` 全场景通过，每场景两引擎归一化 dict 相等。
- [ ] 递归场景：单侧超限即失败；双侧超限只记录异常类型差异。
- [ ] 已知分歧表（测试文件顶部注释）至少记录一条：递归超限异常类型不同（`RuntimeError` vs `GraphRecursionError`）。
- [ ] CI `parity` job 存在且只在安装 extra 后运行；现有 smoke 保留不迁（迁走会变成 1 skipped，违反 R4/R5）。

## 实施提示

- 落点：`.github/workflows/ci.yml`（新增）、`LICENSE`（新增）、`pyproject.toml`（许可证声明，可选）、`runtime.py:9-18`、`graph.py:12`、`cli.py:15-20`、`tests/test_engine_parity.py`（新增）、`README.md:28-33`。
- 陷阱：tests/test_bugfix_loop.py:270 的 langgraph 用例离线 skip 是预期；`test` job 不要因 1 skipped 判失败（unittest 退出码仍为 0）。
- 陷阱：`python3 -m build` 需要 `build` 包，workflow 里显式安装。
- 陷阱：矩阵里的 Python 版本必须与 `requires-python` 兼容，不要写 3.9。
- 陷阱：`ENGINE` 现在是导入期常量（实证：runtime.py:13、runtime.py:18），测试必须用子进程或 `importlib.reload`，不能只改环境变量后继续用已导入模块。
- 陷阱：两引擎的 artifacts 路径前缀不同（各自 home），比较前统一成 basename。
- 陷阱：parity 必须用确定性的 `MockLLM`（实证：llm.py:52-109），不能用真实 provider。
- 相关测试位置：无需新增其他测试；workflow 用 YAML 解析 + 一次实际执行验证（待验证：`act` 可用时）、`tests/test_bugfix_loop.py:270-277` 保留为 smoke。

建议索引: CI 门禁与双引擎一致性 → 墨典:_KnowledgeBase/memory/ 下工程化条目#CI基线
