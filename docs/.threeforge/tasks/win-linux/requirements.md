# 任务书：跨平台支持（Windows + Linux）

> 真源：仓内 `README.md`；本文件是任务书。
> 背景：Linux/macOS 已在 CI 全绿；Windows 仅有未验证的 `msvcrt` 锁分支。

## 1. 现状（已核实）

| # | 事实 | 实证 |
|---|---|---|
| F1 | CI 矩阵只有 ubuntu-latest / macos-latest，无 Windows | .github/workflows/ci.yml:17 |
| F2 | 锁后端已分 POSIX(fcntl) / Windows(msvcrt)，Windows 分支标了 pragma no cover | src/bugfix_loop/runner.py:115-131 |
| F3 | 测试里硬编码 `python3`（fixture 与用例），Windows 上不保证存在该命令 | tests/test_bugfix_loop.py:314,433,972；tests/test_engine_parity.py:15 |
| F4 | verify 与 apply 的非 git 路径依赖系统 `patch`；Windows 不保证有 | README.md:99 |
| F5 | `run_cmd` 用 `shell=True` + UTF-8 解码；Windows 上 shell 是 cmd.exe | src/bugfix_loop/tools.py:19-37 |
| F6 | 路径处理统一用 pathlib；`patch_real_path` 拒绝盘符与绝对路径 | src/bugfix_loop/tools.py:304-328 |

## 2. 目标

1. `bugfix-loop` 在 Windows 上可安装、可跑 CLI（run/resume/inspect/apply/engine）。
2. CI 增加 Windows runner，Windows 基线可重复。
3. Linux（ubuntu）与 macOS 保持现有全绿。

## 3. 已定决策（不要重问）

- **D1 测试命令跨平台**：测试内所有 `python3` 改为 `sys.executable`（必要时加引号，runner 路径含空格）。文档字符串里的示例命令保留 `python3` 写法并注明等价。
- **D2 CI 矩阵**：`test` job 增加 `windows-latest`，仅 Python 3.12 一个点（其余版本由 ubuntu/macos 覆盖，控制 CI 分钟）。
- **D3 `patch` 缺失必须 fail closed**：verify/apply 在需要 `patch` 而它不可用时，返回明确失败（错误信息含平台与安装提示），**不得**静默降级为绿。
- **D4 Windows 上的 skip 口径**：依赖系统 `patch` 的测试用 `@unittest.skipUnless(shutil.which("patch"), ...)`；R4/R5 的 skipped 数因此按平台表述（Windows 可能更多），基线判据写成「`OK` 且 skipped 数等于该平台的预期」。
- **D5 锁分支**：`msvcrt` 路径在 Windows CI 上真跑，去掉 `pragma: no cover` 的掩盖（保留平台注释）。
- **D6 编码**：一切文件读写 UTF-8；子进程输出 UTF-8 + errors=replace（已具备，保持不变）。

## 4. 范围（做什么）

- `tests/test_bugfix_loop.py`、`tests/test_engine_parity.py`、`tests/test_patch_apply.py`（若有用例）：`python3` → `sys.executable`（含引号形态）。
- `.github/workflows/ci.yml`：`test` 矩阵加 `windows-latest`（3.12）。
- `src/bugfix_loop/tools.py` / `nodes.py` / `runner.py`：`patch` 可用性检测（`shutil.which`）与 fail-closed 错误。
- `README.md`：平台支持表（Linux/macOS/Windows），Windows 的 `patch` 前提与已知限制。
- 依赖 `patch` 的测试加平台 skip。

## 5. 非目标（明确不做）

- 不做 Windows 的 `msvcrt` 之外的锁语义研究（NFS 等）。
- 不引入新的运行时依赖。
- 不改 CLI 契约与 JSON 字段。
- 不为 Windows 单独实现 `patch` 替代品（缺 patch 就 fail closed）。

## 6. 验收判据

- [ ] `grep -n "python3" tests/*.py` 在可执行代码中为 0（文档字符串除外）。
- [ ] CI `test` job 含 `windows-latest` + Python 3.12，且该 job 绿。
- [ ] windows CI 上：`bugfix-loop engine`、`run`（mock LLM、无 patch 的纯流程）、`resume`、`inspect` 通过。
- [ ] windows CI 上依赖 `patch` 的用例按 D4 skip（若有）且 skipped 数与票面口径一致。
- [ ] `patch` 不可用时 verify 返回明确失败（可用 PATH 遮蔽模拟）。
- [ ] ubuntu/macos 矩阵仍全绿。
- [ ] `msvcrt` 分支在 windows CI 上被执行（覆盖率或日志证据）。

## 7. 风险

- Windows runner 上 `patch` 是否存在未知 → D3/D4 已给出两种分支的处理，不依赖它存在。
- cmd.exe 的引号规则与 POSIX 不同 → 用 `sys.executable` + 引号，并由 windows CI 验证。
