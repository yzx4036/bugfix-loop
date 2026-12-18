这是第二轮回审（rev2）。第一轮你给出 VERDICT: adjust，现逐条说明修复，请复核是否真正关闭、是否引入新问题。

## 已修项（请逐条验证）

1. dap.py read_message：header 已开始但 EOF 时抛 DAPError（新增测试 "truncated header": b"Content-Length: 3"）。
2. probe.py collect_dump：新增 MAX_SCOPES=10，scope 超限标记 truncated（新增测试 test_collect_dump_caps_scopes）。
   - 关于「validate_dump 拒绝超长值」：未采纳硬上限校验，理由：validate 负责结构契约，长度上限在采集端（collect_dump/_bounded）已强制执行；本地 dump 是可信产物，硬校验会误拒合法长路径。请评估该理由是否成立。
3. probe.py DAPDebugAdapter：start 握手失败时调用 stop() 清理；stop() 终止并等待进程、关闭管道、join reader 线程（新增测试 test_dap_start_failure_cleans_up_the_process）。
4. tools.py .bugfixignore：含 "/" 的模式按仓库相对路径匹配（logs/*.log），不含 "/" 的按路径组件匹配；sandbox 与 grep_repo 语义一致（新增测试 test_bugfixignore_matches_directory_globs）。
5. README：补 artifact_manifest（inspect）与 artifact_globs（任务字段）。
6. uloop.py：Ready 必须是严格布尔 true（新增测试 test_string_ready_is_not_accepted）。
7. test_engine_parity.py：_TIMING_RE 收窄为只清洗 unittest 的 "Ran N tests in X.XXs"（新增测试 test_timing_normalisation_only_touches_unittest_timings）。

## 当前基线

`PYTHONPATH=src python -m unittest discover -s tests -q` → Ran 164 tests, OK（仅 2 个 Windows 锁测试 skip）。
工作区仍未提交，审查范围同 rev1。

## 输出格式

仍按 VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES，每条带 file:line 与可证伪判据。
