# 迭代地图：自动化测试与调试能力（iter-05 起）

> 来源：2026-12-18 与小贤哥的需求讨论（自动化测试方向 + 游戏项目自动化调试）。
> 真源：仓内 `README.md`；本批不推翻既有契约（CLI 子命令、JSON 字段、退出码、离线零依赖、双引擎一致）。
> 前序：iter-split 的 #1-#6 已全部 CLOSED（exec/iter-01..04）。

## 1. Issue 清单（11 票）

| 编号 | 标题 | 规模 | 标签 | 依赖 |
|------|------|------|------|------|
| #7 | 技术债：state schema 版本化与迁移 | S | tech-debt | 无 |
| #8 | 增强：可插拔测试 adapter 框架与项目配置（沙箱排除 / 超时 / 重复运行） | XL | enhancement, testing | #7 |
| #9 | 增强：测试产物归档与 inspect 展示 | L | enhancement | #7 |
| #10 | 测试：Web/浏览器测试 adapter（Playwright，含 Cocos web 预览） | L | testing | #8, #9 |
| #11 | 测试：Godot headless 测试 adapter（GUT / gdUnit4） | M | testing | #8, #9 |
| #12 | 测试：Unity 编辑器测试 adapter（batchmode 基线 + uloop 编辑器内） | XL | testing | #8, #9 |
| #13 | 测试：移动设备测试 adapter（adb + hdc） | XL | testing | #8, #9 |
| #14 | 增强：debug probe 框架与 locate 集成（含 VS Code 启动配置生成） | L | enhancement | #7 |
| #15 | 增强：调试 adapter 第一批（DAP：Python debugpy / Node；CDP：浏览器） | XL | enhancement | #14 |
| #16 | 增强：Unity uloop 调试 adapter（pause-point / watch / dynamic code） | L | enhancement | #14, #12 |
| #17 | 文档：adapter 开发与引擎接入指南（含 JetBrains ACP 边界） | M | documentation | #10-#16 |

## 2. 「额外支持」分析（为什么这 4 票必须先有）

需求讨论里显式提出的是 7 个功能方向，但要让它们真正可落地，还缺 4 项支撑：

| 支撑票 | 不做的后果 |
|--------|-----------|
| #7 schema 版本化 | 新字段（adapter/artifacts/debug）一落地，旧线程 state.json 就不可读或误读 |
| #8 adapter 框架与配置 | 引擎项目沙箱整拷 `Library/`、300s 固定超时、抖动测试没有重复策略，任何一个都会让引擎接入第一步失败 |
| #9 产物归档 | 设备/引擎日志、results.xml、trace、截图被 20k 截断丢弃，人工门禁审批无证据可看 |
| #17 文档 | adapter 只能作者自己会用；IDE 协议（DAP vs ACP）边界不写清会被误当成可自动化项 |

## 3. 依赖图（无环）

```text
#7 schema
 ├──► #8 adapter 框架 ──► #10 Web/Playwright
 │                    ├──► #11 Godot
 │                    ├──► #12 Unity 测试 ──► #16 Unity uloop 调试
 │                    └──► #13 adb/hdc
 ├──► #9 产物归档 ──（#10~#13 共用）
 └──► #14 debug probe 框架 ──► #15 DAP/CDP 调试 adapter
                                  └──（与 #16 同属调试轨）

#17 文档 依赖 #10-#16 落地内容
```

拓扑序：`#7, #8, #9, #14, #10, #11, #12, #13, #15, #16, #17`（任一合法）。

## 4. 迭代重排（iter-05 ~ iter-08）

| 迭代 | 主题 | 票 | 出轮判据 |
|------|------|----|----------|
| iter-05 | 基础设施 | #7 → #8 ∥ #9 | schema 迁移测试绿；`.bugfixignore`/超时/repeat 生效；产物归档可在 inspect 看到 |
| iter-06 | 测试 adapter 第一批（轻） | #10 ∥ #11 | 两个引擎示例各自红 → 绿；无依赖环境 skip 且基线绿 |
| iter-07 | 调试探针 | #14 → #15 | locate 能引用 dump；三个 adapter 导出统一格式 |
| iter-08 | 重目标 + 收口 | #12 ∥ #13 ∥ #16，然后 #17 | Unity/设备适配完成；文档命令实测通过 |

排序理由：

- 先基础后 adapter：没有 #7/#8/#9，后面每票都要返工。
- 轻目标先验证流程（Playwright/Godot 确定性最好），重目标（Unity 实例锁、真机串行化）放最后。
- 调试轨独立于测试轨，可在 iter-06 之后任意时间插入；#16 必须等 #12 的 uloop 前置检查。
- #17 放最后，保证文档写的是已落地的命令。

## 5. 并行轨道

```text
Track A 测试接入:  #10 ──► #12 ──► #16（调试侧汇合）
                   #11
                   #13
Track B 调试探针:  #14 ──► #15
Track C 基础设施:  #7 ──► #8 ──► #9
Track D 文档:      #17（末轮）
```

## 6. 统一约束（每票适用）

- 不推翻 README 契约；新增 CLI 字段/子命令必须同步 README 与测试。
- 需要外部条件（设备、引擎、浏览器、调试器依赖）的票：不可用时 skip，离线基线必须保持绿。
- 验收判据一律「命令 + 期望输出」或具体断言；不得为过门删判据。
- 真机/编辑器类测试必须串行化并清理现场（失败路径也清理）。
- 任务文件与 `test_cmd` 来自可信来源的前提不变（README「安全与边界」）。

## 7. 验收计划票（#18 ~ #21）

| 编号 | 验收范围 | 出口 |
|------|----------|------|
| #18 | 基础设施（#7 #8 #9） | iter-05 出轮 |
| #19 | 测试 adapter（#10 #11 #12 #13） | #10/#11 → iter-06；#12/#13 → iter-08 |
| #20 | 调试探针（#14 #15 #16） | #14/#15 → iter-07；#16 → iter-08 |
| #21 | 端到端与交付（#17 + 全系统） | iter-08 收口 |

规则：每轮出轮前，对应验收票必须全绿并附「命令 + 实际输出」证据；不允许以删除判据的方式过门。

## 8. 进度与重排（2026-12-19）

### 8.1 已实现（代码 + 离线测试全绿，214 tests OK）

| 票 | 状态 | 说明 |
|----|------|------|
| #7 | ✅ 完成 | schema 版本化与迁移 |
| #8 | ✅ 完成 | adapter 框架、`.bugfixignore`、`test_timeout`、`repeat`、`.bugfix-loop.toml` |
| #9 | ✅ 完成 | 产物归档 + inspect manifest |
| #10 | ✅ 完成 | `playwright` adapter + 真实 Chromium 验收（红→绿、report/test-results 归档、端口释放） |
| #11 | ✅ 完成 | `godot-headless` adapter + 真实 Godot 4.8 验收（`calc.gd` 红→绿） |
| #12 | 🟡 部分 | `unity-batchmode` adapter 完成；编辑器内 Play Mode 与沙箱模型冲突，归入调试/人工验证 |
| #13 | ✅ 完成 | `hdc`/`adb` adapter + 机器级设备锁；真机四判据全部通过，并修复并发探测导致的锁分裂 |
| #14 | ✅ 完成 | probe 框架、dump schema、locate 集成、VS Code 配置生成 |
| #15 | ✅ 完成 | DAP 客户端 + DAP adapter；CDP 客户端 + adapter（`cdp` extra，websocket-client），已对真实 Node inspector 验证 |
| #16 | ✅ 完成 | uloop 调试 adapter（pause-point / step / watch / 栈 / 日志归档） |
| #17 | ✅ 完成 | `docs/adapters.md`（adapter 开发、引擎接入、IDE 边界）+ README 链接 |
| #22 | 🟡 第一版 | CLI 封装 / 登录门 / automation 会话 / 小游戏 log 探针已实现；真实 IDE 验收未跑 |
| #23 | ✅ 关闭 | Unity 项目接入 uloop（预检 + 文档 + 真实 pause-point） |
| #24 | ✅ 完成 | `BUGFIX_LLM_PROVIDER=opencode`（含 opencode-go 网关 header），真实订阅冒烟通过 |
| #25 | ✅ 完成 | `opencode-plugin/`：数据层 + 视图 + TUI 侧边栏/详情/选择/折叠；node 33 测试；T9 实机验收通过（2026-12-21） |
| #27 | ✅ 预研完成 | TUI 插件 SDK 实证 + 设计定稿（`opencode-plugin/docs/design.md`）：`sidebar.content`，轮询默认 10s 可配置 |
| #28 | ✅ 迁上游关闭 | provider 登录验证；上游 loop-graph-core 已交付（63d8632），本仓 #28 已关闭 |
| #29 | ✅ 关闭 | 修复阶段缺源码上下文导致补丁幻觉（两轮不收敛）；命中行居中证据已落地 |
| #30 | ✅ 完成 | 定位与可行性（per-task DAG + 自主 loop agent）；P1-P3 落地（`task.py`、`tool_agent.py`），P4 边界固化，设计见 `30-task-spec-dag.md` |
| #26 | ✅ 已实现 | 环境失败分类、补丁目标预检、escalation 分类；项目侧 `.bugfixignore` 实测 8s 复制 + 97 passed |

另：loop-graph-core 已锚定 **v0.9.0**（`>=0.9.0,<0.10`，2026-12-28 升级），#3/#4 迁移完成并已推送。v0.9.0 带来 state.json 版本化信封（v1 envelope）与非有限 timeout 严格报错；测试已通过 `runner.load_state` 与 `assertRaises(ValueError)` 适配。

### 8.2 剩余 backlog（按优先级）

1. #31 缺陷审计：verify 判别、禁止自改测试脚本、write-denied/verify-failed 终态、mock 静默降级
2. #32 只读批量跑批：`batch --matrix` + `uloop-probe` adapter + FAIL 导出 task.json
3. #22 微信开发者工具：automator 与 IDE 2.02 协议不兼容（已取证记录）；等更旧 IDE 或官方替代方案

### 8.3 迭代合并（2026-12-28）

**已完成（iter-12 ~ iter-22 合并收口）**

| 合并段 | 涵盖原迭代 | 票 | 结论 |
|--------|-----------|----|------|
| 插件与上下文 | iter-12 | #25 #27 #29 | ✅ 插件实机验收、命中行居中证据、issue 关闭 |
| 验收与订阅 | iter-14 / 16 / 17 | #10 #11 #13 #19 #21 | ✅ Playwright / Godot / hdc 真机 / Unity / e2e 全跑通；v0.3.4 订阅模型接入；原子提交 + 5 issue 关闭 |
| 项目感知 loop agent | iter-15 / 18 / 19 / 20 / 22 | #30 | ✅ TaskSpec + per-task DAG + 共享黑板 + investigate 工具循环；rev31-rev38 最终 go；298→302 tests OK；issue 关闭 |
| 证据污染修复 | （2026-12-22 追加） | #31 关联 | ✅ grep 跳过线程/依赖目录、证据只取源码；rev39-rev40；302 tests OK |
| 上游升级 | （2026-12-21 追加） | — | ✅ loop-graph-core v0.3.5（`>=0.3.5,<0.4`），已推送 |
| 微信（阻塞） | iter-13 / 21 | #22 | 🟡 automator 与 IDE 2.02 协议不兼容，log 探针可用 |

**后续迭代（iter-23 ~ iter-25）**

| 迭代 | 主题 | 票 | 出轮判据 |
|------|------|----|----------|
| ~~iter-23~~ | ~~可信度审计与修复~~ | ~~#31（1-4）~~ | ✅ 完成（2026-12-28）：自改验证脚本拦截（test_tampered）、cannot_prove 早停、write-denied/verify-failed 分离、mock 非显式不静默降级；rev41→rev43 go；311 tests OK |
| ~~iter-24~~ | ~~只读批量跑批~~ | ~~#32~~ | ✅ 完成（2026-12-28）：`batch --matrix` + `batch-export` + `uloop-probe` adapter；rev44 no-go → rev45 adjust → rev46 go；326 tests OK |
| iter-25 | 微信自动化复开 | #22 | automator 兼容方案落地，或正式降级为 log 探针 |

依赖：iter-23 / iter-24 全本地；iter-25 需要 IDE 或小游戏运行环境。

