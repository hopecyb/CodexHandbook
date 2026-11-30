---
caseCategory: creation
directoryOrder: 40
title: 搭建网站：从活动资料到可预览页面
description: 下载需求、起始页面和参考成品，练习响应式布局、键盘操作及一次可复现的按钮故障修复。
contentType: case
audiences: [creator, developer]
level: beginner
outputs: [html, markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: 原参考页：Python 3.12.11 / Darwin arm64、Codex 内置浏览器，桌面及窄屏；键盘练习：Playwright 1.62.1 / Chromium 153.0.8010.12，1280 × 720。
  summary: 原参考页与链接故障于 9 月检查；11 月新增键盘练习，用同一串按键实测修复前后。不代表跨浏览器兼容、无障碍合规或读者通关。
  evidence:
    - label: 浏览器复核与实际视觉修正
      href: /downloads/reading-event/validation/browser-review.md
    - label: 链接故障与修复日志
      href: /downloads/reading-event/validation/recovery.json
    - label: 键盘故障与修复后的逐键记录
      href: /downloads/keyboard-event/validation/record.md
assets:
  - path: /downloads/reading-event/reading-event-1.0.0.zip
    purpose: 固定需求、合成事实、起始HTML、参考页面、错误样本、验收模板与验证脚本
    license: CC0-1.0
    version: 1.0.0
  - path: /downloads/keyboard-event/keyboard-event-1.0.0.zip
    purpose: 同一虚构活动的键盘故障页、修复页、验收单和浏览器焦点轨迹
    license: CC0-1.0
    version: 1.0.0
---

把一份活动资料做成可在浏览器打开的单页网站。此次交付是本地静态页面和验收记录；活动与地点均为虚构，报名方式尚未确定。

[下载完整练习包](/downloads/reading-event/reading-event-1.0.0.zip) · [打开参考成品](/downloads/reading-event/solution/index.html) · [材料说明](/downloads/reading-event/README.md)

## 目标与准备

页面包含活动介绍、时间、地点、名额、费用、准备事项和待确认信息。主按钮只跳到本页参与说明，不伪装成可以报名。

解压后将 starter 复制为新的 work 目录，让模型只编辑 work/index.html。把包根目录的 facts.md、brief.md 和 prompt.md 作为只读输入，完成后再看 solution 答案。可直接用浏览器打开HTML，无需安装前端依赖。

如果要用本地服务器，按 README 的可选 Python 命令操作。若端口占用，换空闲端口，不终止未知服务。

## 提交任务

```text
根据 facts.md 和 brief.md，将当前 index.html 完成一页阅读分享会网站。
只改 index.html，使用 HTML 和内联 CSS，不新增依赖，不联网，不部署或发送。
报名方式保持待确认，主按钮只跳到页面参与说明。
完成后检查桌面、375px窄屏、键盘焦点和页内链接；
列出实际检查结果与未完成项，不把未运行写成通过。
```

[布局参考](/downloads/reading-event/wireframe.md)说明桌面双列与手机单列的阅读顺序。配色和装饰可以不同，活动事实、未知项与验收条件不能改变。

## 检查成品

| 检查 | 完成标准 |
|---|---|
| 事实 | 2026-10-17 14:00—15:30、虚构阅览室、18人、免费、自愿带书均与资料对应 |
| 未知 | 报名方式保留待确认，不编二维码、电话或链接 |
| 手机 | 375px窄屏可阅读，页面不横向溢出 |
| 操作 | Tab可到主按钮，焦点可见；Enter或点击能到参与说明 |
| 范围 | 只修改work/index.html，没有新增依赖、表单收集或外部发布 |

将[验收模板](/downloads/reading-event/review-template.md)复制到工作目录之外，填写自己的结果。参考成品由作者编写，不能拿作者记录代替本次模型产物的验收。

## 跟做一次按钮故障修复

包中 fixtures/broken.html 的按钮错误地指向 #signup，页面实际区块是 #participation。页面看起来完整，但按钮找不到正确目的地。

可选运行：

```sh
python3 validation/reproduce.py
```

复现器在临时目录检查错误页，退出1并报告missing-fragment；只替换href后再检查，退出0。原始fixture保持不变。[保存的日志](/downloads/reading-event/validation/recovery.json)包含两次检查的输出。

不要通过删除按钮或忽略检查来“修复”。只改目标链接，再实际点击核对。链接脚本不理解设计、事实或键盘体验，这些仍需单独检查。

<span id="keyboard-event"></span>

## 不用鼠标验收活动页

这次链接地址是对的，但只用键盘的人能到达它吗？[下载键盘验收练习包](/downloads/keyboard-event/keyboard-event-1.0.0.zip)。它沿用同一场虚构分享会，另设了一个故障；不用改上一节的页面，也没有真实报名入口。

<figure class="workshop-illustration">
  <img src="/illustrations/zh/keyboard-event.webp" srcset="/illustrations/zh/keyboard-event-560.webp 560w, /illustrations/zh/keyboard-event.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="键盘的跳格键与活动页相连，焦点框圈出页面上的一个链接。" loading="lazy" decoding="async">
  <figcaption>盯住焦点框再按下一键。示意图不是实测截图，具体落点以练习页为准。</figcaption>
</figure>

**先当一次访客。** 把 `starter/` 复制为 `work/`，另存一份[验收单](/downloads/keyboard-event/review.md)。在新的桌面浏览器标签页打开 `work/index.html`，从没有 `#` 片段的地址开始。全程不用鼠标；看焦点框，也就是“下一次按键会作用在哪里”的轮廓。

| 连续按键 | 正常情况下，眼前应该发生什么？ |
|---|---|
| `Tab` → `Tab` | “跳到主要内容”先出现；第二次应在“查看参与说明”上看到焦点框。 |
| `Shift+Tab` → `Tab` | 能退回“跳到主要内容”，再向前回到主链接，不跳过、不困住。 |
| `Enter` | 焦点移到“参与说明”区块，地址以 `#participation` 结尾；这里仍写着“报名方式尚未确定”。 |
| `Tab` → `Enter` | 框移到“回到活动标题”；激活后焦点回到标题，地址以 `#event-title` 结尾。 |

在故障页，**第二次 Tab 就越过主链接**，落到下方的“回到活动标题”。记下第一次偏离的按键和实际落点，再交给 Codex；只说“按钮坏了”可能让它去修一个本来就正确的地址。

```text
只修 work/index.html：从页首按两次 Tab，焦点越过“查看参与说明”，落到“回到活动标题”。
保留现有 href、活动资料和焦点框，不加报名表、不联网或发送。
找出让主链接退出 Tab 顺序的属性。改完列出要复测的按键，未实际检查的结果请留空。
```

**修复后从头再走一遍。** [参考修复](/downloads/keyboard-event/solution/index.html)只移除主链接上的 `tabindex="-1"`，让带 `href` 的链接恢复正常 Tab 顺序。不要全页搜索替换：目的地区块保留这个属性，才可在页内跳转时接住焦点，而不额外占一格 Tab。另开新标签页再按表中七个键，把两次实际落点并排写下。

[实测记录](/downloads/keyboard-event/validation/record.md)给出了同一 Chromium 上修复前后每一步的焦点和地址。若你的第一次 Tab 就进了浏览器工具栏，先确认网页拿到了焦点，且浏览器设置允许 Tab 遍历链接；记下环境差异。通过这一条路径，不等于做过屏幕阅读器、所有浏览器或整站的无障碍验收。

## 实际视觉修正与验证边界

作者首次手机检查发现装饰书本文字挤出卡面，调整窄屏字级和内边距后重新检查。桌面与手机页面、键盘焦点、主按钮和F1—F7事实的观察记录见[浏览器复核](/downloads/reading-event/validation/browser-review.md)。

本次未测试所有浏览器、真实手机、完整屏幕阅读器操作或独立读者通关；没有发布网站，也没有测量模型成功率。需要发布时，另行确认托管位置、公开内容与部署权限。

下一步：[审查差异](/guide/quality/review-diffs/) · [失败恢复实录](/guide/reference/troubleshooting/failure-recovery-lab/)
