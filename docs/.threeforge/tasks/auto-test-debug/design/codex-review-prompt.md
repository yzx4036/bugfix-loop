你是对抗审查者（三锻的 Codex 腿）。只读审查 E:\_Proj\LangGraphProj\bugfix-loop 当前**未提交的工作区**：
`git status --short` 列出的修改文件 + 未跟踪的新文件（adapters.py / dap.py / probe.py / uloop.py / tests/test_probe.py / tests/test_uloop.py / tests/fake_dap_adapter.py / tests/fake_uloop.py）。
基线：最近一次提交（ec6a5a1）。

## 背景与约束

- 项目：bugfix-loop，LangGraph 优先、minigraph 零依赖兜底（runtime.py 自动选择）。
- 本轮对应 GitHub issue #7 #8 #9 #14，以及 #15/#16 的一部分。
- 硬约束（README 契约）：CLI 子命令与 JSON 字段不回归；退出码契约不变；离线零依赖可跑；双引擎行为一致；不得为过门删改测试判据。
- 验收基线命令（Windows，patch 需在 PATH）：
  `PYTHONPATH=src python -m unittest discover -s tests -q` → 期望 OK（仅 2 个 Windows 锁测试 skip）。

## 审查重点

1. 逻辑/边界/并发：
   - runner.py 的 schema 迁移与 load_state 失败路径；save_state 盖章是否有副作用。
   - adapters.py 注册表 + nodes.verify 的 adapter 解析（未知 adapter、超时、repeat 语义）。
   - tools.py 的 .bugfixignore 匹配（copytree ignore 回调、grep_repo 跳过逻辑）、archive_artifact 命名冲突、run_cmd max_output 默认值。
   - probe.py 的 dump 校验与 collect_dump 上限；dap.py 的帧解析（短读、EOF、超时、线程终止）；uloop.py 的 JSON 容错与 ANSI 清洗。
2. 测试质量：是否有掩盖缺陷的断言、是否把不确定量（时间/端口/路径）写进对比、跳过路径是否让新测试形同虚设。
3. 与既有契约的偏离：state.json 字段演进、_RESULT_FIELDS 不变、inspect 新增字段是否有 README 同步。
4. 安全：artifact 文件名路径逃逸、dump 里的值长度上限、子进程清理（DAP/uloop）。

## 输出格式（必须）

先给结论行：`VERDICT: go | adjust | no-go`
然后分三节：
- MUST_FIX：每条含 file:line、问题、期望行为、验证方法、可否证伪的判据
- OPTIONAL：同上但非阻塞
- NOTES：观察/赞扬/后续建议
不要修改任何业务代码；不要 git 操作。
