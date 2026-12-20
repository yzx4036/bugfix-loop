# 10-web（#10 Web/浏览器 adapter 验收）

Playwright 浏览器测试 demo：`app.js` 里有一个真实缺陷（单击 +2 而不是 +1），
`tests/counter.spec.js` 在缺陷上是红的。

## 前置

```powershell
npm install -D @playwright/test
npx playwright install chromium
```

## 跑法（在本目录执行）

```powershell
# 先手工确认红：
npx playwright test

# 交给 bugfix-loop（adapter=playwright，自动解析入口并汇报本次报告目录）：
bugfix-loop --home $env:TEMP\web-home run --task task.json
```

## 验收判据

- [ ] 缺陷代码上 `npx playwright test` 红
- [ ] 修复后绿
- [ ] `playwright-report/index.html` 与 `test-results` 出现在线程 `artifacts/`
- [ ] 未安装 Playwright 的机器上相关测试 skip，离线基线绿
- [ ] webServer 起停干净（端口 8080 释放）
