# e2e-demo（#21 端到端验收）

一个带真实缺陷的最小 Python 项目：`score([])` 抛 `IndexError`，`tests/test_compute.py` 在缺陷代码上是红的。

## 跑法（在本目录执行）

```powershell
# 离线确定性引擎（MockLLM，固定补丁）：
$env:BUGFIX_LLM_PROVIDER = "mock"
bugfix-loop --home $env:TEMP\e2e-home run --task task.json

# 真实模型（opencode provider 已支持）：
Remove-Item Env:BUGFIX_LLM_PROVIDER
bugfix-loop --home $env:TEMP\e2e-home run --task task.json
```

期望：`verify` 先红后绿 → `status=awaiting_approval`；然后：

```powershell
bugfix-loop --home $env:TEMP\e2e-home inspect <thread_id>
bugfix-loop --home $env:TEMP\e2e-home resume <thread_id> --approve
bugfix-loop --home $env:TEMP\e2e-home apply <thread_id>          # 预览
bugfix-loop --home $env:TEMP\e2e-home apply <thread_id> --write  # 需要 allow_write=true
```

## 验收判据

- [ ] run 停在 gate（或 `--auto-approve` 后 done）
- [ ] `inspect` 能看到 `verify_ok: true` 与 pre/post 日志
- [ ] `apply` 预览列出 `src/compute.py`，默认不写盘
- [ ] 原仓库在 run/verify 前后不变（补丁只在 apply --write 时落盘）
