# Adapter 开发与引擎接入指南

本文说明 bugfix-loop 的两类可扩展点：

- **测试 adapter**（`test_cmd` / `build_cmd` 的执行策略，`bugfix_loop/adapters.py`）
- **调试 adapter**（断点探针，`bugfix_loop/probe.py`）

## 1. 测试 adapter

### 契约

```python
adapter(cmd: str, *, cwd: str, timeout: int,
        max_output: int | None = 20_000) -> tuple[int, str]
```

- 返回 `(exit_code, combined_output)`，与 `tools.run_cmd` 一致
- `cwd` 是 verify 的一次性仓库副本（不是原仓库）
- `max_output=None` 表示调用方要把完整输出归档，只需保留尾部进 state
- 通过 `register_test_adapter(name, adapter)` 注册，任务里用 `"adapter": "<name>"` 选择
- 未知 adapter 会让 verify 明确失败，不会静默回退

### 内置

| 名称 | 用途 | 入口解析 |
|------|------|----------|
| `shell` | 默认：直接 shell 执行 | 无 |
| `unity-batchmode` | Unity Test Framework 批处理；报告失败或缺报告时强制非零退出 | `UNITY_EXE` → Unity Hub |
| `godot-headless` | Godot headless 测试 | `GODOT_EXE` → PATH |
| `playwright` | 浏览器测试，只报告本次生成的报告目录 | `PLAYWRIGHT_CMD` → `node_modules/.bin` → PATH |
| `hdc` | 鸿蒙真机（按 serial 加设备锁） | `HDC_EXE` → PATH |
| `adb` | Android 真机（按 serial 加设备锁） | `ADB_EXE` → PATH |
| `wechat-devtools` | 微信开发者工具（先验 islogin，再执行命令） | `WECHAT_DEVTOOLS_HOME` → Tencent 安装目录扫描 |

### 新增一个 adapter

1. 在 `adapters.py` 写函数，签名严格照上面的契约
2. 先解析工具链入口（环境变量优先），解析失败抛 `ValueError` 并带安装提示
3. 用 `_rewrite_leading` 归一化命令开头的通用工具名（不要重复插入引号，见 `_quote_executable`）
4. 需要时用 `_ensure_flag` 注入必需旗标（已识别 `-flag value` 与 `-flag=value` 两种形式）
5. **不信任工具退出码**：有机器可读报告时以报告为准（参考 Unity 的强制失败）
6. `register_test_adapter("<name>", fn)`
7. 在 `tests/test_adapters.py` 用 fake 可执行文件写测试（真实引擎不作为测试前提）

### 沙箱与编辑器

verify 在仓库副本里执行。编辑器持有的项目（Unity Play Mode、Cocos 预览、微信开发者工具）不能从副本驱动：
编辑器内路径属于调试探针或人工验证，不属于 verify 的红绿证明。Unity 批处理需要
`.bugfixignore` 排除 `Library/`、`Temp/` 等目录，否则整拷贝非常慢。

微信开发者工具是 GUI 程序：CLI 需要开启服务端口、已扫码登录；`wechat-devtools` adapter
只做环境校验，automation 会话（`cli.bat auto` + `miniprogram-automator`）由任务命令自己负责；
小游戏不支持 automator，运行时读数用 `wx.getLogManager` 日志探针。

## 2. 调试 adapter（probe）

### 契约

`probe.DebugAdapter`：`start(target)` → `set_breakpoint(...)` → `continue_()` / `step(kind)`
→ `get_stack()` / `get_scopes(frame_id)` / `get_variables(ref)` → `stop()`。

`probe.collect_dump` 把一次会话收敛成版本化 dump（`schema_version`、栈、作用域、变量、
`truncated`），`probe.write_dump` 落盘到 `<thread>/artifacts/debug/`，`locate` 读取其摘要。

### 已注册

| 名称 | 目标 | 依赖 |
|------|------|------|
| `null` | 占位：所有请求明确失败 | 无 |
| `dap` | 任意 DAP adapter 进程（debugpy、netcoredbg…） | adapter 本体 |
| `cdp` | Node inspector / Chromium（DevTools Protocol） | `pip install -e ".[cdp]"` |
| `uloop-unity` | Unity 编辑器（pause-point / watch / dynamic code） | 第三方 uloop + 打开的编辑器 |

## 3. Unity（uloop）接入

uloop 是第三方 Unity MCP CLI（Unity 包 `io.github.hatayama.uloopmcp` + 本机 CLI），驱动的是**已打开的 Unity Editor**。

### 预检顺序（实测）

1. `uloop version` / `uloop status` / `uloop list --names`
   - `status` 返回 `{"State":"Ready","Ready":true,...}` 才算就绪
   - CLI 与 Unity 包版本必须匹配，不匹配会明确报错（本项目不需要 v3 的固定端口，`status` 通即可）
2. 窗口判据：`Get-Process Unity | Select Id,MainWindowTitle,Responding`
   - 有进程但窗口标题为空 = 卡在模态/启动
   - **未确认之前不许杀进程**（用户可能正开着编辑器）
3. 无效时重新拉起：`uloop launch --project-path <项目>`，再轮询 `status`（实测 30s 就绪）

### 四个高频坑

| 坑 | 现象 | 处理 |
|----|------|------|
| uloop 服务器不随编辑器自恢复 | `isServerRunning` 被写回 false | 关编辑器 → `Unity/UserSettings/UnityMcpSettings.json` 改 true → 重启 → 轮询端口 LISTENING |
| 同项目双实例 | batchmode 报 another Unity instance 且日志停住 | 先关编辑器再 batchmode；`taskkill //PID`（git-bash 下双斜杠） |
| 编辑器提权启动 | 弹 Administrator privileges 后挂住 | 用 Explorer 以普通权限启动 |
| Run In Background 未勾选 | uloop 让编辑器失焦 → Play 暂停，像代码卡死 | `PlayerSettings.runInBackground = true`（可 execute-dynamic-code 读写）；`uloop focus-window` 幂等恢复 |

### pause-point 的正确顺序（实测）

- **必须在进入 Play 之后布点**：Play 入口的 Domain Reload 会清掉 Play 前布的 pause point（uloop 自身会警告这一点）
- trace 模式不打断运行，适合取证：`enable-pause-point --file <Assets/...cs> --line <n> --mode trace --max-history 100`
- 实测：`EntitySystem.Update` 5 秒命中 671 次；`pause-point-status` 返回 `HitCount`
- 单步/watch 路径：`control-play-mode --action Pause/Step/Resume` + `enable-watch/get-watch-values`（实测 frameCount 1360 → Step 后 1361）

### 与验证模型的关系

verify 在仓库副本里执行，编辑器持有的项目（Play Mode）不能从副本驱动：
- 编辑器内测试/调试属于 probe 或人工验证
- batchmode 才是 verify 的路径（`.bugfixignore` 排除 `Library/ Temp/`，并给足 `test_timeout`）
- `uloop run-tests` 在无测试程序集时返回 `NoTestsFound`（业务结果，不是脚手架错误）

## 4. IDE 边界

| IDE | 协议 | 能做什么 |
|-----|------|----------|
| VS Code | DAP | 可直接 attach 生成的 `launch.json`（`probe.write_vscode_configs`） |
| JetBrains 全家桶 | ACP（Agent Client Protocol） | 把 agent 接入 IDE 的协议，**不提供调试器自动化**；调试仍走 DAP/CDP/uloop/引擎 CLI |
| Visual Studio | 自有调试器 | 仅人工使用，未自动化 |

## 5. 自检

```bash
PYTHONPATH=src python -m unittest discover -s tests -q   # 离线基线
PYTHONPATH=src python -m unittest tests.test_adapters -v # 测试 adapter
PYTHONPATH=src python -m unittest tests.test_probe -v    # probe / DAP
PYTHONPATH=src python -m unittest tests.test_cdp -v      # CDP（需 node + websocket-client）
PYTHONPATH=src python -m unittest tests.test_uloop -v    # uloop（fake CLI）
```

新增 adapter 时同步更新本文件的表格。
