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
