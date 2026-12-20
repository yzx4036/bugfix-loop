# bugfix-loop

基于 LangGraph 的 Bug 修复循环图：分类 → 定位 → 复现 → 出补丁 → 验证 → 对抗审查 → 人工门禁，无网络环境自动降级到零依赖的 minigraph 引擎。

## 图结构

```
entry ──┬─(fix)──────► intake ─┬─(failed)──► END
        │                     └─(ok)──► classify → locate → repro → fix → verify
        ├─(rework)──────────────────────────────────────────────────────► locate
        └─(finalize)─► finalize ──► END

verify ─┬─(ok)─────────────────► review ─┬─(pass/warn)─────► gate ──► END
        ├─(retry)──────────────► locate  ├─(fail, retry)───► locate
        └─(over budget)────────► escalate└─(over budget)───► escalate ──► END
```

`gate` 只把 `status` 置为 `awaiting_approval` 并落盘，人工审批由 CLI 的 `resume` 完成。

## 快速开始

一键初始化（跨平台，stdlib only：创建 venv → 可编辑安装 → 生成 `.env` → CLI 自检）：

```bash
python scripts/bootstrap.py          # macOS / Linux / Windows
python scripts/bootstrap.py --test   # 同时跑离线测试基线
```

外层封装（可在任意目录独立运行：目录不存在则 clone，已存在则 pull，然后 bootstrap；可单独拷到新设备）：

```bash
bash scripts/install.sh              # macOS / Linux / git-bash；可选目标目录与 bootstrap 参数：bash scripts/install.sh my-dir --test
pwsh -File scripts/install.ps1       # Windows PowerShell；-Dest my-dir -Test -NoVenv
```

在已有 checkout 内初始化（不克隆、不拉取，只 bootstrap）：

```bash
bash scripts/init.sh                # macOS / Linux / git-bash；可选 --test
pwsh -File scripts/init.ps1         # Windows PowerShell；-Test -NoVenv
```

手动安装（框架依赖来自公开仓，0.1.x 尚未发布到索引）：

```bash
pip install "loop-graph-core @ git+https://github.com/yzx4036/loop-graph-core@v0.1.1"
pip install -e .                    # 需要 Python >= 3.10
```

离线（零依赖，minigraph 引擎）：

```bash
PYTHONPATH=src python3 -m bugfix_loop run --task examples/task.example.json
```

联网后安装 LangGraph，默认自动切换，无需改代码；也可用 `BUGFIX_ENGINE` 强制指定引擎：

```bash
pip install -e ".[langgraph]"
bugfix-loop engine                    # {"engine": "langgraph"}（已安装时）

BUGFIX_ENGINE=minigraph bugfix-loop engine   # 强制零依赖引擎
BUGFIX_ENGINE=langgraph bugfix-loop engine    # 强制 LangGraph（未安装则退出码 1）
```

`BUGFIX_ENGINE` 只接受 `minigraph` / `langgraph`；未设置时保持自动选择（装了 LangGraph 用 LangGraph，否则降级 minigraph）。非法值或强制未安装的引擎都会以退出码 1 报错，原因写 stderr。

## 平台支持

| 平台 | CI | 锁实现 |
|------|----|--------|
| Linux | `ubuntu-latest`，Python 3.10 / 3.12 / 3.13 | `fcntl.flock` |
| macOS | `macos-latest`，Python 3.10 / 3.12 / 3.13 | `fcntl.flock` |
| Windows | `windows-latest`，Python 3.12 | `msvcrt.locking` |

Windows 前提与已知限制：

- `verify` 与非 git 仓库上的 `apply` 需要系统 `patch`（Git for Windows 的 `usr/bin` 自带，或安装 GNU patch 并加入 `PATH`）。找不到时两者**明确失败**（错误信息含平台与安装提示），不会静默通过；依赖 `patch` 的测试会自动 skip，因此 Windows 上的 skipped 数可能更多。
- 文档示例命令写作 `python3`；Windows 上用 `python`。测试内部的子进程命令统一用 `sys.executable`。
- 被进程持有的锁文件在 Windows 上无法删除，空线程目录的清理是 best-effort，可能留下只含 `.lock` 的目录。
- POSIX 权限位在 Windows 上不生效（`chmod` 只映射只读位）：mode 的设置与校验在 Windows 上只断言只读位（0o444 只读，0o644/0o755 可写），完整权限位仅在 POSIX 上校验。

## 三锻集成契约

CLI 命令（全局 `--home DIR` 指定状态根目录，默认当前目录，需写在子命令之前）：

| 命令 | 说明 |
|------|------|
| `bugfix-loop run --task PATH [--thread-id ID] [--auto-approve] [--max-attempts N] [--out FILE]` | 跑一个任务，停在门禁或终态 |
| `bugfix-loop resume THREAD_ID (--approve \| --reject REASON)` | 人工审批：通过 → finalize，驳回 → 回到 locate |
| `bugfix-loop inspect THREAD_ID` | 线程摘要（status/attempts/category/review_verdict/report/artifacts/artifact_manifest/log 尾部 10 条） |
| `bugfix-loop apply THREAD_ID [--write \| --revert]` | 对已批准线程的补丁：默认预览（校验 + dry-run），`--write` 落盘（需 `allow_write`），`--revert` 从备份清单恢复 |
| `bugfix-loop engine` | 打印当前引擎 `{"engine": "minigraph" \| "langgraph"}` |

输出：stdout 为 JSON（`indent=2`，`ensure_ascii=false`）。`run` / `resume` 的结果字段：

```
status, thread_id, attempts, verify_ok, category, severity,
review_verdict, patch_files, report, artifacts
```

`apply` 的输出字段：`thread_id, applied, dry_run, files, output`。

退出码：`0` 成功执行（含 `status == "failed"` 的业务失败）；`1` 运行错误（任务/线程不存在、JSON 非法等，原因写 stderr）。

状态目录（跨进程的「检查点」）：

```
<home>/.bugfix-loop/threads/<thread_id>/state.json              # 完整状态，resume/inspect 的依据
<home>/.bugfix-loop/threads/<thread_id>/*.md|*.diff              # repro / patch / report 等产物
<home>/.bugfix-loop/threads/<thread_id>/backup/<apply_id>/       # apply 前的文件备份 + manifest.json
<home>/.bugfix-loop/locks/repo-<sha256(repo)[:16]>.lock          # 仓库级 apply/revert 锁
```

已知限制：并发 `resume` / `run` 同一线程由线程锁（`<thread_dir>/.lock`）串行化；等锁超时见 `BUGFIX_THREAD_LOCK_TIMEOUT`（默认 10 秒，超时按运行错误退出码 1）。`inspect` 是纯读，不参与加锁。跨机器共享目录（NFS 等）上的锁语义不做保证。Windows 的 `msvcrt` 锁分支由 `windows-latest` CI 真跑（Python 3.12）；被持有的锁文件在 Windows 上无法删除，空线程目录清理是 best-effort。

## 任务字段与项目配置

`task.json` 除 `task_id / repo / bug / logs / test_cmd / build_cmd / max_attempts / allow_write` 外，还支持：

| 字段 | 说明 |
|------|------|
| `adapter` | 测试执行 adapter 名（默认 `shell`；可选值见下方内置 adapter 表） |
| `test_timeout` | 单次测试命令超时秒数（默认 300） |
| `repeat` | 打补丁后测试需连续通过 N 次才算绿（默认 1；任一失败即红） |
| `ignore` | 额外沙箱/搜索排除 glob（与 `.bugfixignore` 合并） |
| `artifact_globs` | 每次测试后在沙箱内匹配这些 glob 的文件，归档到线程 `artifacts/`（日志/XML 报告/trace/截图），manifest 见 `inspect` 的 `artifact_manifest` |

项目级默认值写在仓库根的 `.bugfix-loop.toml`（任务字段优先；TOML 需要 Python 3.11+）：

```toml
[test]
timeout = 600
repeat = 3
adapter = "shell"
ignore = ["Library", "Temp", "node_modules"]
```

`.bugfixignore`：一行一个 glob（`#` 注释，`dir/` 等价 `dir`），同时作用于 verify 沙箱复制与 locate 的仓库搜索。

内置 adapter（`adapter` 字段取值）：

| 名称 | 用途 | 入口解析 |
|------|------|----------|
| `shell` | 默认：直接 shell 执行 | 无 |
| `unity-batchmode` | Unity Test Framework 批处理；报告有失败或缺报告时强制失败 | `UNITY_EXE` → Unity Hub |
| `godot-headless` | Godot headless 测试（GUT/gdUnit4） | `GODOT_EXE` → PATH |
| `playwright` | 浏览器测试 | `PLAYWRIGHT_CMD` → `node_modules/.bin` → PATH |
| `hdc` | 鸿蒙真机（按 serial 加设备锁） | `HDC_EXE` → PATH |
| `adb` | Android 真机（按 serial 加设备锁） | `ADB_EXE` → PATH |

设备锁默认位于 `%PROGRAMDATA%\bugfix-loop\device-locks`（不可写时退回系统临时目录），可用 `BUGFIX_DEVICE_LOCK_DIR` 覆盖，跨项目生效。

adapter 的开发与引擎接入（含调试探针、IDE 边界）见 `docs/adapters.md`。

## LLM 配置

`llm.py` 按环境变量 > `.env` > 默认值解析。默认无 key 时用 `mock`（确定性离线输出，测试与演示用）。

| 变量 | 说明 |
|------|------|
| `BUGFIX_LLM_PROVIDER` | `mock` / `openai-compatible` / `anthropic` / `opencode`（沿用 OpenCode 自身配置，见 `opencode_config.py`；opencode.ai 网关自动附带浏览器 UA 与 `x-opencode-session`，可用 `BUGFIX_LLM_USER_AGENT` / `BUGFIX_LLM_SESSION_ID` 覆盖） |
| `BUGFIX_LLM_BASE_URL` | OpenAI 兼容端点（默认 `https://api.openai.com/v1`） |
| `BUGFIX_LLM_API_KEY` | API key（anthropic 也可用 `ANTHROPIC_API_KEY`） |
| `BUGFIX_LLM_MODEL` | 模型名 |
| `BUGFIX_LLM_TIMEOUT` | 单次请求超时秒数（默认 120） |
| `BUGFIX_LLM_MAX_RETRIES` | 瞬时错误（超时/连接重置/429/5xx）的重试次数（默认 2）；永久错误（400/401/403/404/422）不重试 |

参考 `.env.example`。

## 设计说明

人审放在 CLI 层而不是 LangGraph 的 `interrupt`：`gate` 节点只写 `status = awaiting_approval` 并把状态存进 `state.json`，`resume` 在新进程里读回状态、改 `phase` 后重新 `invoke`。这样跨进程恢复不依赖 checkpointer / sqlite saver，也不要求两次调用共享 Python 进程；`inspect` 同样是纯读文件。

## 安全与边界

- `test_cmd` / `build_cmd` 来自任务文件，通过 shell 执行：任务文件必须来自可信来源（三锻的委派提示或你自己）。
- `verify` 在一次性隔离副本里验证：先要求缺陷测试为红，应用补丁后要求测试为绿（无 `test_cmd` 或补丁前已绿 → `cannot_prove_fix`，不进人工门禁）。原仓库及 git 工作树/索引在验证前后不变。
- 补丁**不会自动改仓库**：`apply` 只接受 `status=done` 且已批准的线程；`--write` 还需 `allow_write=true`，并在写前备份、可 `--revert` 回滚。路径逃逸、目标/父级 symlink、delete/rename/copy、mode 变更、symlink/submodule/binary 补丁一律拒绝。
- `repo` 内的文件读取经过 `safe_repo_path` 约束，拒绝 `../` 逃逸。
- 外部前提：`verify` 与（非 git 工作树上的）`apply` 需要系统 `patch`（本机实证为 Apple patch 2.0）；git 工作树上的 `apply` 优先用 `git`。二者都不随包安装。`patch` 缺失时 verify/apply 会**明确失败**（错误信息含平台与安装提示），不会静默通过；Windows 上的获取方式见「平台支持」。
