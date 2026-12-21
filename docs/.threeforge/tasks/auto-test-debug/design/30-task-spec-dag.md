# #30 设计定稿：TaskSpec + per-task DAG + 共享黑板（P1/P2）

> 状态：P1/P2 设计定稿（2026-12-21）。P3（节点内工具循环）等上游
> loop-graph-core#9；P4（自主循环 + 人审门禁）随后。
> 实现：P1/P2 已完成（2026-12-21，对抗回审 rev31 no-go → rev32 no-go → rev33 go）；
> P3 已完成（rev36 adjust → rev37 adjust → rev38 go，`tool_agent.py`）。
> P4 的边界已在实现中固化：工具循环只能选择已注册的只读工具，
> verify 红绿与 apply 写盘门禁不受 DAG 或工具循环影响。
> 定位原文与可行性判断见 GitHub issue #30。

## 1. 范围

| 阶段 | 内容 | 本仓可做 |
|------|------|----------|
| P1 | `TaskSpec` 独立数据类 + 默认 DAG 显式化（纯重构，行为不变） | 是 |
| P2 | DAG 可配置（项目覆盖阶段/条件边），schema 校验 | 是 |
| P3 | 节点内工具循环（LLM 选择 grep/probe/test），probe 接进 locate | 等上游 #9 |
| P4 | 自主循环 + 人审门禁收敛 | P3 之后 |

## 2. TaskSpec

```python
@dataclass(frozen=True)
class TaskSpec:
    task_id: str
    repo: str
    bug: str
    logs: str = ""
    test_cmd: str = ""
    build_cmd: str = ""
    max_attempts: int = DEFAULT_MAX_ATTEMPTS
    allow_write: bool = False
    adapter: str = "shell"
    test_timeout: int = DEFAULT_TIMEOUT
    repeat: int = 1
    ignore: tuple[str, ...] = ()
    artifact_globs: tuple[str, ...] = ()
    verify_kind: str = ""
    dag: DagSpec | None = None      # None = 默认 DAG
```

规则：

- `from_task_dict(data)` 复用现有类型校验；未知字段保留在 `extra`，不丢弃
- `to_state()` 生成初始 state，字段与当前 `state.json` 完全兼容
- `task.json` 无新字段时，行为与现在一致（测试基线必须不变）

## 3. DAG 模型

```python
@dataclass(frozen=True)
class DagNode:
    stage: str                    # 已注册阶段名
    next: tuple[str, ...] = ()     # 无条件后继；条件分支由阶段自己的 router 决定

@dataclass(frozen=True)
class DagSpec:
    entry: str
    nodes: tuple[DagNode, ...]
    version: int = 1
```

已注册阶段（白名单）：`intake` `classify` `locate` `repro` `fix` `verify`
`review` `gate` `finalize` `escalate`。

### 3.1 校验规则（决策）

1. **阶段白名单**：节点只能是已注册阶段，项目只能重连/裁剪，不能定义新阶段实现
2. **结构**：entry 存在；节点不重复；边只指向已声明的节点
3. **回边**：允许（默认图本身有 `verify -> locate`、`review -> locate`），但
   回边存在时 `max_attempts` 必须显式给出（任务或项目配置），否则拒绝
4. **终点**：必须能到达 `gate` / `finalize` / `escalate` 之一，否则拒绝（防止无出口环）
5. **默认 DAG**：与当前 `graph.py` 完全一致：

```
entry -> intake -> classify -> locate -> repro -> fix -> verify
verify -> review | locate(retry) | escalate
review -> gate | locate(retry) | escalate
gate -> END
finalize -> END
escalate -> END
```

### 3.2 构图

`graph.build_graph(llm, dag: DagSpec | None = None)`：

- `None` 时使用默认 `DagSpec`（行为不变）
- 否则按节点动态 `add_node`，按 `next` 与阶段 router 的映射 `add_conditional_edges`
- 校验失败抛 `ValueError`，由 CLI 在开线程前报错（不产生半成品线程）

## 4. 共享黑板

决策：**共享黑板 + 版本化**，节点按需读写。

```python
state["shared"]: dict[str, Any]          # 当前黑板
state["shared_version"]: int            # 单调递增
state["shared_history"]: list[dict]      # [{seq, node, patch}]
```

规则：

- 节点返回 `{"shared": {...}}` 时，框架做浅合并，`shared_version` 加一，
  并把 `{seq, node, patch}` 追加到 `shared_history`
- 冲突策略：后写覆盖前写，但历史保留（可回放、可审计）
- 写入上限：每节点 patch 序列化后不超过 64 KB，超过则拒绝（防 state 膨胀）
- 回放：`shared_history` 足以重建任一版本的 `shared`
- 默认 DAG 的节点暂不写黑板；P3 的工具循环才使用

## 5. 兼容与迁移

- `schema_version` 继续使用 #7 的机制；新增 `shared` 等字段为可选，旧 state 可加载
- `DagSpec` 序列化进 state（`state["dag"]`），`inspect` 可查看任务实际使用的 DAG
- `task.json` 仍是入口格式，`TaskSpec` 是内部模型

## 6. 验收判据（来自 #30）

- [ ] 同一 CLI 对两个不同项目可跑不同 DAG（记录在 state 里可查）
- [x] 任务模型是独立类，字段有类型与校验，但 task.json 仍兼容
- [x] locate 阶段能自主发起一次 debug probe 并把 dump 纳入证据（P3：`investigate` 阶段，`tool_agent.py`）

## 7. 测试计划

- `TaskSpec.from_task_dict` / `to_state` 往返，未知字段保留
- DAG 校验：未知阶段、重复节点、坏边、有回边无 `max_attempts`、无出口
- 默认 DAG 与现有 graph 等价（现有全量测试必须不变绿）
- 黑板：合并、版本递增、历史、大小上限、回放

## 8. 安全与确定性

- task.json 本来就是可信输入（`test_cmd` 是 shell），per-task DAG 不新增信任面，
  但仍做显式白名单校验
- 同一输入 + 同一 seed + MockLLM 输出可复现（测试基线）
- 写盘门禁（`gate` / `apply`）不受 DAG 可配置影响
