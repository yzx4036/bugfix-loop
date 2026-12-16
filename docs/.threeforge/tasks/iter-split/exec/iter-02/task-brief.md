# 编码任务书：迭代 #02 CI 门禁与双引擎 parity 验证

> 权威需求：`docs/.threeforge/tasks/iter-split/design/issue-02-ci-and-engine-parity.md`（先全文读完，不得改写判据）
> 事实表/裁定：`docs/.threeforge/tasks/iter-split/requirements.md`
> 角色：coder 只改代码并自跑测试；**不得** git add/commit/push，不写设计文档。

## 1. 范围

实现设计稿 §范围 A（CI 与打包）、B（引擎解析延迟）、C（parity 测试）全部内容，并让 §验收判据 每一条都有对应证据。

## 2. 文件白名单（只允许改这些）

- `src/bugfix_loop/runtime.py`
- `src/bugfix_loop/graph.py`
- `src/bugfix_loop/cli.py`
- `tests/test_engine_parity.py`（新增）
- `tests/test_bugfix_loop.py`（仅当必须适配 `ENGINE` 常量删除）
- `.github/workflows/ci.yml`（新增）
- `LICENSE`（新增；许可证类型未定 → 留占位并标注，见设计稿）
- `pyproject.toml`（仅许可证声明）
- `README.md`（`BUGFIX_ENGINE` 用法）

**禁改**：`minigraph.py`、`runner.py`、`llm.py`、`nodes.py`、`state.py`、`docs/**`、`.github/workflows` 之外的 CI 配置。

## 3. 前置条件

- 本票在 #01 验收并提交之后开工（两票都改 `cli.py` / `README.md`）。
- 本机未安装 langgraph → parity 测试离线必须 skip（恰好多 1 个 skip），但 `resolve_engine()`、`BUGFIX_ENGINE` 非法值、未安装时的干净报错必须离线可测。

## 4. 验收命令（必须亲跑并贴读数）

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -q            # 期望 OK，skipped = 1 + parity 方法数
BUGFIX_ENGINE=minigraph PYTHONPATH=src python3 -m bugfix_loop engine
BUGFIX_ENGINE=bogus PYTHONPATH=src python3 -m bugfix_loop engine; echo "exit=$?"   # 期望 exit=1、stderr 含 bogus、无 Traceback
python3 -c "import yaml" 2>/dev/null && python3 -c "import yaml; yaml.safe_load(open('.github/workflows/ci.yml'))" && echo YAML_OK
```

## 5. 纪律

1. 不得为过测试改判据或删测试；实现与测试冲突时以设计稿为准并在结果里记录。
2. 设计稿未覆盖的歧义：最小改动自决，并单列「自决点」。
3. 完成后写 `docs/.threeforge/tasks/iter-split/exec/iter-02/coding-result.md`：file:line 级改动、命令读数、自决点、未完成项。
4. 不得联网安装 langgraph（本机无网络保证）；涉及 langgraph 的断言写成 skipUnless + 文档说明。
5. UTF-8 读写。
