# 增强：`apply` 子命令让人审后的补丁安全落地

标签建议: enhancement, security
依赖: #02, #07
规模: L（新子命令 + 完整补丁解析/路径安全 + 事务回滚 + repo 级互斥 + 集成测试；编排层裁定不拆票）

## 背景

人审之后流程就断了：图只把补丁写进线程产物目录，从不回写仓库。

- `allow_write` 是预留字段，注释写着「write patch files into the repo」（实证：state.py:23；F7）。
- README 明确补丁不回写仓库，由外部流程应用（实证：README.md:84）。
- 补丁产物命名 `patch-<attempts>.diff`（实证：nodes.py:181）。
- `patch_files` 只从 `+++` 行正则提取（实证：nodes.py:180），与 `state["patch"]` 可不一致（T3）——安全校验若信它，就等于信一份未验证的声明。
- 人审通过后 `finalize` 置 `status="done"`、`approved=True`（实证：nodes.py:280-286）。
- 现有四个子命令都不写仓库（实证：cli.py:57-75）。
- 外部前提：应用补丁需要系统 `git` 或 `patch`（实证：本机 `git --version` → 2.50.1、`patch --version` → 2.0-12u11-Apple）；这会给「零依赖」增加未声明的外部可执行文件前提，README 必须写明。

## 目标

1. 一条命令把已批准线程的补丁安全应用到 `repo`。
2. 默认只预览（dry-run）；显式写入后有备份、可回滚。
3. 路径逃逸、未批准、未开启 `allow_write` 的写操作一律拒绝。

## 范围（做什么）

### CLI 与默认值（统一口径）

- `bugfix-loop [--home DIR] apply THREAD_ID [--write | --revert]`（实证：cli.py:57-75 现有子命令表；待验证：新增后 `bugfix-loop apply --help` 列出 `--write` / `--revert`）。
- **默认预览**：不带 `--write` 只做校验与 dry-run，不写仓库；`--write` 才落盘；`--revert` 从备份恢复。
- `runner.apply(thread_id, home, dry_run=True, revert=False)` 与 CLI 默认一致（消除原稿「默认 dry-run」与 `dry_run=False` 的矛盾；不再保留独立的 `--dry-run` 参数）。

### 补丁解析与安全校验（tools.py）

- 新增 `parse_patch(patch) -> list[PatchEntry]`（复用 #07 的 `patch_target_paths`；新增符号，待验证：`grep -rn parse_patch src` 当前无匹配）：
  - 建模：`---` / `+++`、`/dev/null`（只允许新建的 old 端；删除的 new 端一律拒绝）、`new file mode`、`deleted file mode`、`rename from|to`、`copy from|to`、`old mode` / `new mode`、`GIT binary patch` / `Binary files ... differ`。
  - 每个 entry 归一化出 `old_path` / `new_path` / `kind` / `mode`。
- 支持策略（本轮写死，唯一）：只支持 **modify**（old/new 均为普通文件）与 **create**（old 端为 `/dev/null`）。
- 拒绝策略（在任何备份/写入前全量判定，stderr 写类别名与路径）：
  - delete（new 端 `/dev/null`）、rename（`rename from|to`）、copy（`copy from|to`）。
  - mode 变更（出现 `old mode` / `new mode`，或 `new file mode` 不是 100644/100755）：拒绝（本轮不支持改权限）。
  - symlink（mode 120000）、submodule（160000）、binary 补丁（`GIT binary patch` / `Binary files ... differ`）。
  - 绝对路径、盘符、任一 `..` 组件、经 `safe_repo_path(repo, rel)` 逃逸的路径（实证：tools.py:40-46）。
  - 目标路径及其每一级父目录（repo 内）逐段 `lstat`：任一是 symlink 即拒绝，不论其指向何处（实证：tools.py:40-46 会 resolve 链接、只拒绝越界，指向 repo 内的链接会通过；非 Git `patch -p1` 会把链接替换成普通文件，而 manifest 只建模「普通文件 / 新建」，revert 无法恢复链接类型）。
- 交叉验证：解析出的路径集合（归一化后）必须等于 `patch_files` 的集合，不一致即拒绝，错误信息同时列出两个集合。
- `fix` 节点改用 `parse_patch` 生成 `patch_files`（替换 nodes.py:180 的正则），让声明集与本体同源；`apply` 仍重新解析本体做交叉验证（防 state 被篡改）。

### 事务与互斥（runner.py）

- 前置校验：`status == "done"` 且 `approved is True`（实证：nodes.py:280-286）；写操作要求 `allow_write is True`（实证：runner.py:112 默认 False、state.py:23）；`--revert` 要求存在备份清单。
- 锁顺序：先 `thread_lock`（#02），再 repo 级锁 `file_lock(<home>/.bugfix-loop/locks/repo-<sha256(repo)[:16]>.lock)`（新增路径，待验证：`apply` 持锁时文件存在）；全入口统一此顺序，避免死锁。
- 事务：解析并全量校验 → 先写 `manifest.json` → 备份受影响文件到 `<thread_dir>/backup/<apply_id>/` → 写入 → **落地 mode**（create 按解析出的 `new file mode` 显式 `chmod`：100644→0644、100755→0755，并 `stat` 复核；modify 必须保持原 mode。理由：`patch -p1` 不保留 Git 扩展头里的 mode，非 Git 路径实测会落成 0644；此步在同一事务内，失败同样按清单回滚）→ 任一步失败按清单逆序恢复（既有文件还原内容与 mode 并校验 sha256；新建路径直接删除）→ 成功后回写 `applied` / `applied_files` / `apply_output` / `backup_dir`。
- `manifest.json` 每项含：相对路径、`existed_before`、文件类型（普通文件 / 新建）、原始 sha256、备份路径（新建为 null）、mode。
- `--revert`：按 manifest 恢复并校验 sha256（`existed_before=false` 的项删除路径），然后清 `applied`。
- 应用命令：git 工作树先 `git apply --check` 再 `git apply`；否则先 `patch --dry-run -p1` 再 `patch -p1`（实证：本机两工具均存在，见背景）。
- 输出 JSON（`indent=2`、`ensure_ascii=False`，沿用 F11 风格）：`thread_id, applied, dry_run, files, output`。
- README 命令表与「安全与边界」更新（实证：README.md:39-44、README.md:84）。

## 非目标（明确不做）

- 不自动 commit、不 push、不建分支。
- 不做冲突自动解决或三方合并；冲突就失败并保留备份。
- 不改 `test_cmd` / `build_cmd` 的 `shell=True` 执行模型（F8；地图 C8）。
- 不修改 `run` / `resume` / `inspect` 的 JSON 字段（F11）。
- 不做跨机器共享目录的锁语义（同 #02）。
- 不支持 delete / rename / copy / binary / symlink / submodule / mode 变更（本批只支持 modify + create，见拒绝策略）。
- `--revert` 只用备份，不做反向应用 patch。

## 验收判据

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
- [ ] 持锁时 apply 超时 → 退出 1（复用 #02 的锁测试骨架）。
- [ ] 基线不回归：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → `OK` 且 skipped 数等于预期（#06 前 1，#06 后 2）（F10，R4/R5）。

## 实施提示

- 落点：`cli.py:57-75`（子命令）与 `cli.py:95-106`（分派）、`runner.py`（apply 实现）、`tools.py`（`parse_patch`）、`README.md:39-44,84`、`tests/test_bugfix_loop.py`。
- 陷阱：`repo` 默认 `.`（实证：runner.py:110），写前 resolve 成绝对路径并在输出回显。
- 陷阱：`git apply` 与 `patch -p1` 对 `a/` `b/` 前缀处理不同，两种 diff 形态都要测。
- 陷阱：备份目录不要写进 `artifacts`（F4 的 append-only 列表），避免 `inspect` 摘要变长。
- 陷阱：先解析并全量校验、再备份、最后写入；任何校验失败不得产生备份之外的副作用。
- 陷阱：manifest 必须先进事务（先写 manifest 再写文件，恢复以 manifest 为准）。
- 相关测试位置：`test_approve_finalizes`（实证：tests/test_bugfix_loop.py:110）、`test_auto_approve_finishes`（:221）。

建议索引: 补丁落地与回滚 → 墨典:_KnowledgeBase/memory/ 下补丁应用条目#apply子命令
