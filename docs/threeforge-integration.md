# 三锻接入：缺陷自愈通道

> 全局 skill：`~/riven-core-opencode/skills/bugfix-loop/SKILL.md`
> 编排侧定位已写入 `code-pipeline-orchestrator`（v2.1.0）「缺陷自愈通道」一节。

三锻 = `A coder 编码 → B Codex 对抗 → C main 验收`。本项目在其中的定位：

| 锻 | 角色 | 做什么 | 不做什么 |
|---|---|---|---|
| A | 自动返工助手 | 测试红后生成候选补丁 | 不落地、不替代 coder 的整改 |
| B | （不变）对抗审查 | 审候选补丁 | — |
| C | 补丁落地工具 | 人审后写入仓库 / 回滚 | 不绕过人审、不由 coder/Codex 执行 `--write` |

## A 段：自动返工

```bash
cat > /tmp/bf-task.json <<EOF
{"task_id":"ci-red","repo":"$PWD","bug":"<一行摘要>",
 "logs":"$(PYTHONPATH=src python3 -m unittest discover -s tests -q 2>&1 | tail -c 4000)",
 "test_cmd":"PYTHONPATH=src python3 -m unittest discover -s tests -q",
 "allow_write":false}
EOF
bugfix-loop run --task /tmp/bf-task.json
# → status=awaiting_approval，候选补丁：<home>/.bugfix-loop/threads/<id>/patch-<n>.diff
```

候选补丁必须交 B 段对抗审查，**不得直接 apply**。

## C 段：补丁落地

```bash
bugfix-loop resume <id> --approve     # 人审通过 → status=done
bugfix-loop apply <id>               # 预览（默认 dry-run）
bugfix-loop apply <id> --write       # 写入（任务文件 allow_write=true）
bugfix-loop apply <id> --revert      # 回滚
```

## 判读

- `cannot_prove_fix`：缺陷测试在补丁前就是绿的 → 先修测试，不是修代码。
- verify 的绿只在隔离副本内成立，原仓库不变；「verify 绿」≠「已修好」。
- apply 拒绝：路径逃逸、目标/父级 symlink、delete/rename/copy、mode 变更、symlink/submodule/binary 补丁。
