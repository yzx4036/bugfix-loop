# 验收 demo 总目录

所有 issue 功能验收的 demo 统一放在本目录，按 issue 编号分组。

| 目录 | 对应 issue | 类型 | 状态 |
|------|-----------|------|------|
| `10-web/` | #10 Web/Playwright adapter | Playwright 浏览器测试 | 工程样例（未装 Playwright，未实跑） |
| `11-godot/` | #11 Godot headless adapter | Godot headless 脚本 | 工程样例（未装 Godot，未实跑） |
| `13-device/` | #13 adb/hdc 设备 adapter | 真机冒烟 | 可在已连接设备上运行 |
| `19-unity.md` | #19 Unity 验收 | 指针 | 见文档 |
| `21-e2e/` | #21 端到端 | Python 缺陷项目 | 可用 mock 或真实模型跑完整闭环 |

## 通用原则

- 每个 demo 自带 `README.md`：前置、跑法、验收判据
- 缺陷必须是真缺陷（补丁前红、补丁后绿），不许用「本来就绿」的测试充数
- 环境缺失时 skip，离线基线保持绿
