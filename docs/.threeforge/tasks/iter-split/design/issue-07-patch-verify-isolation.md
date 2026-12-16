# 缺陷：verify 在隔离副本中应用补丁后再验证

标签建议: bug, testing
依赖: 无
规模: L（隔离副本生命周期 + verify 重写 + 正负例与路径安全测试，改的是产品主链）

## 背景

- `fix` 只把补丁写进线程产物目录（实证：nodes.py:178-185）；`verify` 随后直接在 **原仓库** 上跑 `build_cmd` / `test_cmd`（实证：nodes.py:190-219）；README 也明确补丁不回写仓库（实证：README.md:84）。
- 结果是补丁从未进入被测代码：测试原本就绿时 verify 假绿直接进 gate；测试原本红时补丁也修不好它，只会耗尽重试预算。
- 现有「通过」样例只测 `score([5, 6])`，在缺陷版本上本来就过，完全没有证明空列表缺陷被修（实证：tests/test_bugfix_loop.py:31-45）。
- 这不是 #05 的重复：#05 管人审后的落库，本票管 gate 前的「补丁确实修了 bug」证明（REVIEW-CODEX.md §5-1）。

## 目标

1. `verify` 在一次性隔离副本中先证明缺陷（红），应用补丁后再证明修复（绿）。
2. 原仓库在 verify 前后字节不变；git 仓库还要求工作树与索引不变。
3. 无法证明（原本就绿、补丁应用失败、路径逃逸）时明确失败，绝不进 gate。

## 范围（做什么）

- `tools.py` 新增沙箱辅助：
  - `repo_sandbox(repo)` 上下文管理器：`tempfile.mkdtemp(prefix="bugfix-sandbox-")` + `shutil.copytree(repo, dst, symlinks=True, ignore=shutil.ignore_patterns(".git", ".bugfix-loop", "__pycache__", "*.pyc"))`；`finally` 中 `shutil.rmtree(dst, ignore_errors=True)`。
  - 选 **tempfile 目录复制** 而不是 `git worktree`：`repo` 不保证是 git 工作树（本项目自身就不是 git 仓库，requirements.md §5）；worktree 只在 git 仓库可用。
  - `patch_target_paths(patch)`：从 patch 本体扫描 `---` / `+++` / `rename from|to` / `copy from|to` 行，返回非 `/dev/null` 的原始 header 路径（不做安全判断；最小实现，#05 在其上扩展成完整 `parse_patch`）（新增符号，待验证：`grep -rn "repo_sandbox\|patch_target_paths" src` 当前无匹配）。
  - `patch_real_path(header)`：与 apply 的 `patch -p1` 完全相同的 strip 语义：先拒绝绝对路径、盘符、任一 `..` 组件；再去掉第一级组件（正常补丁为 `a/`、`b/` 前缀，即 `-p1` 后的真实目标；其他前缀同样 strip，不因此放行），结果为空则拒绝（新增符号，待验证：`grep -rn "patch_real_path" src` 当前无匹配）。
- `nodes.py` 的 `verify`（实证：nodes.py:190-219）重写为：
  1. `repo` 或 `patch` 为空 → `verify_ok=False`，不跑任何命令。
  2. 目标路径 = `patch_target_paths(patch)` ∪ `patch_files`（去掉 `/dev/null`）；`patch_target_paths` 的原始 header 路径先过 `patch_real_path` 得到 strip 后的真实目标（不得用未 strip 的 header 路径做预检），`patch_files` 已是 `b/` 前缀剥离后的相对路径（实证：nodes.py:180）；每个真实目标再过 `safe_repo_path(sandbox, rel)`（实证：tools.py:40-46 会 resolve 并拒绝逃逸）；绝对路径、盘符、任一 `..` 组件、指向副本外的 symlink 一律拒绝。
  3. 在副本上先跑 `test_cmd`（缺陷测试）：**退出 0 → `cannot_prove_fix`**（`verify_ok=False`、`attempts+1`、log 记录），不应用补丁。
  4. 在副本上应用补丁：`patch -p1 --batch --forward`（实证：本机 `patch --version` → 2.0-12u11-Apple，三个参数实测可用；副本忽略 `.git`、不是 git 工作树，故不依赖 `git apply`）。应用失败 → `verify_ok=False`，`verify_output` 带应用输出。
  5. 应用后依次跑 `build_cmd`（若配置）与 `test_cmd`；全 0 → `verify_ok=True`，否则失败并带输出。
  6. 无 `test_cmd` → `cannot_prove_fix`（没有缺陷测试就没有证据）；同步改写 `test_no_test_cmd_reaches_gate`（实证：tests/test_bugfix_loop.py:217-219）。
- `graph.py:61-64` 的 `repro → fix → verify` 边保持不变；`route_verify`（实证：nodes.py:222-227）语义不变，不需要新边。

## 非目标（明确不做）

- 不做人审后的真仓库写入与回滚（#05）。
- 不做完整补丁安全模型（mode / rename / binary / symlink 的写入门禁归 #05）；本票只做「不写出副本」的最小校验。
- 不改 `test_cmd` / `build_cmd` 的 `shell=True` 执行模型（F8）。
- 不保证依赖 `.git` 元数据的测试命令在副本中可跑（副本忽略 `.git`，见范围）。
- 不改退出码契约（T6，实证：README.md:53）。

## 验收判据

- [ ] 正例：临时 repo = 缺陷版 `compute.py` + 断言空输入的失败测试；MockLLM 补丁修复；`run --auto-approve` 后 `status == "done"`、`verify_ok is True`，`log` 同时含 pre-patch red 与 post-patch green 两条记录。
- [ ] 负例：测试在原代码上本来就绿 → `verify_ok is False`、`log` 含 `cannot_prove_fix`、不出现 `awaiting_approval`，最终 `status == "failed"`。
- [ ] 原仓库不变：运行前后对 repo 全量文件做 sha256 快照相等；git 仓库另断言 `git status --porcelain` 输出为空。
- [ ] 补丁应用失败（上下文不匹配的 diff）→ `verify_ok is False`、`verify_output` 含应用错误、`attempts` 加 1。
- [ ] 空 patch → `verify_ok is False`，`test_cmd` 未被调用（用一个会写哨兵文件的 `test_cmd` 断言哨兵不存在）。
- [ ] 路径逃逸（old/new 两端分别覆盖）：`--- a/../../x`、`+++ b/../outside.txt`、绝对路径、symlink parent（副本内链接指向副本外）→ 全部在调用 patch 前失败（打桩断言 patch 未被调用），副本外无新文件，sandbox 外与原 repo 的全量 sha256/存在性快照不变。
- [ ] 无 `test_cmd` → `verify_ok is False`、`log` 含 `cannot_prove_fix`（现有 tests/test_bugfix_loop.py:217-219 同步改写）。
- [ ] 沙箱清理：成功 / 失败 / 异常三条路径后，临时根下无 `bugfix-sandbox-*` 残留（测试内把临时根指向自己的临时目录更稳）。
- [ ] 基线不回归：`PYTHONPATH=src python3 -m unittest discover -s tests -q` → `OK` 且 skipped 数等于预期（#06 前 1，#06 后 2）（F10，R4/R5）。

## 实施提示

- 落点：`nodes.py:190-219`（verify）、`tools.py:19-46`（`run_cmd` / `safe_repo_path` 旁加沙箱）、`graph.py:61-64`（确认边不变）、`tests/test_bugfix_loop.py`。
- 陷阱：`run_cmd(cmd, cwd=repo)` 现在传原仓库，必须全部改成 sandbox；漏一处就是原仓库被写。
- 陷阱：`repo` 可能是 `.` 相对路径（实证：runner.py:110 默认值），复制前 `Path(repo).expanduser().resolve()`。
- 陷阱：若 `home` 在 repo 内，`.bugfix-loop` 会被复制，必须在 ignore 列表里。
- 陷阱：`shutil.copytree` 遇断链 symlink 会抛错；`symlinks=True` 保留链接，校验阶段拒绝指向副本外的链接。
- 相关测试位置：tests/test_bugfix_loop.py:61-99（setUp / write_task：缺陷测试要改成真红）、:206-219（verify 与 no-test_cmd 用例）、:270-277（跨引擎）。

建议索引: 隔离验证与补丁沙箱 → 墨典:_KnowledgeBase/memory/ 下验证条目#隔离副本
