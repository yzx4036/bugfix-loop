# 迭代 #03 窄复核（修复轮 rev1）

## 定案建议

**adjust**：M2 仍会留下半恢复仓库，M5 的 CI parity job 仍实跑失败；修复轮还新引入了固定临时文件名覆盖用户文件的数据破坏路径，共 3 个当前批次级阻断。

## 复核实跑

- `PYTHONPATH=src python3 -m unittest discover -s tests -q`：`Ran 109 tests`，`OK (skipped=2)`。
- `PYTHONPATH=src python3 -m unittest tests.test_patch_apply -v`：`Ran 52 tests`，`OK`。
- 临时 venv 按 CI 执行 `pip install -e ".[langgraph]"` 后运行 `python -m unittest tests.test_engine_parity -v`：`reject_then_escalate` 失败，minigraph/LangGraph 的 `verify_output` 仅 `bugfix-sandbox-*` 随机路径不同。
- `git diff --check`：通过。

## 逐条核对表

| 项 | 结论 | 修复后证据 |
|---|---|---|
| M1 空格路径：预检集合 ≠ 后端实际写入集合 | **真修** | 未引号 unified header 仅按 tab 截时间戳，普通空格被保留（`src/bugfix_loop/tools.py:136-148`）；无显式 header 的 `diff --git` 只接受可唯一证明的镜像切分，否则 fail closed（`src/bugfix_loop/tools.py:161-190`）；apply 在真实写入前于副本调用实际后端，并以快照差集核对解析集合（`src/bugfix_loop/runner.py:697-723,937-944`）。真实 Git 生成的空格路径 modify/create、两后端 roundtrip 与 parser/backend 漂移拒绝用例位于 `tests/test_patch_apply.py:641-731`，实跑通过。 |
| M2 备份未校验：坏备份在发现前覆盖仓库 | **部分修** | 备份落盘后、真实写入前已立即验 sha256/mode（`src/bugfix_loop/runner.py:726-740,967-975`）；单文件恢复也先验备份，再经临时文件替换目标（`src/bugfix_loop/runner.py:797-817`），因此坏备份字节不会再直接覆盖对应目标。但 rollback/revert 仍在逐项恢复时才逐项验备份（`src/bugfix_loop/runner.py:776-794,866-887`），没有在任何目标写入前预检全部备份。两文件实跑：revert 前破坏 `a.txt` 备份，命令退出 1，但 `b.txt` 已从 `two` 恢复成 `one`、`a.txt` 仍为 `two`、state 仍 `applied=true`；当前测试甚至明确接受 rollback 后 `a.txt=one`、`b.txt=two` 且 state 未应用（`tests/test_patch_apply.py:771-809`）。还差批次级备份预检，保证坏备份时仓库快照完全不变。 |
| M3 rename/copy 带 hunk 被拆成两个 entry | **真修** | `flush()` 将扩展元数据与 raw header 分开，rename/copy 固定采用 `meta_old/meta_new`，同一 `diff --git` 区段只形成一个 entry（`src/bugfix_loop/tools.py:243-293,321-399`）；其元数据路径按仓库相对路径校验，不再错误做 `-p1`（`src/bugfix_loop/tools.py:435-450`）。rename/copy × 纯元数据/带 hunk/C-style 空格共 6 例在 `tests/test_patch_apply.py:240-283`，实跑通过。 |
| M4 `patch_real_path('./x')` 不等价于 `patch -p1` | **真修** | 实现先检查原始组件，再 strip 第一级，最后折叠剩余空组件与 `.`，`./x` 正确得到 `x`（`src/bugfix_loop/tools.py:405-432`）；安全拒绝矩阵及与系统 `patch --dry-run -p1` 的表驱动对照在 `tests/test_patch_apply.py:169-195`，实跑通过。 |
| M5 parity job 因新 verify 语义确定变红 | **部分修** | 默认 fixture 已改成真实先红后绿，reject 场景也会在首次 gate 后注入失败测试（`tests/test_engine_parity.py:39-69,128-142,231-262`）。但归一化只删除 home/thread 等字段，没有清洗 `verify_output` 内的随机 sandbox 路径（`tests/test_engine_parity.py:171-177`），随后仍直接比较完整结果（`tests/test_engine_parity.py:266-281`）。按 `.github/workflows/ci.yml:49-60` 的安装/运行方式实跑，`reject_then_escalate` 因两个 `bugfix-sandbox-*` 路径不同而失败；所以原阻断“parity job 必红”尚未解除。还差把瞬态沙箱路径归一化，或让该场景产生不含随机路径的确定输出。 |
| N1 解析负样本与组合覆盖 | **真修** | 空/非 diff/header-only、C-style、空格+tab、纯 `diff --git` fallback 与歧义拒绝、rename/copy-with-hunk 均已覆盖（`tests/test_patch_apply.py:197-283`），实跑通过。 |
| N2 `attempts` 非零起点增量断言 | **真修** | apply 失败与 cannot-prove 两例均断言 `attempts=2 -> 3`（`tests/test_patch_apply.py:399-420`），实跑通过。 |
| N3 冻结 git check/apply 调用顺序 | **真修** | 测试记录 `_run_patch_cmd` 调用并断言 `git apply --check` 先于 `git apply`（`tests/test_patch_apply.py:619-637`），实跑通过。 |
| N4 apply JSON exact key set | **部分修** | preview 与 write 已冻结精确五字段（`tests/test_patch_apply.py:592-616`）；但修复说明声称 revert 也已断言并不属实，revert 用例只检查退出码/文件状态（如 `tests/test_patch_apply.py:677-683,811-828`），尚未冻结 revert 的 exact key set。非阻断。 |
| N5 `backup_dir` 约束在线程 backup 根下 | **真修** | state 中的 `backup_dir` 必须位于当前线程 backup 根，item backup 也必须位于该 apply 目录（`src/bugfix_loop/runner.py:826-855`）；外置目录拒绝用例在 `tests/test_patch_apply.py:832-844`，实跑通过。 |
| N6 README 外部 patch 前提表述 | **真修** | README 已改为系统 `patch`，注明本机 Apple patch 2.0 且参数需在 CI 平台验证（`README.md:93-99`）。 |

## 新阻断

### R1 固定恢复临时文件名会覆盖并删除仓库中的同名用户文件

- **问题**：`_restore_file` 固定使用 `.<target>.bugfix-restore.tmp`，`copy2` 会无条件覆盖已有同名文件，随后 `os.replace` 又把它移走。实跑在仓库预先放置 `.a.txt.bugfix-restore.tmp = "USER DATA"` 后执行正常 apply → revert：revert 退出 0、`a.txt` 恢复成功，但用户文件被静默删除。这是照做即产生错误产物的新数据破坏路径。
- **落点**：`src/bugfix_loop/runner.py:797-817`，核心覆盖发生在 `:805-811`。
- **修法**：在目标同目录用 `tempfile.mkstemp`/等价的排他创建生成唯一临时文件；向该已独占文件写入备份、校验 hash/mode 后再 `os.replace`，成功或异常都只清理本次创建的路径。
- **判据**：目标同目录预置旧固定名及多个相似前缀用户文件，分别走 revert、apply-failure rollback、恢复异常三条路径；目标恢复正确，所有预置文件字节/mode/存在性完全不变，且无本次唯一临时文件残留。

## 一行总评

M1/M3/M4 已真修，6 项建议中 5 项落实、N4 部分落实；但 M2/M5 未闭环且恢复临时文件新引入静默删文件风险，本轮必须 adjust。
