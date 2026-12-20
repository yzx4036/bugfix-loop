# 13-device（#13 adb/hdc 设备 adapter 验收）

真机冒烟：通过 `hdc` adapter 在已连接设备上执行一条无害命令并校验回显。

## 前置

- `HDC_EXE` 指向 hdc（例：`D:\\HarmonyOS\\sdk\\default\\openharmony\\toolchains\\hdc.exe`）
- `HDC_SERIAL` 为 `hdc list targets` 里的序列号
- 同一设备上的并发任务由设备锁串行化（`BUGFIX_DEVICE_LOCK_DIR` 可覆盖锁目录）

## 跑法

```powershell
$env:HDC_EXE = "D:\HarmonyOS\sdk\default\openharmony\toolchains\hdc.exe"
$env:HDC_SERIAL = "23F0223B10006196"
python acceptance/13-device/smoke.py
```

## 验收判据

- [ ] 设备在线时退出码 0，输出含 `bugfix-device-ok`
- [ ] 设备不在线时明确报错（列出在线设备）
- [ ] 无 serial 时拒绝隐式选择（多设备）或自动选定唯一设备
- [ ] 两线程并发同一设备时串行执行
