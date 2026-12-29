# 24-batch（#32 只读批量回归跑批验收）

只跑命令矩阵、不生成补丁、不改目标仓库，输出逐项 PASS/FAIL/SKIP JSON + Markdown 摘要，
FAIL 条目可一键导出为 `bugfix-loop run` 的 task.json。

## 离线跑法

```powershell
cd E:\_Proj\LangGraphProj\bugfix-loop
# 默认输出到系统临时目录（batch 绝不写目标仓库）
.venv\Scripts\bugfix-loop.exe batch --matrix acceptance\24-batch\matrix.json
# 期望退出码 1（含一项 FAIL）
.venv\Scripts\bugfix-loop.exe batch-export --result "$env:TEMP\bugfix-batches\offline-matrix\matrix.json" --entry shell-fail --out "$env:TEMP\bugfix-batches\exported.json"
```

## 验收判据

- [x] 离线命令矩阵输出 PASS/FAIL/SKIP JSON + Markdown；全绿 0 / 任一 FAIL 非 0
- [x] 非 live 命令在隔离副本中执行；目标仓库无文件变化；输出目录拒绝落在目标仓库内
- [x] `batch` 不产生补丁、不修改目标仓库文件
- [x] FAIL 条目导出的 task.json 可被 `bugfix-loop run` intake
- [x] `uloop-probe` adapter：同步 `Run()`/异步 `Start()`+`ReadReport()`、 `[Tag] FAIL` 判红、编辑器未开明确报错（离线 fake client 验证）

## 说明

- `uloop-probe` 仅用于跑批/诊断，不进入 `verify` 的隔离副本红绿证明；导出 task.json 时会自动去掉该 adapter 并附带原命令说明。
