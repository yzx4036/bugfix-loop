# 编码任务书：迭代 #03 补丁闭环（隔离验证 → 人审后安全应用）

> 权威需求：`docs/.threeforge/tasks/iter-split/design/issue-03-patch-verify-and-apply.md`（先全文读完，不得改写判据）
> 事实表/裁定：`docs/.threeforge/tasks/iter-split/requirements.md`
> 角色：coder 只改代码并自跑测试；**不得** git add/commit/push，不写设计文档。

## 1. 范围

实现设计稿 §范围 A（补丁解析）、B（verify 隔离验证）、C（apply/revert）全部内容，并让 §验收判据 每一条都有对应测试。

## 2. 文件白名单（只允许改这些）

- `src/bugfix_loop/tools.py`
- `src/bugfix_loop/nodes.py`
- `src/bugfix_loop/runner.py`
- `src/bugfix_loop/cli.py`
- `src/bugfix_loop/state.py`（仅 `apply` 相关新增字段）
- `README.md`（命令表、安全与边界）
- `tests/test_bugfix_loop.py`
- `tests/test_patch_apply.py`（新增，若更清晰）

**禁改**：`graph.py`（除非确认边必须调整，需在结果里说明）、`minigraph.py`、`llm.py`、`pyproject.toml`、`docs/**`、`.github/**`。

## 3. 前置条件

- 本票在 #01（线程锁）与 #02 都验收并提交之后开工。
- 本机 `git` 与 `patch` 均可用（git 2.50.1 / patch 2.0-12u11-Apple）。

## 4. 验收命令（必须亲跑并贴读数）

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -q      # 期望 OK，skipped 数等于预期
```

- 隔离验证、apply/revert、mode、symlink、并发、回滚等判据都以 unittest 覆盖，不许只做手工验证。
- 至少对 3 个关键测试做变异检查（去掉实现关键行 → 必须红），记录在结果里。

## 5. 纪律

1. 不得为过测试改判据或删测试；实现与测试冲突时以设计稿为准并在结果里记录。
2. 设计稿未覆盖的歧义：最小改动自决，并单列「自决点」。
3. 完成后写 `docs/.threeforge/tasks/iter-split/exec/iter-03/coding-result.md`：file:line 级改动、命令读数、变异检查、自决点、未完成项。
4. UTF-8 读写；测试用临时目录，绝不写真实仓库。
