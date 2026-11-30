---
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: 核对 CLI 的 /title 与 /rename 分别操作终端标题和已保存聊天名称。
  evidence:
    - label: OpenAI CLI 命令参考
      href: https://learn.chatgpt.com/docs/developer-commands?surface=cli
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE"
  basis: "已对照当前官方桌面 App Slash commands 与 Developer commands，明确不同工作面的命令集合并不相同；列出的命令均来自当前官方表，最终可用性仍以 composer 补全为准。"
  checkedAt: "2026-11-19"
title: 斜杠命令与快捷入口
description: / 命令与 $ Skill 调用——学习向速查，非完整参数手册。
sidebar:
  order: 40
---

第一次看到斜杠命令，很多人会以为这是一堆要硬记的黑话。把它看成一组可以主动点名使用的快捷入口，会顺一些。

它们一般用于快速进入某种固定模式或内置流程。斜杠命令（`/command`）和 [Skill](/skills/overview/) 的 `$name` 调用相关，但不是一回事。具体列表**随产品与访问权限变化**，而且桌面 App、CLI、IDE 与 ChatGPT Web 的集合不同。使用前请以当前 composer 的 `/` 补全与官方文档为准。

## 概念区分

| 入口 | 谁发起 | 典型用途 |
|---|---|---|
| `/review` 等斜杠命令 | 你输入 `/` | 内置或配置的固定流程 |
| `$skill-name` | 你或模型 | 项目或用户 Skill |
| 自然语言 | 你 | 通用任务 |

## 直接区分三者

- `/命令`：你在聊天里主动点一个快捷入口
- `$skill`：你或模型点名使用某个 Skill
- 自然语言：你直接说需求，让模型自己判断怎么做

如果你只是想更快进入一个已知流程，试 `/命令` 会更直接。

## 它是什么

- 不是终端指令
- 不是神秘黑话
- 可以把它当成聊天界面里的“快捷按钮入口”

它比较适合用在这些场景：

- 你已经知道自己想进入哪种流程
- 你不想每次都重新把同样的意图说一遍

## 常见误会

### 1. 斜杠命令就是终端命令

它是聊天界面里的快捷入口，不是让你在 shell 里执行的 `codex ...` 命令。

### 2. 斜杠命令列表是固定不变的

不同产品、版本和环境里可用命令都可能不同，直接看当前环境里的 **补全列表** 更靠谱。

### 3. 用了斜杠命令，就不受审批和沙盒影响

如果它背后会触发写文件、跑命令、联网等动作，照样会受当前策略约束。

### 4. 不会斜杠命令，是不是就用不好 Codex

自然语言本身就能完成大多数任务。斜杠命令更多是在你已经熟一点之后，用来提速和走固定入口。

## 当前精选入口

下面是按工作面挑出的常用项，不是完整清单。先输入 `/` 查看当前客户端、账号和工作区实际提供的命令。

### 桌面 App / IDE

- `/plan`：切换多步骤规划模式
- `/review`：审查未提交变化或与基线分支比较
- `/status`：查看 chat ID、上下文用量与 rate limits
- `/mcp`：查看 MCP 连接状态
- `/init`：为当前项目生成 `AGENTS.md` 脚手架

### CLI 特有的会话控制

- `/permissions`：调整当前会话的权限方式
- `/agents`：检查或切换 Agent 线程
- `/model`：选择当前模型
- `/status`：核对当前会话设置
- `/pets` / `/pet`：打开宠物入口（支持的客户端/终端）
- `/statusline`：配置状态栏
- `/title`：配置终端窗口或标签页标题中显示的项目，不改聊天名
- `/rename`：修改当前聊天的保存名称，方便以后找回（[官方 CLI 命令参考](https://learn.chatgpt.com/docs/developer-commands?surface=cli)）
- `/theme`：选择界面主题
- `/export`：导出当前会话
- `/recap`：生成会话回顾
- `/debug-config`：检查合并后的配置
- `/keymap`：查看或配置快捷键

ChatGPT Web 有自己的 composer 命令菜单，不能假设桌面 App 或 CLI 的命令在 Web 中同名可用。

## 使用时注意

1. **先 `/` 看一眼** 当前环境支持什么，不要背过时列表
2. 团队固定流程优先做成 **Skill + 文档**，减少「只有老手知道命令名」
3. 斜杠命令触发的写操作，仍受沙盒与审批约束

## 直接试的方法

可以直接这样试：

1. 输入 `/`
2. 看看当前环境有什么
3. 选一个你能看懂名字和用途的先试

## 第一次可以这样试

第一次尝试时，可以按这个顺序：

1. 先输入 `/` 看当前环境提供什么
2. 选一个你看得懂用途的命令试一次
3. 观察它更像“切模式”还是“跑流程”
4. 如果是团队长期要复用的流程，再考虑沉淀成 Skill

这样更容易看出两者的分工：斜杠命令偏快捷入口，Skill 偏长期复用流程。

## 与 CLI 命令的区别

| | 聊天内 `/` | 终端 `codex …` |
|---|---|---|
| 上下文 | 当前会话与附加文件 | `--cd` / `-C` 指定目录 |
| 适合 | 交互探索 | 脚本、CI |

斜杠命令可以看成聊天里的快捷入口，先看当前环境实际提供什么，比死记命令名有用。

CLI 子命令见 [CLI 交互模式](/guide/cli/interactive-mode/) 与 [非交互模式](/guide/cli/non-interactive-mode/)。完整参数表见 [CLI 命令参考](/guide/reference/commands/)。

## 官方来源

- [Developer commands](https://learn.chatgpt.com/docs/developer-commands)
- [CLI reference](https://learn.chatgpt.com/docs/cli/reference)
- [Commands](https://learn.chatgpt.com/docs/reference/commands)
