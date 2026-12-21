# 20-dag（#30 P2 验收：per-task DAG 与项目配置覆盖）

两个不同的项目各跑一次 bugfix-loop，DAG 来源不同：

| 项目 | DAG 来源 | DAG 特点 |
|------|----------|----------|
| `proj-a` | `task.json` 的 `dag` 字段 | `entry=intake`，跳过 `repro` |
| `proj-b` | 项目配置 `.bugfix-loop.toml` 的 `[dag]` | `entry=classify`，没有 `intake` |

两者都用 `BUGFIX_LLM_PROVIDER=mock`，项目内容取自 `acceptance/21-e2e`。

## 跑法

```powershell
pwsh -File acceptance/20-dag/run.ps1
```

## 验收判据

- [x] A 的 DAG 持久化在 `state["dag"]`，`inspect` 可查
- [x] A 真的跳过 `repro`（state 的阶段/事件里不出现）
- [x] B 的 DAG 来自项目配置（`entry=classify`）
- [x] B 没有 `intake` 阶段
- [x] 两个项目的 DAG 不同
- [x] 两次运行都 `verify_ok: true`

## 说明

- 带环的 DAG 必须显式给 `max_attempts`（两份 task 都是 3）
- 阶段白名单与 router 目标校验在开线程前执行，非法 DAG 不会产生半成品线程
- 项目 TOML 配置需要 Python 3.11+（3.10 下配置被跳过，与 CLI 行为一致）
