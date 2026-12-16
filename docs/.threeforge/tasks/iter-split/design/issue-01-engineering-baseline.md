# 技术债：离线测试 CI 与 wheel 安装冒烟基线

标签建议: tech-debt, testing
依赖: 无
规模: M（一个 workflow + LICENSE；含 2 OS × 3 Python 矩阵与 clean-venv 安装冒烟，不是 S）

## 背景

当前仓库没有任何自动化门禁，回归完全依赖开发者自觉：

- 无 CI 配置：根目录没有 `.github/`（实证：`ls -a` 输出中无 `.github`）。
- 无 LICENSE：根目录只有 `.env.example`、`.gitignore`、`docs`、`examples`、`pyproject.toml`、`README.md`、`src`、`tests`（实证：`ls -a`）。
- 测试基线靠手跑：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → 21 tests OK（1 skipped）（F10）。
- 打包从未被验证：`pyproject.toml` 定义了 console script `bugfix-loop = "bugfix_loop.cli:main"`（实证：pyproject.toml:15-16），但没有任何「装进干净环境还能跑」的证明。

## 目标

1. 每次 push / PR 自动跑离线测试基线。
2. 一条命令打出 wheel，并在 clean venv 里安装后 `bugfix-loop --version` 成功。
3. 发布前提 LICENSE 补齐。

## 范围（做什么）

- 新增 `.github/workflows/ci.yml`：
  - job `test`：矩阵 `os: [ubuntu-latest, macos-latest]` × `python-version: ["3.10", "3.12", "3.13"]`（下限来自 `requires-python = ">=3.10"`，实证：pyproject.toml:9）；步骤执行 `PYTHONPATH=src python3 -m unittest discover -s tests -q`。
  - 不含 Windows runner：测试里的 `test_cmd` 写死 `python3`（实证：tests/test_bugfix_loop.py:90），Windows 上不保证存在；Windows 支持不在本票范围（#02 的 Windows 分支因此标注「未在 CI 验证」）。
  - job `package`：`python3 -m build` → 建临时 venv → `pip install dist/*.whl` → `bugfix-loop --version`。
- 补 `LICENSE`：许可证类型属项目所有者裁定，不擅自选型；本票只要求根目录存在许可证文件，并在 `pyproject.toml` 增加一致的 `license` 声明（待验证：类型确定后检查 `python3 -m build` 产物的 METADATA）。
- 后续（本票不做）：ruff / mypy / CHANGELOG / README 开发说明，等核心链路稳定后另开。

## 非目标（明确不做）

- 不引入 poetry / uv / hatch；不配置 PyPI 发布 workflow。
- 不做覆盖率门禁。
- 不做 Windows runner（见范围）。
- 不改运行时行为、CLI 契约或 JSON 字段（F11）。

## 验收判据

- [ ] `.github/workflows/ci.yml` 存在且 YAML 可解析（待验证：`python3 -c "import yaml; yaml.safe_load(open('.github/workflows/ci.yml'))"`；PyYAML 不可用时用 GitHub 的 workflow 校验）。
- [ ] `test` job 矩阵显式包含 ubuntu-latest / macos-latest 与 3.10 / 3.12 / 3.13，命令恰为 `PYTHONPATH=src python3 -m unittest discover -s tests -q`。
- [ ] 本地等价命令 → `OK` 且 skipped 数等于预期（#06 前 1，#06 后 2）（F10，R4/R5）。
- [ ] `package` job：`python3 -m build` 成功产出 `dist/*.whl`；clean venv 中 `pip install dist/*.whl` 后 `bugfix-loop --version` 退出 0，输出 `bugfix-loop 0.1.0`（实证：cli.py:55 的格式）。
- [ ] clean venv 中 `pip show bugfix-loop` 的 Requires 为空（F14：`dependencies = []`，实证：pyproject.toml:10）（待验证：安装后断言）。
- [ ] `LICENSE` 存在于根目录。
- [ ] 离线环境跑测试基线仍然全绿，不因 CI 文件新增运行时依赖。

## 实施提示

- 落点：`.github/workflows/ci.yml`（新增）、`LICENSE`（新增）、`pyproject.toml`（许可证声明，可选）。
- 陷阱：tests/test_bugfix_loop.py:270 的 langgraph 用例离线 skip 是预期；`test` job 不要因 1 skipped 判失败（unittest 退出码仍为 0）。
- 陷阱：`python3 -m build` 需要 `build` 包，workflow 里显式安装。
- 陷阱：矩阵里的 Python 版本必须与 `requires-python` 兼容，不要写 3.9。
- 相关测试位置：无需新增测试；workflow 用 YAML 解析 + 一次实际执行验证（待验证：`act` 可用时）。

建议索引: CI 门禁与 wheel 冒烟 → 墨典:_KnowledgeBase/memory/ 下工程化条目#CI基线
