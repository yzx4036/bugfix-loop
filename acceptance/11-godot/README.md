# 11-godot（#11 Godot headless adapter 验收）

最小 Godot 工程 + headless 验收脚本：`calc.gd` 的 `add()` 有 off-by-one 缺陷，
`test.gd` 断言 `add(1, 2) == 3`（当前必然失败，即"红"）。

## 前置

Godot 可执行文件在 PATH，或用 `GODOT_EXE` 指定。

## 跑法（在本目录执行）

```powershell
godot --headless -s test.gd          # 期望退出码非 0（红）
bugfix-loop --home $env:TEMP\godot-home run --task task.json
```

## 验收判据

- [ ] 缺陷代码上 headless 脚本退出码非 0
- [ ] 修复后退出码 0
- [ ] 无 Godot 的机器上相关测试 skip，离线基线绿
