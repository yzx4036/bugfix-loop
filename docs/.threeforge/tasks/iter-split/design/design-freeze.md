# 定案书：迭代拆分 issue 设计（design-freeze）

日期：2026-12-16 · 任务：`iter-split` · 状态机：`opencode-design → ready_for_review → review_completed`

## 1. 判定

**FREEZE（定案）**：首批 6 票（`#07(P0) → #01 → #02 → #04 → #05 → #06`，#03 移出）可以发布为 GitHub Issue。

依据：
- 原设计轮 → Codex 全量对抗审查（Adjust）→ 修订 rev1 → 窄复核 rev1（needs_revision，4 阻断）→ 修订 rev2 → 窄复核 rev2（needs_revision，B4 半修 + N1）→ 编排层机械收口 → 定案。
- 窄复核 rev2 认定 **B1/B2/B3/B5 真修**；B4 与 N1 由编排层按 A5.2 直改（见 §3）。
- 收敛判据（提前写死）：无当前批次级阻断即定案。直改后已无批次级阻断。

## 2. 遗留清单（非阻断，按批收口）

| # | 问题 | 收口批次 | 依据 | 收口判据 |
|---|---|---|---|---|
| 1 | #02 与 #04 同改 runner 临界区，失败快照的 `save_state` 必须留在线程锁内 | #04 合入 #02 之后的集成批 | REVIEW-CODEX-REV2 §4；`issue-02-thread-lock.md:31-32`、`issue-04-llm-resilience.md:48-52` | 集成后跑 #04 的 bogus/401 用例 + #02 的持锁超时用例，断言失败快照写入发生在持锁区间内 |
| 2 | #01 的 YAML 解析只能证明语法，不能证明 GitHub Actions schema/触发器有效 | #01 实施批 | REVIEW-CODEX-REV2 §4；`issue-01-engineering-baseline.md:38-43` | workflow 在真实仓库被 GitHub 解析并触发一次，或引入 actionlint 且退出码 0 |

## 3. 编排层直改项（rev3 机械收口）

按 A5.2 直改准入（必办项 ≤3、判据单点可枚举、集中一份文档、门禁可自跑），直接修改 `issue-05-apply-patch.md`：

1. **B4 残留**：拒绝策略新增「目标及每级父目录逐段 `lstat`，任一 symlink 即拒绝」；验收新增「repo 内既有 symlink 目标/父级」负例（`link` 与 `link/x` 各一例，断言类型与全量快照不变）。
2. **N1**：事务新增「落地 mode」步骤（create 按 `new file mode` 显式 chmod 并 stat 复核，modify 保持原 mode，失败同事务回滚）；验收新增「`umask 077` 下 100644/100755 精确为 0644/0755，revert 后消失，Git 与非 Git 两后端同组断言」。

## 4. 效力声明

- 本轮最后两处修正**只做机械核验，未跑第三轮窄复核**（A5.4）。验证已挪到更硬的关：`issue-05-apply-patch.md` 的实现批判据（symlink 负例、`umask 077` 的精确 mode 断言、全量 sha256 快照、两后端一致）。
- 两份 REVIEW 报告（REVIEW-CODEX.md / REVIEW-CODEX-REV1.md / REVIEW-CODEX-REV2.md）为审查产物，只读，未修改。

## 5. 门禁读数（编排层亲跑）

| 门 | 读数 | 判定 |
|---|---|---|
| 证据门 `verify-design-evidence.py` | 79 条引用 / 缺文件 0 / 越界 0 / 符号零命中 4 | PASS（4 条经人工分拣全为假阳：同行多符号并集 2、拟新增符号 2） |
| 行数门（issue ≤120） | 07=65、01=56、02=68、04=90、05=100、06=73；地图 89 | PASS |
| 离线基线 | `PYTHONPATH=src python3 -m unittest discover -s tests -q` → 21 tests OK（1 skipped） | PASS |
| 关键判据 grep | `lstat / chmod / umask 077 / 0644 / 0755` 在 issue-05 命中 | PASS |

## 6. 产物

- `00-iteration-map.md`（迭代地图与发布顺序）
- `issue-07-patch-verify-isolation.md`（P0）
- `issue-01-engineering-baseline.md`
- `issue-02-thread-lock.md`
- `issue-04-llm-resilience.md`
- `issue-05-apply-patch.md`
- `issue-06-engine-parity.md`
- `REVIEW-CODEX.md` / `REVIEW-CODEX-REV1.md` / `REVIEW-CODEX-REV2.md`（审查留痕，只读）
