# 实际键盘路径：同一串按键，两个落点

2026-11-30，macOS arm64，Playwright 1.62.1 驱动本机 Chromium 153.0.8010.12（headless shell），1280 × 720。两次都新开浏览器上下文，设为离线，直接从本地文件载入无片段地址。脚本发送真实浏览器键盘事件，没有用点击或 JavaScript 的 focus() 代替 Tab。

| 顺序 | 故障版：实际焦点 | 修复版：实际焦点 |
|---|---|---|
| Tab | 跳到主要内容 | 跳到主要内容 |
| Tab | 回到活动标题 | 查看参与说明 |
| Shift+Tab | 跳到主要内容 | 跳到主要内容 |
| Tab | 回到活动标题 | 查看参与说明 |
| Enter | 标题 · #event-title | 参与说明区块 · #participation |
| Tab | 回到活动标题 | 回到活动标题 |
| Enter | 标题 · #event-title | 标题 · #event-title |

**判定。**检查了每一步的活动元素、片段地址、焦点轮廓样式和它是否与视口相交。另打开第二次 Tab 后的两张运行截图：故障页在靠下的“回到活动标题”上出现橙色框；修复页在首屏“查看参与说明”上出现橙色框。页面看起来都有主链接，只有修复页的键盘顺序能到它。两份 HTML 唯一差异是移除了主链接上的 `tabindex="-1"`；目的地区块上的 `tabindex="-1"` 则保留，用于抵达时接住焦点，不必独占一次 Tab。

**离线复跑（可选）。**在已装 Node.js、Playwright 和对应 Chromium 的环境，从包根运行。若使用已有的其他 Chromium 可执行文件，用环境变量 `CHROMIUM_PATH` 指向它。读者手测不需要这些依赖。

```sh
node validation/check.js starter/index.html
node validation/check.js solution/index.html
```

第一条预期退出 1、`pass: false`（首次失败在第二次 Tab）；第二条退出 0、`pass: true`（7/7 步符合预期）。原始结果含每一步焦点和地址，见 `before.json`、`after.json`。未运行 Firefox、Safari、屏幕阅读器或真实手机测试；不据此承诺所有用户都能使用。页面没有收集或发送报名数据。
