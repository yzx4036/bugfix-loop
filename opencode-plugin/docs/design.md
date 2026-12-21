# TUI 侧边栏插件设计（#27）

> 预研基于本机 `@opencode/plugin` SDK（`dist/tui/context.d.ts`、`dist/tui/plugin.d.ts`）与
> `@opencode/schema`（`config/plugin.d.ts`）实证，参考已安装插件 `opencode-subagent-statusline@2.1.2`。

## 1. 已确认的 API 事实

| 能力 | 声明 | 用处 |
|------|------|------|
| 插件定义 | `define({ id, setup(context) })`（`@opencode/plugin/tui`） | 插件入口；`setup` 返回可选 cleanup |
| 注册方式 | `opencode.json` 的 `plugins: Array<string \| { package, options }>` | 本地目录用字符串路径；配置走 `options` |
| 配置读取 | `Context.options: Readonly<Record<string, any>>` | `{ package, options }` 里的 options 原样传入 |
| 槽位树 | `SlotMap`：`"sidebar.content": { sessionID }`、`"sidebar.footer"`、`"session.panel": PanelInput`、`"prompt.footer.status"` | 任务列表挂 `sidebar.content`，详情挂 `session.panel` |
| 贡献方式 | `ui.slot(claim)` → 卸载函数；`SlotClaim.render(input) => JSX.Element` | 用 Solid JSX 渲染 |
| 持久 KV | `Storage.store(key, {initial})`：持久、跨热重载/重启、实例间同步 | 存放 `{sessionID: {subagentID: tasks}}` |
| 内存 KV | `Storage.memory(key, {initial})` | 高频实时值 |
| 事件/数据 | `Data.on(type, handler)`、`Data.session.list/get/root/family/status`、`Data.location.default()` | 会话族谱与项目目录 |
| 面板 | `ui.panel.open(name)` / `close()` / `toggleFullscreen()` | 详情页 |
| 交互 | `keymap`、`KeyEvent`（`@opentui/core`） | 原型后的增强 |

## 2. 决策（原「待确认」项的结论）

1. **注册**：`opencode.json` → `"plugins": ["opencode-mem@latest", { "package": "./opencode-plugin", "options": { ... } }]`。
   本地路径用字符串或 Entry 的 `package` 字段；不要改全局配置，先在开发目录验证。
2. **归属**：`bugfix-loop run` 读取 `OPENCODE_SESSION_ID` 写入线程 state（精确）；无登记时用
   `Data.location.default()` 的项目目录与线程 repo 匹配（兜底）。subagent 分组用
   `Data.session.family()` / `root()`，不猜目录。
3. **轮询**：`state.json` 由外部进程写入，`Data.on` 覆盖不到，必须轮询文件系统。
   **默认 10s**（`pollIntervalMs`，可配置，下限 1000）。每轮先 stat 线程目录 mtime，无变化跳过解析。
   `Storage.store` 持久化并跨 TUI 实例同步。
4. **home 探测**：`home` 配置项 → `BUGFIX_HOME` 环境变量 → 项目目录 → 用户 home。这里的 home 是
   「根目录」：线程在其下的 `.bugfix-loop/threads/`（与 CLI 的 `--home` 同义）。
5. **交互**：MVP 只读。`alt+j`/`alt+k` 在当前可见任务间循环选择，`alt+b` 打开 `session.panel` 详情
   （有选中项显示该线程全部字段，否则列表），`escape` 关闭。折叠待实机反馈后再做。

## 3. 配置项（`plugins[].options`）

| key | 默认 | 说明 |
|-----|------|------|
| `pollIntervalMs` | `10000` | 轮询间隔（毫秒），最小 `1000` |
| `home` | `""` | bugfix home；空 = 按 §2.4 自动探测 |
| `maxTasks` | `5` | 每个分组最多显示的任务数 |
| `showSubagents` | `true` | 是否显示 subagent 分组 |
| `hideSettled` | `false` | 隐藏 `done` / `failed` 任务 |
| `defaultCollapsed` | `false` | 分组默认折叠 |
| `sortBy` | `"updated"` | `updated` \| `created` \| `status` |

解析规则：未知 key 忽略并 debug 日志；类型不符回退默认值（不抛错，插件不能拖垮 TUI）。

### 阶段字段（`stage`）

每条线程带一个 `stage`，由 `status` + `phase` 派生（`collector.deriveStage`）：

| stage | 来源 | 含义 |
|-------|------|------|
| `intake` | entry / intake | 接收并校验任务 |
| `classify` | classify | 分类（logic / build / ...） |
| `locate` | locate | 定位可疑文件与证据 |
| `repro` | repro | 复现问题 |
| `fix` | fix | 生成补丁 |
| `verify` | verify | 验证（先红后绿） |
| `review` | review | 对抗审查 |
| `gate` | gate | 门禁中间态 |
| `finalize` | finalize | 收尾出报告 |
| `escalate` | escalate | 升级终止 |
| `running` | 未知节点 | 运行中（兜底） |
| `awaiting_approval` | status | 等待人工审批 |
| `done` | status | **完成** |
| `failed` | status | 失败 |

终止状态优先于节点：`done` / `failed` / `awaiting_approval` 直接覆盖 phase。

## 4. 架构

```
opencode-plugin/
  src/config.js      # 待实现：options 解析 + home 探测 + 默认值
  src/store.js       # 已实现：纯函数 KV（sessionID → subagentID → tasks[]）
  src/collector.js   # 已实现：读 .bugfix-loop/threads/*/state.json
  src/index.tsx      # 待实现：TUI 插件入口（define + slots + 轮询）
```

数据流：

```
state.json（原子写）
   │ collector.scanThreads(home)（mtime 短路，默认 10s 一轮）
   ▼
store.upsertTask(store, sessionID, subagentID, task)
   │ Storage.store 持久化 / memory 实时
   ▼
sidebar.content 渲染：只读 store[input.sessionID]
   ├─ 主会话：显示自己的 tasks + 各 subagent 汇总
   └─ subagent 会话：只显示自己的 tasks
```

## 5. 隔离规则（对应 #25）

- **归属在轮询**：`session_id` 记录的线程入其 root 会话桶；未记录的入 `$project` 桶（键 = 项目路径）
- **隔离在渲染**：sidebar / 选择器 / 详情只读当前会话的 root 桶（`sessionView`）；
  `$project` 桶只在 root 会话合并，且桶键与任务自身 `project_dir || repo` 双重核对
- **subagent 不显示** `$project` 桶（避免重复与串台）
- **选择器与 sidebar 共用同一视图**（同样的 `maxTasks`），选择不会落到隐藏行；详情面板可放宽上限
- `escape` 的可用性由 `panel.current()` 驱动，不用本地标志位
- 任务登记：`bugfix-loop run` 把 `session_id`（`OPENCODE_SESSION_ID`）与 `project_dir`（绝对路径）
  写入线程 state；task.json 的同名字段会被丢弃，不能伪造归属

## 6. 任务清单

- [x] T1 `src/config.js`：options 解析（默认值/类型回退/下限）+ home 探测 + node 测试
- [x] T2 `src/index.tsx`：`define({ id: "bugfix-loop", setup })` 骨架 + 卸载清理
- [x] T3 `sidebar.content`：只读列表 + 折叠（`alt+o`，`defaultCollapsed` 生效）
- [x] T4 `session.panel`：任务详情（全部字段），`alt+b` 打开，`esc` 关闭
- [x] T5 轮询调度：默认 10s、mtime+size 短路、`unref` 定时器、不阻塞主会话
- [x] T6 会话归属：`OPENCODE_SESSION_ID` 登记优先，`project_dir` 绝对路径兜底，`family/root` 聚合
- [x] T7 `bugfix-loop run` 写 sessionID/project_dir 到线程 state（本仓 CLI 改动）
- [x] T8 测试：config/view/scheduler/attribution/cached（node 33）+ Python 251
- [x] T9 原型验收：TUI 实机验收通过（2026-12-21）

对抗回审：rev22 no-go（M1-M6）→ rev23 adjust（M4/M5 仍开）→ **rev24 go**（全 CLOSED）。
过程报告见 `docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV2*.md`。

## 7. 非目标 / 验收

非目标：

- 不做写操作（不 resume / 不 apply）
- 不做跨机器同步
- 不改 bugfix-loop CLI 契约（T7 只加可选的 state 字段）

验收：

- `node --test` 全绿（数据层现有 5 个 + T8 新增）
- 原型在 `sidebar.content` 显示当前会话线程，另一会话不可见
- 空态与损坏 state.json 不崩溃
- 10s 轮询不阻塞主会话，mtime 不变时不解析
