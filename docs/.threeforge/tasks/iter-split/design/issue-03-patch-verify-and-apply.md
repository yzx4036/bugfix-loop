# 缺陷：补丁闭环（隔离验证 → 人审后安全应用）

标签建议: bug, testing, enhancement, security
依赖: #01（应用补丁要读-改-写线程状态，必须与 resume 互斥）
规模: XL（由两张 L 合并：沙箱验证 + 完整补丁解析 + 事务 apply/revert；R7）

## 背景

补丁是整条流水线的核心产物，但它既没有被验证，也没有安全落地的出口：

- `fix` 只把补丁写进线程产物目录（实证：nodes.py:178-185）；`verify` 随后直接在**原仓库**上跑 `build_cmd` / `test_cmd`（实证：nodes.py:190-219）；README 也明确补丁不回写仓库（实证：README.md:84）。补丁从未进入被测代码：测试原本就绿时 verify 假绿直接进 gate，测试原本红时补丁也修不好它，只会耗尽重试预算。
- 现有「通过」样例只测 `score([5, 6])`，在缺陷版本上本来就过，完全没有证明空列表缺陷被修（实证：tests/test_bugfix_loop.py:31-45）。
- `allow_write` 是预留字段，注释写着「write patch files into the repo」（实证：state.py:23；F7）；补丁产物命名 `patch-<attempts>.diff`（实证：nodes.py:181）；人审通过后 `finalize` 置 `status="done"`、`approved=True`（实证：nodes.py:280-286）；四个现有子命令都不写仓库（实证：cli.py:57-75）。
- `patch_files` 只从 `+++` 行正则提取（实证：nodes.py:180），与 `state["patch"]` 可不一致（T3）——安全校验若信它，就等于信一份未验证的声明。
- 外部前提：应用补丁需要系统 `git` 或 `patch`（实证：本机 `git --version` → 2.50.1、`patch --version` → 2.0-12u11-Apple）；这会给「零依赖」增加未声明的外部可执行文件前提，README 必须写明。

## 目标

1. `verify` 在一次性隔离副本中先证明缺陷（红），应用补丁后再证明修复（绿）；无法证明时明确失败，绝不进 gate。
2. 原仓库在 verify 前后字节不变；git 仓库还要求工作树与索引不变。
3. 一条命令把已批准线程的补丁安全应用到 `repo`：默认只预览，显式写入后有备份、可回滚。
4. 路径逃逸、未批准、未开启 `allow_write`、目标或父级是 symlink 的写操作一律拒绝。

## 范围（做什么）

### A. 补丁解析（tools.py，B 与 C 共用）

- 新增 `parse_patch(patch) -> list[PatchEntry]`（新增符号，待验证：`grep -rn parse_patch src` 当前无匹配）：
  - 建模：`---` / `+++`、`/dev/null`（只允许新建的 old 端；删除的 new 端一律拒绝）、`new file mode`、`deleted file mode`、`rename from|to`、`copy from|to`、`old mode` / `new mode`、`GIT binary patch` / `Binary files ... differ`。
  - 每个 entry 归一化出 `old_path` / `new_path` / `kind` / `mode`。
  - `patch_real_path(header)`：与 apply 的 `patch -p1` 完全相同的 strip 语义——先拒绝绝对路径、盘符、任一 `..` 组件；再去掉第一级组件（正常补丁为 `a/`、`b/` 前缀，即 `-p1` 后的真实目标；其他前缀同样 strip，不因此放行），结果为空则拒绝。
- `patch_target_paths(patch)`：由 `parse_patch` 派生（非 `/dev/null` 的目标路径集合）。
- `fix` 节点改用 `parse_patch` 生成 `patch_files`（替换 nodes.py:180 的正则），让声明集与本体同源；`apply` 仍重新解析本体做交叉验证（防 state 被篡改）。

### B. verify 隔离验证（nodes.py / tools.py）

- `tools.py` 新增 `repo_sandbox(repo)` 上下文管理器：`tempfile.mkdtemp(prefix="bugfix-sandbox-")` + `shutil.copytree(repo, dst, symlinks=True, ignore=shutil.ignore_patterns(".git", ".bugfix-loop", "__pycache__", "*.pyc"))`；`finally` 中 `shutil.rmtree(dst, ignore_errors=True)`。
  - 选 tempfile 目录复制而不是 `git worktree`：`repo` 不保证是 git 工作树，worktree 只在 git 仓库可用。
- `nodes.py` 的 `verify`（实证：nodes.py:190-219）重写为：
  1. `repo` 或 `patch` 为空 → `verify_ok=False`，不跑任何命令。
  2. 目标路径 = `parse_patch(patch)` 的 old/new 目标 ∪ `patch_files`（去掉 `/dev/null`）；每个真实目标过 `safe_repo_path(sandbox, rel)`（实证：tools.py:40-46 会 resolve 并拒绝逃逸）；绝对路径、盘符、任一 `..` 组件、指向副本外的 symlink 一律拒绝（不得用未 strip 的 header 路径做预检）。
  3. 在副本上先跑 `test_cmd`（缺陷测试）：**退出 0 → `cannot_prove_fix`**（`verify_ok=False`、`attempts+1`、log 记录），不应用补丁。
  4. 在副本上应用补丁：`patch -p1 --batch --forward`（实证：本机 `patch --version` → 2.0-12u11-Apple，三个参数实测可用；副本忽略 `.git`、不是 git 工作树，故不依赖 `git apply`）。应用失败 → `verify_ok=False`，`verify_output` 带应用输出。
  5. 应用后依次跑 `build_cmd`（若配置）与 `test_cmd`；全 0 → `verify_ok=True`，否则失败并带输出。
  6. 无 `test_cmd` → `cannot_prove_fix`（没有缺陷测试就没有证据）；同步改写 `test_no_test_cmd_reaches_gate`（实证：tests/test_bugfix_loop.py:217-219）。
- `graph.py:61-64` 的 `repro → fix → verify` 边保持不变；`route_verify`（实证：nodes.py:222-227）语义不变。

### C. apply / revert（cli.py / runner.py / tools.py）

- `bugfix-loop [--home DIR] apply THREAD_ID [--write | --revert]`（实证：cli.py:57-75 现有子命令表；待验证：新增后 `bugfix-loop apply --help` 列出 `--write` / `--revert`）。
- **默认预览**：不带 `--write` 只做校验与 dry-run，不写仓库；`--write` 才落盘；`--revert` 从备份恢复。`runner.apply(thread_id, home, dry_run=True, revert=False)` 与 CLI 默认一致（不保留独立的 `--dry-run` 参数）。
- 前置校验：`status == "done"` 且 `approved is True`（实证：nodes.py:280-286）；写操作要求 `allow_write is True`（实证：runner.py:112 默认 False、state.py:23）；`--revert` 要求存在备份清单。
- 支持策略（唯一）：只支持 **modify**（old/new 均为普通文件）与 **create**（old 端为 `/dev/null`）。
- 拒绝策略（在任何备份/写入前全量判定，stderr 写类别名与路径）：
  - delete、rename、copy；mode 变更（`old mode` / `new mode`，或 `new file mode` 不是 100644/100755）；symlink（mode 120000）、submodule（160000）、binary。
  - 绝对路径、盘符、任一 `..` 组件、经 `safe_repo_path(repo, rel)` 逃逸的路径（实证：tools.py:40-46）。
  - 目标路径及其每一级父目录（repo 内）逐段 `lstat`：任一是 symlink 即拒绝，不论其指向何处（非 Git `patch -p1` 会把链接替换成普通文件，而 manifest 只建模「普通文件 / 新建」，revert 无法恢复链接类型）。
- 交叉验证：解析出的路径集合（归一化后）必须等于 `patch_files` 的集合，不一致即拒绝，错误信息同时列出两个集合。
- 锁顺序：先 `thread_lock`（#01），再 repo 级锁 `file_lock(<home>/.bugfix-loop/locks/repo-<sha256(repo)[:16]>.lock)`（新增路径，待验证：`apply` 持锁时文件存在）；全入口统一此顺序，避免死锁。
- 事务：解析并全量校验 → 先写 `manifest.json` → 备份受影响文件到 `<thread_dir>/backup/<apply_id>/` → 写入 → **落地 mode**（create 按解析出的 `new file mode` 显式 `chmod`：100644→0644、100755→0755，并 `stat` 复核；modify 保持原 mode。理由：`patch -p1` 不保留 Git 扩展头里的 mode，非 Git 路径实测会落成 0644；此步在同一事务内，失败同样按清单回滚）→ 任一步失败按清单逆序恢复（既有文件还原内容与 mode 并校验 sha256；新建路径直接删除）→ 成功后回写 `applied` / `applied_files` / `apply_output` / `backup_dir`。
- `manifest.json` 每项含：相对路径、`existed_before`、文件类型（普通文件 / 新建）、原始 sha256、备份路径（新建为 null）、mode。
- `--revert`：按 manifest 恢复并校验 sha256（`existed_before=false` 的项删除路径），然后清 `applied`。
- 应用命令：git 工作树先 `git apply --check` 再 `git apply`；否则先 `patch --dry-run -p1` 再 `patch -p1`（实证：本机两工具均存在，见背景）。
- 输出 JSON（`indent=2`、`ensure_ascii=False`，沿用 F11 风格）：`thread_id, applied, dry_run, files, output`。
- README 命令表与「安全与边界」更新（实证：README.md:39-44、README.md:84）。

## 非目标（明确不做）

- 不做人审前的真仓库写入；`--revert` 只用备份，不做反向应用 patch。
- 不自动 commit、不 push、不建分支；不做冲突自动解决或三方合并（冲突即失败并保留备份）。
- 不改 `test_cmd` / `build_cmd` 的 `shell=True` 执行模型（F8）。
- 不改退出码契约（T6，实证：README.md:53）；不修改 `run` / `resume` / `inspect` 的 JSON 字段（F11）。
- 不做跨机器共享目录的锁语义。
- 不保证依赖 `.git` 元数据的测试命令在副本中可跑（副本忽略 `.git`）。

## 验收判据

- [ ] 正例：临时 repo = 缺陷版 `compute.py` + 断言空输入的失败测试；MockLLM 补丁修复；`run --auto-approve` 后 `status == "done"`、`verify_ok is True`，`log` 同时含 pre-patch red 与 post-patch green 两条记录。
- [ ] 负例：测试在原代码上本来就绿 → `verify_ok is False`、`log` 含 `cannot_prove_fix`、不出现 `awaiting_approval`，最终 `status == "failed"`。
- [ ] 原仓库不变：运行前后对 repo 全量文件做 sha256 快照相等；git 仓库另断言 `git status --porcelain` 输出为空。
- [ ] 补丁应用失败（上下文不匹配的 diff）→ `verify_ok is False`、`verify_output` 含应用错误、`attempts` 加 1。
- [ ] 空 patch → `verify_ok is False`，`test_cmd` 未被调用（用一个会写哨兵文件的 `test_cmd` 断言哨兵不存在）。
- [ ] 路径逃逸（old/new 两端分别覆盖）：`--- a/../../x`、`+++ b/../outside.txt`、绝对路径、symlink parent（副本内链接指向副本外）→ 全部在调用 patch 前失败（打桩断言 patch 未被调用），副本外无新文件，sandbox 外与原 repo 的全量 sha256/存在性快照不变。
- [ ] 无 `test_cmd` → `verify_ok is False`、`log` 含 `cannot_prove_fix`（现有 tests/test_bugfix_loop.py:217-219 同步改写）。
- [ ] 沙箱清理：成功 / 失败 / 异常三条路径后，临时根下无 `bugfix-sandbox-*` 残留（测试内把临时根指向自己的临时目录更稳）。
- [ ] 默认预览：非 git 临时目录放 `a.txt` + 修改它的 unified diff；`apply`（无 `--write`）退出 0、`a.txt` 字节不变、输出 `dry_run: true`；再 `apply --write` 后内容等于期望值。
- [ ] git 仓库（`git init` + 一次提交）同一补丁：断言先执行 `--check`（`apply_output` 含 check，或对 `subprocess.run` 传参打桩）。
- [ ] 伪造 `patch_files`（声明只有 `a.txt`，本体还改 `b.txt`）→ 退出 1，`a.txt` / `b.txt` 都不变，state 的 `applied` 仍为 False。
- [ ] patch 本体含 `+++ b/../outside.txt` → 退出 1，仓库外文件不存在。
- [ ] 新建成功后 `--revert`：apply 后新文件存在，revert 后路径消失、目录回到操作前（manifest 中该路径 `existed_before=false`）。
- [ ] 先新建再第二文件写失败（打桩或只读）：第一处新建文件被删除、已改文件恢复原始 sha256 与 mode，state 不半更新。
- [ ] 拒绝类补丁：delete / rename 各一例 → 退出 1、stderr 含类别名，写入前即失败，仓库全量 sha256 与存在性快照不变、无备份残留。
- [ ] symlink（mode 120000）与 binary 补丁 → 退出 1，stderr 含类别名。
- [ ] repo 内既有 symlink 目标/父级：repo 内建 `link -> real.txt`，补丁目标为 `link`（及 `link/x` 各一例）→ 退出 1（stderr 含 symlink），链接与 `real.txt` 的类型/内容不变，全量快照不变。
- [ ] create mode：非 Git 临时目录在 `umask 077` 下分别应用 `new file mode 100644` 与 `100755` 的 create 补丁 → 最终 mode 精确为 0644 / 0755；revert 后两个新路径均消失。Git 路径跑同组断言（两后端一致）。
- [ ] 两个线程同时 apply 同一 repo：一个成功、另一个等待；最终内容只等于其中一个补丁，备份清单完整。
- [ ] 中途失败（第二个文件写失败，用只读文件或打桩）→ 已写文件全部恢复原始 sha256，state 不半更新。
- [ ] `apply --write` 成功后 `--revert`：所有既有文件 sha256 与 mode 等于原始值，新建路径被删除。
- [ ] 重复 apply 同一补丁 → 退出 1（`--check` / `patch --dry-run` 失败），state 不被半更新。
- [ ] `allow_write=false` 时 `--write` → 退出 1，stderr 含 `allow_write`；纯预览仍退出 0。
- [ ] `status="awaiting_approval"` → 退出 1，stderr 含当前 status。
- [ ] 持锁时 apply 超时 → 退出 1（复用 #01 的锁测试骨架）。
- [ ] 基线不回归：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → `OK` 且 skipped 数等于预期（含 parity 模块前后 1 或 2；F10，R4/R5）。

## 实施提示

- 落点：`nodes.py:190-219`（verify）、`tools.py`（`parse_patch` / `repo_sandbox`）、`cli.py:57-75,95-106`（子命令与分派）、`runner.py`（apply 实现）、`graph.py:61-64`（确认边不变）、`README.md:39-44,84`、`tests/test_bugfix_loop.py`。
- 陷阱：`run_cmd(cmd, cwd=repo)` 在 verify 里必须全部改成 sandbox；漏一处就是原仓库被写。
- 陷阱：`repo` 可能是 `.` 相对路径（实证：runner.py:110 默认值），复制前 `Path(repo).expanduser().resolve()`；apply 前同样 resolve 并在输出回显。
- 陷阱：若 `home` 在 repo 内，`.bugfix-loop` 会被复制，必须在 ignore 列表里。
- 陷阱：`shutil.copytree` 遇断链 symlink 会抛错；`symlinks=True` 保留链接，校验阶段拒绝指向副本外的链接。
- 陷阱：`git apply` 与 `patch -p1` 对 `a/` `b/` 前缀处理不同，两种 diff 形态都要测。
- 陷阱：备份目录不要写进 `artifacts`（F4 的 append-only 列表），避免 `inspect` 摘要变长。
- 陷阱：先解析并全量校验、再备份、最后写入；任何校验失败不得产生备份之外的副作用；manifest 必须先于文件写入落盘，恢复以 manifest 为准。
- 相关测试位置：`test_approve_finalizes`（实证：tests/test_bugfix_loop.py:110）、`test_auto_approve_finishes`（:221）、`:61-99`（setUp / write_task：缺陷测试要改成真红）、`:206-219`（verify 与 no-test_cmd 用例）、`:270-277`（跨引擎）。

建议索引: 补丁验证与安全落地 → 墨典:_KnowledgeBase/memory/ 下补丁应用条目#apply子命令
