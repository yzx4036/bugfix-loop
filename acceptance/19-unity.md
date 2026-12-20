# 19-unity（#19 Unity 验收指针）

Unity 的验收 demo 不在本目录（Unity 工程是独立仓库）：

- 工程：`E:\_Proj\UnityProj\ProjZero-MineSweeper\Unity`
- 测试程序集：`Assets/Tests/Editor/minesweeper.Tests.Editor.asmdef` + `SmokeTests.cs`
- 编辑器内：`uloop run-tests --project-path <Unity 目录>` → 1 passed（2026-12-20 实测）
- batchmode：`unity-batchmode` adapter（`UNITY_EXE` 或自动找 Unity Hub）→ results.xml 解析（2026-12-20 实测 1 passed / 0 failed）
- 接入与四个高频坑：`docs/adapters.md` 第 3 节
