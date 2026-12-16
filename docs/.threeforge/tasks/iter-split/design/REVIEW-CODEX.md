# bugfix-loop 迭代拆分对抗审查（Codex）

## 1. 总体裁决

**Adjust**：六票覆盖了已知限制，却漏掉了产品最核心的真实性缺口——补丁从未进入被测仓库，当前 `verify` 可以在原代码上假绿；同时 #04 的失败路由不会按设计终止，#05 也没有达到“可安全写仓库”的门槛（`nodes.py:178-185`、`nodes.py:190-218`、`README.md:84`、`issue-04-llm-resilience.md:37-39`、`graph.py:61-75`、`issue-05-apply-patch.md:34-38`）。

## 2. 致命 vs 可解决

| 致命（不改票面就不应开工） | 可解决（改清判据即可） |
|---|---|
| **核心验证是假验证。** `fix` 只写线程目录中的 diff，`verify` 随后直接对 `repo` 执行命令；README 又明确补丁不会回写仓库。现有“通过”样例只测 `score([5, 6])`，本来就会过，完全没有证明空列表缺陷被修（`nodes.py:178-185`、`nodes.py:190-218`、`README.md:84`、`tests/test_bugfix_loop.py:31-45`）。 | **#02 是真问题，但并发判据不确定。** 只有 reject 才给 `attempts +1`，approve 不加；而已经 approve 的线程再次 resume 本来就应失败。票面没有限定两进程都 reject，也没有 barrier，既可能语义错误，也可能无锁时因调度串行而假绿（`runner.py:238-250`、`tests/test_bugfix_loop.py:166-170`、`issue-02-thread-lock.md:45-47`）。 |
| **#04 的“节点内捕获后 `phase=finalize`”不会跳到 finalize。** `phase` 只在 entry 路由读取一次；classify/locate/repro/fix/review 后仍走既定边，因此一次 LLM 失败后图还会继续甚至反复调用 LLM（`nodes.py:67-73`、`graph.py:49-75`、`issue-04-llm-resilience.md:37-39`）。 | **#01 的验收能绿但不能证明 CI/包可用。** “workflow 文件存在”、lint/mypy/build 退出 0，没有验证 workflow 能被 GitHub 解析触发，也没有从 wheel 安装后执行 console script；LICENSE 类型也未裁定（`issue-01-engineering-baseline.md:24-33`、`issue-01-engineering-baseline.md:44-51`、`pyproject.toml:15-16`）。 |
| **#05 的安全模型信错了数据。** 它校验持久化的 `patch_files`，却把另一份 `state["patch"]` 交给 `git apply`/`patch`；当前 `patch_files` 只从 `+++` 行做正则提取，两者可不一致，`---`、删除、新建、rename、symlink、`/dev/null` 也没有完整建模（`nodes.py:178-185`、`issue-05-apply-patch.md:34-38`、`issue-05-apply-patch.md:52-58`）。 | **#03 是提前建设且迁移定义开放。** v1 没有真实字段演进，只写“至少”补三个默认值；最小旧状态能 inspect/resume 只证明不崩，不证明迁移后的业务语义正确（`issue-03-state-schema-version.md:28-35`、`issue-03-state-schema-version.md:48-54`）。 |
| **#04 擅自改了退出码语义。** 当前 LLM 异常属于 CLI 捕获的运行错误、退出 1；票面把包括 401/配置错误在内的失败都改成 `status=failed`、退出 0，却把 README 的“业务失败”当成授权，属于未裁定的契约变更（`cli.py:107-112`、`README.md:53`、`issue-04-llm-resilience.md:27-39`）。 | **依赖边本身基本成立。** #05 会“读状态→改仓库→回写状态”，依赖 #02 的互斥有理由；#06 要修改 #01 创建的 CI 文件，按现票面依赖 #01 也成立（`issue-05-apply-patch.md:30-38`、`00-iteration-map.md:59-60`、`issue-06-engine-parity.md:43-46`）。但 #03 自己又说迁移必须在 #02 锁内，却声明无依赖，需二选一修正（`issue-03-state-schema-version.md:4`、`issue-03-state-schema-version.md:58-61`）。 |
| **R4 没被真正落实。** #06 一面说整个 parity 模块 skip，一面要求至少 5 个场景，还允许迁走现有 smoke；这些写法会得到 1、2、5 或更多 skipped，并不保证裁定要求的“#06 后恰为 2”（`requirements.md:101-108`、`issue-06-engine-parity.md:33-42`、`issue-06-engine-parity.md:57-63`、`issue-06-engine-parity.md:71`）。 | **两票会踩同一落点但依赖图没有表达集成顺序。** #02/#03 都改 `runner.py` 的状态读写与 resume，#01/#06 都改同一个 CI workflow；后者已声明依赖，前者只有实施提示互相提及（`issue-02-thread-lock.md:25-32`、`issue-03-state-schema-version.md:28-35`、`issue-01-engineering-baseline.md:24-28`、`issue-06-engine-parity.md:43-46`）。 |

契约结论：#01/#02/#03 保持现有 CLI 字段的意图是安全的（`issue-01-engineering-baseline.md:35-40`、`issue-02-thread-lock.md:36-40`、`issue-03-state-schema-version.md:37-44`）；#04 的退出码归类必须重裁；#05 依赖系统 `git`/`patch`，会给“零依赖”增加未声明的外部可执行文件前提；#06 的强制引擎错误发生在 `cli.py` 顶层 import，若直接在 `runtime.py` 抛错，会绕过 `main()` 的无 traceback 错误处理（`README.md:22`、`pyproject.toml:10-13`、`issue-05-apply-patch.md:35-36`、`cli.py:15-20`、`cli.py:80-112`、`issue-06-engine-parity.md:29-32`）。

## 3. Top 5 修复清单

1. **问题：补丁未被验证。** 落点：`nodes.py:178-185`、`nodes.py:190-218`、`README.md:84`。修法：新增 P0 issue，在临时工作副本/隔离 worktree 中验证并应用受安全校验的 patch，再执行 build/test；原仓库始终不写。判据：原仓库的缺陷测试先红、隔离副本应用 patch 后绿、原仓库字节与 git 状态不变；再加“测试原本就绿但缺陷仍在”的负例，必须拒绝进入 gate。

2. **问题：#04 的终止路径和退出码都错。** 落点：`issue-04-llm-resilience.md:27-39`、`graph.py:49-75`、`cli.py:107-112`。修法：重试仍放 LLM 层，最终失败由 runner 在 `graph.invoke` 边界持久化失败快照；401/非法配置保持运行错误退出 1，只有任务域失败才退出 0，或先修改真源明确新契约。判据：故障桩只被调用 `max_retries + 1` 次、后续节点零调用、`state.json` 存在；401 的 stderr/退出码与真源一致。

3. **问题：#05 不是可上线的安全写入方案。** 落点：`issue-05-apply-patch.md:21-39`、`issue-05-apply-patch.md:52-59`、`nodes.py:180`。修法：拆成“规范化解析与路径/patch 安全验证”“事务式 apply/revert”两票；从 patch 本体解析并交叉验证所有 old/new path，显式定义 create/delete/rename/mode/symlink/binary，增加 repo 级锁。判据：伪造安全 `patch_files` + 恶意 patch、两个线程写同一 repo、新建/删除/rename、失败中途回滚均有测试，仓库外和未声明文件字节不变。

4. **问题：验收大量假绿。** 落点：`issue-01-engineering-baseline.md:44-51`、`issue-02-thread-lock.md:45-49`、`issue-04-llm-resilience.md:52-60`、`issue-06-engine-parity.md:57-63`。修法：CI 加 workflow 静态校验与 wheel clean-venv smoke；并发测试加 barrier；#04 对 OpenAI/Anthropic 两种响应分别参数化；parity 明确测试方法数与 skip 计数。判据：去掉目标实现时测试必红；无锁实现连续运行 20 次必红；离线 discover 精确 `skipped=2`。

5. **问题：#06 的引擎选择会在 CLI 捕获区外失败，且 parity 可把真实差异归一化掉。** 落点：`runtime.py:9-18`、`cli.py:15-20`、`issue-06-engine-parity.md:29-45`。修法：把引擎解析延迟到可捕获函数；异常只归一化展示，不把“意外递归超限”视为相等；现有 smoke 保留，新增 parity 用单一顶层 test + subTest 保证离线只多 1 skip。判据：非法/缺失引擎 stderr 无 `Traceback`、stdout 为空；五场景逐字段断言，任一引擎意外超限即失败；全量离线恰为 2 skipped。

## 4. 逐 issue 打分

| Issue | 分数 | 对抗结论 |
|---|---:|---|
| 01 | **2/5** | 方向正确但票面是 CI、lint、类型、打包、LICENSE、CHANGELOG 的杂包；“文件存在/命令退出 0”证明不了发布物可安装，M 更接近 L（`issue-01-engineering-baseline.md:22-33`、`issue-01-engineering-baseline.md:42-51`）。 |
| 02 | **3/5** | README 明示的真实数据竞争，值得做；但跨 POSIX/Windows、三个入口、真多进程与 SIGKILL 测试不应估 M，且当前竞态测试没有 barrier、approve/reject 语义不清，按 L 重写（`README.md:62`、`issue-02-thread-lock.md:25-32`、`issue-02-thread-lock.md:43-49`）。#01 只列 Python 版本矩阵，不能兑现 #02 所说的 Windows CI 分支（`issue-01-engineering-baseline.md:24-28`、`issue-02-thread-lock.md:27`）。 |
| 03 | **2/5** | 版本化有长期价值，但当前没有实际迁移需求，`S` 却包含迁移链、校验、README 与 7 条判据，至少是 M；“至少补默认字段”不可直接实施（`issue-03-state-schema-version.md:5`、`issue-03-state-schema-version.md:28-36`、`issue-03-state-schema-version.md:46-54`）。 |
| 04 | **1/5** | 痛点真实，但终态路由在现图上无效、退出码还越权；两 provider、重试/退避、五节点、持久化及 8 条测试也不是可信的 M，应按 L 重设计（`issue-04-llm-resilience.md:5`、`issue-04-llm-resilience.md:25-40`、`issue-04-llm-resilience.md:50-60`）。 |
| 05 | **1/5** | 目标和 README 的“外部流程应用”兼容，但实现票面存在默认行为自相矛盾：目标称默认 dry-run，函数却 `dry_run=False`；又同时写 `allow_write=false` 一律拒绝和 dry-run 可执行。安全/事务范围已是 XL，必须拆票（`README.md:84`、`issue-05-apply-patch.md:21-30`、`issue-05-apply-patch.md:52-59`）。 |
| 06 | **2/5** | 双引擎验证是核心信用工程，依赖 #01 的理由成立；但 R4、import 失败契约、递归差异被归一化三处让验收不可信，修后规模 M/L（`issue-06-engine-parity.md:29-46`、`issue-06-engine-parity.md:55-63`、`requirements.md:108`）。 |

## 5. 漏项

1. **P0：隔离应用补丁后再验证。** 这是产品主链缺口，不是 #05 的重复：#05 是批准后的落库，P0 是 gate 前证明补丁真的修复 bug；当前顺序明确是 fix 产 diff 后直接 verify 原仓库（`graph.py:61-70`、`nodes.py:178-218`、`README.md:84`）。

2. **P1：通用失败快照/恢复，而非只兜 LLM。** `run_task` 和 `resume` 都在 `graph.invoke` 成功后才首次保存；artifact I/O、图错误或进程异常都会丢掉本轮状态/人审决定，文件锁不能解决崩溃持久性（`runner.py:218-225`、`runner.py:243-262`、`issue-04-llm-resilience.md:14-16`）。可并入重写后的 #04，但范围必须从“LLM 错误”升级为 invoke 边界的失败快照。

3. **P2：线程 ID 长度约束落空。** 常量声明最大 60，但校验函数从未检查长度；显式 `--thread-id` 可创建超长路径，应该作为 #02 的小型 hardening 子项而非另占一票（`runner.py:24-26`、`runner.py:54-65`、`cli.py:59-64`）。

应砍/后移的是 #03：在没有一次真实 schema 变更前，它是框架先行；应把名额让给 P0（`issue-03-state-schema-version.md:28-35`、`requirements.md:38-40`）。#01 也应缩成“离线测试 CI + 可安装 wheel smoke”，LICENSE/CHANGELOG/全面 mypy 后移，避免用工程仪式掩盖核心假绿（`issue-01-engineering-baseline.md:18-33`）。

## 6. 只够做 3 个时的选择

我不会从原六票中机械挑三张。资金排序是：

1. **新增 P0：隔离应用 patch 后验证**——否则整个“bugfix loop”没有证据证明修了 bug（`nodes.py:178-218`、`tests/test_bugfix_loop.py:31-45`）。
2. **重写后的 #04：可靠重试 + invoke 失败快照 + 正确退出码**——真实 provider 一失败当前线程就不落盘，且现票面的终止方式无效（`runner.py:218-225`、`issue-04-llm-resilience.md:14-16`、`graph.py:61-75`）。
3. **修正后的 #06：双引擎 parity**——产品把 LangGraph 放在主位、minigraph 放在离线兜底位，却只有一个受安装条件门控的冒烟测试；不验证双引擎就没有资格宣传等价（`runtime.py:1-18`、`tests/test_bugfix_loop.py:268-277`、`README.md:3`）。

若被强制只能选现有编号，则选 **#04、#06、#02**，但三张都必须先按本报告改票；#01 的最小 CI 由 #06 自带，避免为了一个 workflow 先吞下 LICENSE/mypy/CHANGELOG 杂包（`issue-06-engine-parity.md:43-46`、`issue-01-engineering-baseline.md:22-33`）。#05 在补丁解析与事务模型重写前不投，#03 后移（`issue-05-apply-patch.md:34-38`、`issue-03-state-schema-version.md:28-35`）。
