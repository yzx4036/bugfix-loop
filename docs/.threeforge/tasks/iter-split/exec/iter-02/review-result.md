# 锻 B 对抗代码审查：迭代 #02

## 总体裁决

**adjust** —— 引擎延迟解析、离线基线、CLI 错误契约、parity 结构和三类 CI job 均通过审查，但许可证只写了注释而没有形成 `[project].license` 元数据，未满足权威需求的明确交付项。

## 审查实跑

- `PYTHONPATH=src python3 -m unittest discover -s tests -v`：`Ran 54 tests`，`OK (skipped=2)`；两个 skip 对应既有 LangGraph smoke（`tests/test_bugfix_loop.py:1093-1094`）和新增 parity 顶层方法（`tests/test_engine_parity.py:247-248`），符合 R4/R5（`docs/.threeforge/tasks/iter-split/requirements.md:108-109`）。
- `BUGFIX_ENGINE=minigraph|bogus|langgraph|<unset> PYTHONPATH=src python3 -m bugfix_loop engine`：退出码依次为 `0/1/1/0`；两个错误分支 stdout 均为空、stderr 有原因且无 `Traceback`。捕获点在 `src/bugfix_loop/cli.py:82-112`，错误来源在 `src/bugfix_loop/runtime.py:43-61`。
- `BUGFIX_ENGINE=bogus` 下分别导入 `bugfix_loop.runtime`、`bugfix_loop.graph`、`bugfix_loop.cli`：均退出 0；环境变量只在 `resolve_engine()` 内读取（`src/bugfix_loop/runtime.py:33-45`）。
- `python3 -m unittest tests.test_engine_parity -v`：离线为 `OK (skipped=1)`，门控位置为 `tests/test_engine_parity.py:247-248`。
- 手动逐个调用 minigraph 的五个 parity 场景及递归探针：五个状态分别为 `awaiting_approval/done/failed/failed/failed`，递归结果为 `{"exceeded": true, "type": "RuntimeError"}`；场景断言位于 `tests/test_engine_parity.py:161-243`，递归断言位于 `tests/test_engine_parity.py:265-280`。
- Ruby YAML 解析得到 jobs 为 `test/package/parity`；`tomllib` 解析确认 `[project]` 不含 `license`，对应源文件 `pyproject.toml:5-15`。本机缺少 `build`、`setuptools`、PyYAML、langgraph，遵守约束未联网安装，因此 wheel 和真 LangGraph 路径仅做静态核查。

## 致命问题（阻断项）

### 1. 许可证声明没有进入项目元数据

- **问题**：`pyproject.toml` 只有两行注释，没有 `[project].license` 键；TOML 注释不会进入 wheel 的 METADATA。根目录占位文件虽明确保留所有权利，但不能替代权威需求要求的“一致的 license 声明”。
- **file:line**：`pyproject.toml:5-15`；需求明确要求根 LICENSE 与 `pyproject.toml` 声明一致（`docs/.threeforge/tasks/iter-split/design/issue-02-ci-and-engine-parity.md:36-38`），task brief 也把该文件限定为“许可证声明”（`docs/.threeforge/tasks/iter-split/exec/iter-02/task-brief.md:18-21`）。
- **失效场景**：`package` job 即使构建成功，发行元数据仍没有项目许可证声明；发布者或下游扫描器无法从 METADATA 获得许可证口径，CI 也没有检查该字段（`.github/workflows/ci.yml:35-47`）。
- **修法**：由项目所有者先确定许可证；随后用真实许可证文本替换 `LICENSE`，在 `[project]` 增加与构建后端兼容且一致的 `license` 声明，并在 package job 中检查 wheel METADATA。若本轮坚持暂不选型，则应明确把“发布许可证补齐”移出本票并修改权威需求，而不能用注释冒充声明。
- **判据**：`tomllib.load(...)["project"]` 存在 `license`；`python3 -m build` 后 wheel METADATA 的许可证字段与根 `LICENSE` 一致；现有零运行时依赖断言仍通过（`pyproject.toml:10`、`.github/workflows/ci.yml:44-47`）。

## 非阻断建议

1. 给递归探针也套一层命名 `subTest`。五个业务场景能以 `scenario=name` 定位（`tests/test_engine_parity.py:249-263`），但递归断言在循环外（`tests/test_engine_parity.py:265-280`），失败报告不会带场景标签。
2. parity 当前按设计只比较 CLI 结果契约（`tests/test_engine_parity.py:151-157`、`src/bugfix_loop/runner.py:37-49`），因此不会发现 `phase/log/verify_output/review_notes` 等内部状态差异（`src/bugfix_loop/state.py:25-56`）。这不违反本票，但若目标升级为“状态机语义完全一致”，应另列关键内部字段，不能扩张 `_RESULT_FIELDS` 破坏 CLI 契约。
3. workflow 可显式增加最小权限 `permissions: contents: read`。当前 job 只 checkout 和执行本地构建（`.github/workflows/ci.yml:7-60`），默认权限足以运行，显式声明主要用于最小权限审计。
4. 为 `resolve_engine()` 的非法值、强制缺失和强制 minigraph 增加离线自动化用例。当前实现和本次实跑通过（`src/bugfix_loop/runtime.py:33-61`），但现有全量测试只通过命令外部验收覆盖，新增普通测试不会改变 R5 的 skipped 口径。
5. 新增测试文件的分隔注释使用装饰线（`tests/test_engine_parity.py:101,159,245`），与全局“代码注释不使用装饰性符号”约定不一致；不影响功能验收，可在修阻断项时顺手清理。

## 攻击面核对表

| 攻击面 | 结论 | file:line 实证 |
|---|---|---|
| 引擎解析：环境选择延迟 | 通过 | `runtime` 导入期只探测 LangGraph 可用性并设置 `HAS_LANGGRAPH`（`src/bugfix_loop/runtime.py:15-22`）；环境读取和选择发生在函数调用期（`src/bugfix_loop/runtime.py:33-61`）。非法环境下三个模块均可导入。 |
| 引擎解析：各入口 | 通过 | `run/resume` 最终在每次装图时解析（`src/bugfix_loop/runner.py:463-468,515-518`、`src/bugfix_loop/graph.py:43-45`）；`engine` 在 `main()` 的 try 内解析（`src/bugfix_loop/cli.py:79-108`）；`inspect` 不装图，毋须解析（`src/bugfix_loop/cli.py:102-105`）。 |
| `ENGINE` 删除与残留 | 通过 | 运行时代码导出表已无 `ENGINE`（`src/bugfix_loop/runtime.py:64-70`），CLI/graph 均改调函数（`src/bugfix_loop/cli.py:15-18,104-106`、`src/bugfix_loop/graph.py:11-12,43-45`）；测试只保留 `HAS_LANGGRAPH` 引用（`tests/test_bugfix_loop.py:46,1093`）。全仓 `rg` 未发现代码残留。 |
| `HAS_LANGGRAPH` 语义 | 通过 | 其值仍只表达 `langgraph.graph` 是否可导入（`src/bugfix_loop/runtime.py:15-22`），不会随强制选择 minigraph 而失真；它继续用于离线 skip（`tests/test_engine_parity.py:247`）。 |
| 强制缺失/非法引擎 CLI 契约 | 通过 | 错误分别由 `RuntimeError`/`ValueError` 产生（`src/bugfix_loop/runtime.py:46-56`），由 `main()` 写 stderr 并返回 1（`src/bugfix_loop/cli.py:105-112`）；实跑 stdout 空且无 traceback。 |
| 未设环境变量行为 | 通过 | 空值仍按“LangGraph 可用则 LangGraph，否则 minigraph”选择（`src/bugfix_loop/runtime.py:43-45`），与 README 口径一致（`README.md:28-38`）；本机实跑仍为 minigraph。 |
| 每次 `build_graph` 解析的影响 | 通过 | 每次调用仅读取一次环境并选择已缓存的模块类（`src/bugfix_loop/graph.py:43-45`、`src/bugfix_loop/runtime.py:43-61`），无新增持久状态；局部 minigraph import 受 Python 模块缓存保护。动态切换正是本票能力。 |
| `END` / `StateGraph` 装图 | 通过 | 同一次解析返回配套的 `END` 和 `StateGraph`（`src/bugfix_loop/graph.py:44-45`），条件边与终边都使用该局部 `END`（`src/bugfix_loop/graph.py:55-79`），没有跨引擎常量混用。 |
| 单测试 + subTest 定位 | 通过 | 唯一 `def test_` 位于 `tests/test_engine_parity.py:248`；五个命名场景在 `tests/test_engine_parity.py:249-263` 的 `subTest(scenario=name)` 内，业务失败可定位到场景。递归定位不足仅列非阻断建议。 |
| 归一化是否假绿 | 通过（按本票范围） | 仅移除 home/thread 差异并保留 artifacts 顺序、仅改 basename（`tests/test_engine_parity.py:151-157`）；当前产物都直接写入 artifacts 根目录（`src/bugfix_loop/nodes.py:53-60,158-185,279-301`），basename 不会遮蔽现存子目录语义。其余比较字段正是 CLI 契约。 |
| `_RESULT_FIELDS` 覆盖关键字段 | 通过 | parity 直接复用 `_RESULT_FIELDS`（`tests/test_engine_parity.py:32-33,157`）；字段清单与 README 输出契约一致（`src/bugfix_loop/runner.py:37-49`、`README.md:51-58`），且既有测试冻结字段集合（`tests/test_bugfix_loop.py:438-454`）。auto-approve 另补 `approved` 断言（`tests/test_engine_parity.py:177-180`）。 |
| 递归单侧/双侧超限 | 通过 | 先比较两侧 `exceeded`，再强制 minigraph 必须为真；只有两侧都超限后才容许已登记的异常类型对（`tests/test_engine_parity.py:265-280`）。探针把非超限异常分类为 false（`tests/test_engine_parity.py:73-83`），不会把单侧异常归一化掉。 |
| 五场景判别力 | 通过 | gate/auto-approve/verify 耗尽/intake 非法/驳回后升级均有独立结果断言（`tests/test_engine_parity.py:161-243`）；intake 缺 `bug` 必然由节点标记 failed（`src/bugfix_loop/nodes.py:76-90`），并由条件边直接结束（`src/bugfix_loop/graph.py:39-40,55-59`）。 |
| 离线 skip 口径 | 通过 | parity 只有一个被 `skipUnless` 修饰的方法（`tests/test_engine_parity.py:247-248`），既有 smoke 仍保留（`tests/test_bugfix_loop.py:1093-1100`）；实跑为 54 tests、2 skipped，符合 `requirements.md:108-109`。 |
| workflow YAML 与触发器 | 通过 | `push`、`pull_request` 位于 `.github/workflows/ci.yml:3-5`，三个 job 位于 `.github/workflows/ci.yml:7-60`；本地 YAML 解析成功。无写权限操作，因此缺少显式 `permissions` 不阻断。 |
| `test` 矩阵 | 通过 | 2 OS × 3 Python 版本与精确离线命令位于 `.github/workflows/ci.yml:8-25`，无 Windows runner。 |
| `package` job | 通过（静态） | workflow 先安装 `build` 并执行构建（`.github/workflows/ci.yml:35-38`），再建 clean venv、装 wheel、跑版本和零依赖断言（`.github/workflows/ci.yml:39-47`）；构建后端依赖由隔离构建读取 `pyproject.toml:1-3`。本机缺依赖，未越权联网复现。 |
| `parity` job | 通过（待 CI 真机） | extra 安装步骤严格先于 parity 命令（`.github/workflows/ci.yml:49-60`），本地因缺 LangGraph 按设计 skip。 |
| CLI JSON 字段与退出码 | 通过 | `_emit` 仍以 `indent=2`、`ensure_ascii=False` 输出（`src/bugfix_loop/cli.py:37-41`）；结果字段冻结测试通过（`tests/test_bugfix_loop.py:438-454`）；业务失败 exit 0 / 运行错误 exit 1 的 README 契约位于 `README.md:51-58`。 |
| 离线基线 | 通过 | `dependencies=[]` 保持不变（`pyproject.toml:10`），LangGraph 仍是 extra（`pyproject.toml:14-15`）；实跑 54 tests 全绿、2 skipped。 |
| LICENSE 占位 | **问题（同阻断项 1）** | 文本明确写明 placeholder、未授权和 TODO（`LICENSE:3-14`），因此不会把自己伪装成 MIT/Apache 等已选许可证；但它不是最终发布许可证，且 `pyproject.toml:5-15` 没有真实 license 键，整体交付不完整。 |
| 白名单 | 通过 | `git status --porcelain` 仅含 `README.md`、`pyproject.toml`、`src/bugfix_loop/{cli,graph,runtime}.py`、`.github/workflows/ci.yml`、`LICENSE`、`tests/test_engine_parity.py` 与允许的 `exec/iter-02` 产物；对应白名单见 `docs/.threeforge/tasks/iter-split/exec/iter-02/task-brief.md:11-23`。`tests/test_bugfix_loop.py` 未改。 |

