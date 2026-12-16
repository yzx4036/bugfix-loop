# 任务书：bugfix-loop 迭代拆分 issue 设计

> 真源是仓内 `README.md`（当前唯一需求真源）；本文件是任务书，只引用不另立口径。
> 任务目录：`docs/.threeforge/tasks/iter-split/`

## 1. 背景与定位

bugfix-loop 是基于 LangGraph 的 Bug 修复循环图：分类 → 定位 → 复现 → 出补丁 → 验证 → 对抗审查 → 人工门禁，无网络环境自动降级到零依赖的 minigraph 引擎（README.md:3）。当前 v0.1.0，21 个 unittest（离线跑，1 个在 langgraph 未安装时跳过）。

本轮目的：**从现状发掘候选迭代，收敛成一批可独立执行、依赖无环的 GitHub Issue**。只做设计，不写实现代码。

## 2. 已核实事实表 F1…F10（编排层亲验，引用时不得改名）

| # | 事实 | 实证 |
|---|---|---|
| F1 | 引擎适配：优先真 langgraph，ImportError 时降级 minigraph；本机当前 `ENGINE == "minigraph"`（langgraph 未安装） | runtime.py:9-18 |
| F2 | 图装配入口 `build_graph(llm)`；LLM 节点集合为 `_LLM_NODES` 元组 | graph.py:43-81, graph.py:17-29 |
| F3 | 路由函数 `route_entry` / `route_verify` / `route_review`；重试预算默认 `DEFAULT_MAX_ATTEMPTS = 3` | nodes.py:72, nodes.py:222, nodes.py:252, nodes.py:24 |
| F4 | 状态 `BugFixState(TypedDict, total=False)`；`artifacts` / `log` 用 `operator.add` 归约 | state.py:14-56 |
| F5 | 持久化 `save_state` 为原子写（同目录 `.tmp` + `os.replace`）；线程根 `<home>/.bugfix-loop/threads/` | runner.py:148-164, runner.py:50-51 |
| F6 | **已知限制：并发 resume 同一线程没有文件锁**（单次写入原子，读-改-写整体不互斥） | README.md:62 |
| F7 | `allow_write` 是预留字段；补丁只写线程产物目录，不回写仓库 | state.py:23, README.md:84 |
| F8 | `test_cmd` / `build_cmd` 经 `shell=True` 执行；文件读取与 grep 受 `safe_repo_path` / 符号链接约束 | tools.py:19-37, tools.py:40-46, tools.py:58-99 |
| F9 | LLM 适配层三 provider（mock / openai-compatible / anthropic），urllib 直连，超时参数默认 120s，无重试与错误分类 | llm.py:47-53, llm.py:123, llm.py:192-214 |
| F10 | 测试基线：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → 21 tests OK（1 skipped）；跨引擎一致性测试受 `HAS_LANGGRAPH` 门控 | tests/test_bugfix_loop.py:270 |

补充事实（同样已核实）：

| # | 事实 | 实证 |
|---|---|---|
| F11 | CLI 输出契约：stdout JSON `indent=2` `ensure_ascii=False`；错误写 stderr、退出码 1 | cli.py:38-42, README.md:46-53 |
| F12 | 递归上限 `16 + max_attempts * 6`（LangGraph 按超级步计数） | runner.py:130-133 |
| F13 | 已存在非空线程目录会被拒绝复用 | runner.py:201-205 |
| F14 | 包零运行时依赖（`dependencies = []`），langgraph 是可选 extra | pyproject.toml:10-13 |

## 3. 本轮目标

1. 先发散候选池（起点见 §5，可增删），再**收敛**为 4~6 个 issue；
2. 每个 issue 写清：背景 / 目标 / 范围 / 非目标 / 可测验收判据 / 依赖 / 规模 / 标签建议；
3. 产出总览 `00-iteration-map.md`：候选池 → 收敛结果（说明被合并或砍掉的项及理由）→ 依赖图（无环）→ 建议发布顺序。

## 4. 产物清单与格式

全部写到 `docs/.threeforge/tasks/iter-split/design/`：

```
design/00-iteration-map.md        # 总览（候选池/收敛/依赖/排序）
design/issue-01-<slug>.md          # 每 issue 一份，编号 = 建议发布顺序
design/issue-02-<slug>.md
...
```

每份 issue 文件的**第一行是标题**（`# <类型>: <一句话>`），随后紧跟正文，全文可直接作为 `gh issue create --title ... --body-file` 的正文使用：

```markdown
# <Issue 标题>

标签建议: <enhancement|bug|tech-debt|testing|security 等>
依赖: #<本地编号> | 无
规模: S | M | L（并给一句理由）

## 背景
为什么要做：现状 + 痛点（带 `file:line` 实证）。

## 目标
做完之后世界变成什么样（1~3 条）。

## 范围（做什么）
- ...

## 非目标（明确不做）
- ...

## 验收判据
- [ ] 可执行、可断言的条目（测试命令 / 断言 / 字段），不接受「体验更好」这类主观项
- [ ] ...

## 实施提示
落点 file:line、已知陷阱、相关测试位置。
```

## 5. 已定决策（不要重问）

- **介质是 GitHub Issues**：本轮只产出 markdown 正文文件，**不直接调用 gh**，不 git init、不建仓库（发布是后续阶段）。
- 项目当前**不是 git 仓库**，issue 编号只是建议发布顺序，不代表已有编号。
- 迭代方向**由你从现状发掘**：从代码缺口、README 已知限制、可扩展点、工程质量四个方向发散，再收敛。
- 候选池起点（供参考，可增删改）：并发安全（F6 文件锁）、补丁应用（F7 `allow_write` 真能力 / `apply` 子命令）、LLM 健壮性（F9 重试/超时/错误分类）、LangGraph 真机一致性验证（F1/F10 的 skip）、状态 schema 版本与迁移、工程化（CI/类型检查/发布）。
- 规模目标 4~6 个 issue；每个 issue ≤ 120 行。
- **全中文**（代码标识符、命令、字段名保持原文）。
- 设计-only：不写实现代码，不修改 `src/`、`tests/`。

## 6. 约束与红线

1. **不得推翻 README 既有契约**：CLI 子命令与 JSON 字段（F11）、退出码、离线零依赖可跑（F14）、minigraph 与 langgraph 行为一致性。
2. 验收判据必须是**可执行的测试口径**（命令 + 期望输出，或具体断言），并优先复用现有测试骨架（unittest，离线）。
3. 依赖必须**无环**，且每个被依赖项在同一批 issue 内或明确标注「已存在」。
4. 每个新增的符号 / 命令 / 参数 / 路径 / 字段，写进文档前必须自己 grep 或 `--help` 核实，并紧跟 `（实证：file:line）` 或 `（待验证：验证方法）`。引用事实表 F1…F14 时**不得改写为别的名字**。
5. issue 之间不得重复覆盖同一工作；同一工作只归属一个 issue（依赖关系用「依赖」字段表达）。
6. 若某个候选依赖外部条件（如安装 langgraph、联网），验收判据里必须写「不可用时如何 skip」，保持离线基线绿。

## 7. 裁定表

| # | 冲突项 | 真源原值 | 本任务书 / 代码实况 | 裁定 | 依据 |
|---|---|---|---|---|---|
| R1 | issue 介质 | README 未规定 | 项目非 git 仓库、无远程 | 产物 = GitHub Issue 正文 markdown；发布在后续阶段 | 用户 2026-12-16 拍板 |
| R2 | 迭代方向来源 | 无迭代清单 | 代码缺口 + README:62 已知限制 | 由设计轮从现状发掘并收敛 | 用户 2026-12-16 拍板 |
| R3 | 中文/英文 | README 英文为主 | 团队默认中文 | 设计文档全中文，标识符原文 | ~/AGENTS.md |
| R4 | 基线 skipped 数 | F10：当前 21 tests OK（1 skipped） | #06 新增 parity 模块离线 skip 后，全量 discover 为 2 skipped | 基线判据统一写成「`OK` 且 skipped 数等于预期（#06 前 1，#06 后 2）」，禁止多份 issue 各自写死 `skipped=1` | A4 证据核验（2026-12-16） |
| R5 | parity 模块的 skipped 计数（AMEND R4，不覆盖 R4 原文） | R4：`skipped` 数等于预期（#06 前 1，#06 后 2） | parity 若用多个测试方法，skip 数会随方法数增长，原稿可得 1/2/5 等不同读数（REVIEW-CODEX.md §2） | R4 的 skipped 数按「1 + parity 模块测试方法数」计；本轮强制 parity 用单一顶层 test + subTest ⇒ 离线全量恰为 2 skipped | 编排层裁定 rev1（M8） |
| R6 | 合并票的行数上限 | 每份 issue ≤120 行 | 按相关性合并两票后，判据总量不变，硬压 120 行必然删判据 | 合并票上限 ≤200 行；不得为过门删除任何验收判据（只压表述） | 用户 2026-12-16「按相关性合并」；A5.4 压缩纪律 |
| R7 | 规模枚举 | S / M / L | 合并票工作量超 L | 合并票允许标 `XL` 并注明「由两张 L 合并」 | 同上 |

## 8. 成功标准（编排层验收口径）

- 每份 issue 正文能被直接发布，无需改写；
- 每个 issue 可独立执行，依赖显式且无环；
- 收敛池里被合并/砍掉的候选有理由，不悄悄消失；
- 验收判据都能落到具体命令或断言。

## 9. 执行要求（违反即失败）

1. 直接写文件，不要停留在计划/等待批准——非交互模式无人批准。
2. **增量落稿**：`00-iteration-map.md` 最先写完并立即落盘，然后逐个 issue 推进；禁止「全部想好再一起写」。
3. **禁全景重规划**：事实表已给足锚点，只读与本题直接相关的 2~4 个文件即开写。
4. 每份文档 ≤150 行，超长拆分；全中文。
5. 完成后更新 `status.json` → `{"status":"ready_for_review"}`。
6. 输出每份文档路径和行数 + 一句设计要点总结。
7. 产物末尾附一行：`建议索引: <关键词> → 墨典:<建议相对路径>#<节>`。
