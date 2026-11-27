---
legacyVerification:
  status: "verified"
  products: "IDE"
  basis: "OpenAI Help Center 当前《Using Codex with your ChatGPT plan》仍明确支持 Codex IDE extension，并说明其与 CLI、桌面 App 属于并列本地客户端；本页只作为 IDE 章节导航，强调“当前文件、选区与 diff 审查”这一稳定工作方式。"
  checkedAt: "2026-07-26"
title: IDE 扩展
description: 在编辑器内使用 Codex——安装、上下文、本地与云端任务、审查与设置。
sidebar:
  order: 12
---

IDE 扩展适合**边写边看 diff**：打开文件、选中代码、在侧边栏描述任务。本章覆盖从选型到审查的完整路径。

如果平时就在编辑器里写代码或改文档，IDE 往往就是最自然的入口。

它会直接带上你当前打开的文件和选区，所以很多“小范围修改”任务更容易收住范围。

![插画：编辑器里选中一段代码，侧边栏的小助手给出就地修改建议，旁边是接受按钮](/illustrations/zh/ide.webp)

## 章节导航

| 主题 | 页面 |
|---|---|
| 选型 | [支持的编辑器](/guide/ide/supported-editors/) |
| 安装 | [安装](/guide/ide/installation/) |
| 上下文 | [编辑器上下文](/guide/ide/editor-context/) · [选区与打开文件](/guide/ide/selected-code-and-open-files/) |
| 工作流 | [本地任务](/guide/ide/local-task-workflow/) · [云端任务](/guide/ide/cloud-task-workflow/) |
| 质量 | [审查变更](/guide/ide/reviewing-changes/) |
| 配置 | [设置](/guide/ide/settings/) |
| 排障 | [排障](/guide/ide/troubleshooting/) |

入门捷径：[安装 IDE 扩展](/guide/getting-started/install-ide-extension/) · [选择客户端](/guide/choose-your-client/)

## 先留意这几件事

第一次用时，可以留意这三件事：

1. 它会参考你当前打开的文件
2. 你可以用选区把范围卡得更准
3. 改完后仍然要自己审查 diff

IDE 扩展适合“小范围、边看边改”的任务，但范围控制和审查还是少不了。
