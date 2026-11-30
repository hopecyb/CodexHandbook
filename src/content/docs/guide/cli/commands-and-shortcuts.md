---
legacyVerification:
  status: "verified"
  products: "CLI"
  basis: "已对照当前官方 Developer commands 与 Non-interactive mode 页面，核实 `codex`、`codex exec`、`--cd` / `-C` 和会话内斜杠入口；快捷键仍引导读者以当前补全和 `--help` 为准。"
  checkedAt: "2026-08-26"
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: 仅核对本页关于 CLI 工作区内普通写入、命令与审批的说明。
  evidence:
    - label: OpenAI 官方审批组合表
      href: https://learn.chatgpt.com/docs/agent-approvals-security#common-sandbox-and-approval-combinations
title: 命令与快捷方式
description: CLI 子命令、会话内操作与键盘习惯——产品向说明，完整参数见参考区。
sidebar:
  order: 50
---

终端里效率来自三块：**启动方式**、**会话内快捷操作**、**与脚本/编辑器的配合**。本页讲用法与习惯；参数表见 [CLI 命令参考](/guide/reference/commands/) 与 [键盘快捷方式](/guide/reference/keyboard-shortcuts/)。

## 本页内容

- `codex` 与 `codex exec` 何时用哪个
- 交互会话里有哪些常见操作类型
- 如何把重复操作固化成别名或脚本

## 先分清什么

很多新手第一次看到 CLI，会下意识觉得“命令和快捷方式”就是背语法、背参数。

更实际的是先分清三件事：

- 你现在是在**边聊边做**
- 还是想让它**一次性跑完一个任务**
- 还是只是想把自己常重复的动作变短一点

分清这个，很多命令该怎么选就会清楚不少。

## 命令入口一览

| 你想做的事 | 入口 | 详解 |
|---|---|---|
| 边聊边改代码 | `codex` 交互 TUI | [交互模式](/guide/cli/interactive-mode/) |
| CI / 管道单次任务 | `codex exec` | [非交互模式](/guide/cli/non-interactive-mode/) |
| 改默认行为 | 配置文件 | [CLI 配置](/guide/cli/configuration/) |

:::note
`codex` 与 `codex exec` 当前均为 Stable 入口；具体参数仍以 `codex --help` 和 `codex exec --help` 为准。
:::

## 常见误会

### `codex` 和 `codex exec` 不是一高一低

很多人会把它理解成：

- 一个是简单模式
- 一个是专业模式

更实用的分法是：

- `codex` 适合你人在场，边看边引导
- `codex exec` 适合你提前把任务说清楚，让它按一次性流程执行

### 快捷方式不是越多越好

刚开始时，不需要把所有快捷键和 `/` 命令都记下来。

先掌握：

- 怎么启动会话
- 怎么查当前环境支持哪些 `/` 命令
- 怎么退出、重开、换目录

先会这几件事就够用了。

## 交互会话中的「快捷」

不同版本提供的具体键位与 `/` 命令不同，但类别稳定：

### 输入与历史

- 多行输入：按产品说明使用换行组合键（常见为 `Shift+Enter` 或编辑器模式）
- 回顾上一条任务：终端历史或会话内历史（若有）

### 斜杠命令

在提示符输入 `/` 可触发内置流程（审查、压缩上下文等）。**不要背死列表**——以当前环境 `/` 补全为准。学习向分类见 [斜杠命令速查](/guide/reference/slash-commands/)。

### 审批相关

发任务前先确认工作目录和允许修改的文件。常见的 Auto 模式下，工作区内的普通写入和本地命令可以直接执行，不一定弹窗。如果出现审批请求，先核对命令、目标和影响范围；完成后无论是否弹窗，都要看实际文件差异。其他模式和组织策略见[审批与沙盒](/guide/cli/approvals-and-sandbox/)及 [OpenAI 审批组合表](https://learn.chatgpt.com/docs/agent-approvals-security#common-sandbox-and-approval-combinations)。

## Shell 层快捷（推荐）

把「进入项目 + 启动 Codex」写成函数，减少目录错误：

```bash
# ~/.zshrc 示例（按需修改）
cx() {
  cd "$1" || return 1
  codex
}
```

非交互审查可封装为脚本，prompt 放在 `prompts/review.md`，便于版本管理。

## 可以这样熟悉

刚开始用 CLI，可以按这个顺序熟悉：

1. 先在正确目录里启动 `codex`
2. 再判断什么时候该用 `codex exec`
3. 最后再把高频动作收成 alias、函数或脚本

这样不太容易一上来就陷入“工具还没用顺，又给它封装了一层”的情况。

## 与 IDE / App 的分工

| | CLI | IDE 扩展 |
|---|---|---|
| 上下文 | `--cd` / `-C` 指定目录、工具读盘 | 打开文件、选中代码 |
| 适合 | 脚本、SSH 远程、纯终端 | 边改边看 diff |
| 快捷方式 | 终端键位 + `/` | 编辑器命令面板 |

IDE：[本地任务工作流](/guide/ide/local-task-workflow/)

## 常见错误

- 在错误目录启动，改到隔壁项目
- 把应用内 `/review` 当成终端子命令在外部 shell 执行
- 交互会话里粘贴未审查的第三方「万能 prompt」

不用急着背所有命令和快捷键。先搞清楚“我现在是要边聊边做，还是让它一次跑完”，命令选择就会简单很多。

## 验收清单

- [ ] 能在目标仓库根目录启动交互会话
- [ ] 知道去哪查当前版本支持的 `/` 命令
- [ ] 能写一条最小的 `codex exec` 只读任务（若环境提供）

## 参考来源
- OpenAI Codex CLI 文档
