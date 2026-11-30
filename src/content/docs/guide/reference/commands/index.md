---
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: 核对 codex queue 是向已有会话排入文本；同时对照本机 CLI 0.162.1 的子命令帮助，未发送消息。
  evidence:
    - label: OpenAI CLI 命令参考
      href: https://learn.chatgpt.com/docs/developer-commands?surface=cli
legacyVerification:
  status: "verified"
  products: "CLI"
  basis: "已对照当前官方 Developer commands 的成熟度表，仅列 Stable 入口，并核实 `--cd` / `-C`、沙箱和审批参数；实验性与弃用命令不进入基础速查。"
  checkedAt: "2026-11-19"
title: CLI 命令参考
description: Codex CLI 常用子命令与参数速查——学习向索引，非替代官方手册。
sidebar:
  order: 50
---

命令参考页主要用来判断入口，不用一上来就背参数：

> **我现在该用交互入口，还是用单次命令入口？**

本页汇总 **Codex CLI** 当前 Stable 入口，方便搜索与对照。执行前仍应运行 `codex --help` 及子命令 `--help`，完整成熟度和参数以 [Developer commands](https://learn.chatgpt.com/docs/developer-commands) 为准。

## 什么时候用

命令参考页常见用途有这些：

- 我现在应该直接进交互，还是跑一次性命令
- 这个任务偏聊天式操作，还是脚本式执行
- 我知道大概要用 CLI，但不知道该看哪种入口

## 入口选择

- 边看边聊边修：用 `codex`
- 一次交任务、跑完就拿结果：看 `codex exec`

对刚开始用 CLI 的人来说，这一步基本已经能解决大部分入口选择问题。

## Stable 命令总览

| 入口 | 用途 | 详解 |
|---|---|---|
| `codex` | 交互式 TUI 会话 | [交互模式](/guide/cli/interactive-mode/) |
| `codex exec` / `codex e` | 非交互单次/管道任务 | [非交互模式](/guide/cli/non-interactive-mode/) |
| `codex doctor` | 生成安装、配置、认证、运行时、Git 与终端诊断报告 | [CLI 排障](/guide/cli/troubleshooting/) |
| `codex login` / `codex logout` | 管理认证 | [登录与认证](/guide/getting-started/sign-in-and-authentication/) |
| `codex resume` / `codex fork` | 继续或分叉已保存会话 | [交接与恢复](/guide/agent-work/handoff-and-resume/) |
| `codex mcp` | 管理 MCP 服务器 | [连接 MCP](/skills/mcp/connect-an-mcp-server/) |
| `codex plugin` | 安装、列出和移除 Plugin | [Plugins](/skills/plugins/) |
| `codex agents` | 查看和管理 Agent | 运行 `codex agents --help` |
| `codex app` | 打开桌面 App 相关入口 | 运行 `codex app --help` |
| `codex apply` | 应用 Codex 生成的 diff | 运行 `codex apply --help` |
| `codex archive` / `codex unarchive` | 归档或恢复会话 | 运行对应 `--help` |
| `codex completion` | 生成 shell 补全脚本 | 运行 `codex completion --help` |
| `codex delete` | 删除已保存会话 | 先运行 `codex delete --help` 并核对目标 |
| `codex features` | 查看功能开关 | 运行 `codex features --help` |
| `codex plugin marketplace` | 管理 Plugin marketplace | 运行 `codex plugin marketplace --help` |
| `codex queue` | 向已有会话排入一条文本消息（会话 UUID 或确切名称），不是查询队列 | 只看参数请运行 `codex queue --help`；见[官方说明](https://learn.chatgpt.com/docs/developer-commands?surface=cli#codex-queue) |
| `codex review` | 启动代码审查 | 运行 `codex review --help` |
| `codex sandbox` | 在指定沙箱策略下运行命令 | 运行 `codex sandbox --help` |
| `codex update` | 检查或执行客户端更新 | 运行 `codex update --help` |

:::caution[成熟度不同]
官方参考还包含 Experimental、Beta 和 Deprecated 命令。本页不把它们混进基础速查；需要时先在官方表中确认成熟度与风险。
:::

## 常见误会

### 1. 参考页里的命令不用全记住

更实际的是先知道“哪一类入口适合当前任务”，剩下的再去现场查 `--help`。

### 2. `codex exec` 不只是 `codex` 的高级版本

它更偏向无人值守、脚本、CI，不是单纯“更强”的交互入口。

### 3. 看到参数，不代表马上就要调它

很多参数和当前版本、当前环境、当前安全策略都有关系，先理解意图，再决定要不要动。

### 4. 命令参考页不等于操作教程

它是：

- 一个入口地图
- 一个参数索引
- 一个“先去看哪页更详细”的中转站

## 交互模式（概念）

```bash
# 在仓库根启动交互会话（示意）
codex

# 常见会话内操作（以 TUI 为准）
# - 输入任务描述
# - / 斜杠命令 → 见 slash-commands 页
# - 审批 shell / 写文件请求
```

斜杠命令：[斜杠命令速查](/guide/reference/slash-commands/)

## 入口判断

刚开始用 CLI 时，可以按这个顺序看：

1. 先跑 `codex --help`
2. 再决定是进入交互还是看 `exec`
3. 真要用某个子命令时，再看它自己的 `--help`

这样不容易一开始就陷在整张参数表里。

## 快速上手

现在就要上手的话，可以这样：

1. 先跑 `codex --help`
2. 要边聊边做，就直接进 `codex`
3. 要给 CI 或脚本用，再去研究 `codex exec`

这样比一开始就钻参数细节轻松一些。

## 非交互 exec（概念）

```bash
# 指定工作目录与单次 prompt（示意）
codex exec --cd /path/to/repo "你的完整任务说明"

# 当前常用参数
# --cd, -C       工作目录
# --model        固定模型
# --sandbox      沙盒策略
# --ask-for-approval, -a  审批策略
# stdin 管道     从文件或上游命令读 prompt
```

安全：[人工审批模式](/cases/workflows/human-approval-patterns/)

## 配置与认证（概念）

| 操作 | 说明 |
|---|---|
| 登录 | 与 [登录与认证](/guide/getting-started/sign-in-and-authentication/) 一致 |
| 配置文件 | 用户级 / 项目级，见 [配置参考](/guide/reference/configuration-reference/) |
| MCP | [连接 MCP](/skills/mcp/connect-an-mcp-server/) |

## 退出码与自动化

非交互模式一般用**退出码**表示成功/失败，供 CI 使用：

- `0`：任务按约定完成
- 非 `0`：失败或需人工介入——查日志 artifact

CLI 命令页主要用于分辨入口和查意图，不用靠死记参数上手。

不要在 CI 中忽略 stderr；保留日志便于 [诊断优先](/cases/workflows/diagnose-before-fixing/)。

## 与聊天斜杠命令的区别

| | `codex` 终端 | 会话内 `/` |
|---|---|---|
| 文档 | 本页 + 产品手册 | [slash-commands](/guide/reference/slash-commands/) |
| 适合 | 脚本、CI | 交互探索 |

## 排障

| 现象 | 指向 |
|---|---|
| 命令不存在 | [安装 CLI](/guide/getting-started/install-cli/) |
| 配置不生效 | [CLI 配置](/guide/cli/configuration/) |
| 审批卡住 CI | 收紧 prompt + 只读沙盒 |

[CLI 排障](/guide/cli/troubleshooting/)
