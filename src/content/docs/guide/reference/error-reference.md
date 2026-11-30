---
title: 错误与提示参考
description: 用最小复现、判断依据和单变量修复分流常见失败，不维护未经证实的错误码表。
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: 已阅读站内排障专题，并实跑本机 codex --help、codex exec --help 和 codex --version（0.162.1）；未复现认证、网络、Cloud 或 MCP 事故，不把症状名称当固定错误原文。
  evidence:
    - label: CLI 排障
      href: /guide/cli/troubleshooting/
    - label: 非交互模式
      href: /guide/cli/non-interactive-mode/
    - label: MCP 排障
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 100
---

这页帮助你从失败记录中选出下一项检查。表内除明确标注的终端提示外，都是**症状分类，不是保证出现的错误原文**；不据此猜测固定退出码或服务端错误含义。

## 先保留一个最小复现

记录客户端、版本、系统、工作目录、输入、原样报错和预期结果。只保留能触发问题的最小任务；日志须去掉凭据和私人内容。

本机可以先运行不调用模型的帮助检查：

```sh
codex --version
codex --help
codex exec --help
```

本次编辑实际运行了这三条命令：版本输出为 `codex-cli 0.162.1`，两份帮助均显示用法，退出码均为 0。沙盒还输出了无法创建 PATH aliases 的警告；帮助成功不证明安装、登录或模型任务全部正常。下面的故障复现均为**建议的检查步骤，未在真实账户中触发事故**。

## 安装、目录、参数和配置

| 提示或症状 | 最小复现 / 检查输入 | 判断依据 | 修复与复查 |
|---|---|---|---|
| `command not found: codex` | 新开终端运行 `codex --help` | shell 尚未找到命令，不是模型任务失败 | 按[安装 CLI](/guide/getting-started/install-cli/)核对安装方式与 `PATH`，再运行同一帮助命令 |
| 帮助可用，但文件找不到或改错项目 | 在练习副本中核对当前目录与一个已知文件的相对路径 | 启动目录是否真的是目标项目；文件是否存在 | 进入正确目录；本机帮助确认 `-C` / `--cd <DIR>` 可指定工作根。见[CLI 排障](/guide/cli/troubleshooting/) |
| 参数不识别 | 比较原命令与 `codex --help`、`codex exec --help` | 参数属于哪个入口，本地版本是否列出它 | 只保留本机帮助列出的参数；不要从其他工具或版本照搬。见[非交互模式](/guide/cli/non-interactive-mode/) |
| 改配置后启动或加载异常 | 保留改前副本，只比较最近一项配置差异 | 文件层级、语法和当前版本支持项是否一致 | 回退本次单项更改，再按[配置基础](/guide/customization/configuration/config-basics/)逐项添加；不要删除整个配置目录 |

本机帮助确认的最小命令骨架如下；**这里只核对了参数，没有运行下面的模型任务**。在确认当前目录是练习副本后使用：

```sh
codex exec --cd . --sandbox read-only "读取 README.md，概括用途并引用原句；不要修改文件，不要联网。"
```

自然语言“不修改”是任务约束，`--sandbox read-only` 是执行限制；两者都不等于切断一切模型服务通信。联网边界见[沙盒与网络](/guide/foundations/sandbox-and-network/)。

## 认证、用量与权限

| 提示或症状 | 最小复现 / 检查输入 | 判断依据 | 修复与复查 |
|---|---|---|---|
| 登录或认证失败 | 按站内认证页检查 `codex login status`，记录脱敏提示 | 命令是否已安装；当前身份和目标入口是否匹配 | 按[登录与身份验证](/guide/getting-started/sign-in-and-authentication/)处理；不要把 token 放进日志 |
| 登录后仍无访问或出现用量限制 | 查看当前账户、工作区、计划和用量提示 | 是否属于访问或额度，而非安装问题 | 以账户页与管理员策略为准；见[账号与访问](/guide/getting-started/account-plans-and-access/)，不要连续重装 |
| 写入或工具调用被拒绝 | 在副本中保留被拒绝的那一步、目标路径和当前权限说明，不扩大测试范围 | 是文件边界、审批拒绝还是组织策略 | 收窄到允许路径或停止该动作；见[权限与审批](/guide/foundations/permissions-and-approvals/)和[CLI 审批与沙盒](/guide/cli/approvals-and-sandbox/) |
| 网络访问失败 | 记录失败动作需要的域名与所在阶段，不测试无关网站 | 文件可写不代表允许联网；还要区分本地、Cloud 与外部服务 | 查[沙盒与网络](/guide/foundations/sandbox-and-network/)或[Cloud 互联网访问](/guide/web-and-cloud/internet-access/)，不要直接关闭全部边界 |

`codex login status` 的依据是站内认证页，本次未执行它，也未读取凭据。服务返回的状态码应连同响应正文核对官方说明；本页不把一个数字断言成唯一原因。

## Cloud、扩展与任务结果

| 提示或症状 | 最小复现 / 检查输入 | 判断依据 | 修复与复查 |
|---|---|---|---|
| Cloud 无法访问仓库 | 选一个本应有权限的目标，记录仓库授权阶段的脱敏日志 | 仓库连接还是环境准备失败 | 按[连接 GitHub](/guide/web-and-cloud/connect-github/)核对授权，再看[Cloud 排障](/guide/web-and-cloud/troubleshooting/) |
| Cloud 缺变量或依赖 | 对照任务所需的变量名、设置阶段与日志，不打印变量值 | 名称、作用范围或环境准备是否不一致 | 按[Secrets 与变量](/guide/web-and-cloud/secrets-and-variables/)修正一项，重试同一任务 |
| 创建 PR 或推送失败 | 保留目标分支和原始拒绝提示，不反复推送 | 可能涉及仓库权限、分支保护或流程要求 | 按[创建 Pull Request](/guide/web-and-cloud/create-pull-requests/)核对，不改保护规则来消除报错 |
| MCP 不启动、工具缺失或超时 | 每次只保留一个待查服务器，记录命令路径、启动日志和连接阶段 | 分清配置、传输、鉴权与工具执行层 | 按[MCP 排障](/skills/mcp/debugging-mcp/)逐层验证；缺依赖与工具超时不是同一故障 |
| 上下文混乱或遗漏约束 | 用一份输入和一项明确目标重开任务 | 新任务是否仍失败，旧上下文是否包含冲突 | 做短交接，见[保持聚焦](/guide/context/keep-context-focused/)与[压缩](/guide/context/compaction/) |
| exec 非零退出，或回复称成功但结果不合格 | 保存命令、退出状态、日志和实际产物；用独立检查复核 | 区分进程失败与内容验收失败，不能只看最终回复 | 见[非交互模式](/guide/cli/non-interactive-mode/)与[验证与人工复核](/guide/foundations/verification-and-human-review/)，只修复被证据定位的一项 |

## 完整记录示例与错误改写

以下是合成的报告模板，不是本次真实事故日志：

```text
入口与版本：CLI，填写 codex --version 的实际输出
系统与目录：填写系统；当前目录为练习副本
最小输入：README.md；只概括用途，不写文件
命令：粘贴实际运行命令，去掉凭据
预期：引用 README.md 的原句
实际：粘贴原样错误、退出状态、发生阶段；没启动就写未启动
最近变化：仅修改了启动目录
复查：回到正确副本重试；记录结果，不写“应该通过”
```

错误示例：“看到权限失败，就换全权限模式，再改模型、重装、清配置。”改写：“保留报错，先确认被拒绝的目标和生效策略；只调整任务范围，重试同一个最小输入。”

## 修复后的验收与恢复

1. 用原来的最小输入和相同条件重试，核对预期结果，而不只是错误消失。
2. 记录唯一变化、命令、退出状态、产物和未验证项。未运行的检查写“未运行”。
3. 无效时恢复刚改的配置或练习副本，不覆盖用户原有工作；文件恢复见[撤销与恢复](/guide/getting-started/undo-and-recover/)。
4. 仍未定位时，带脱敏记录去[官方资源](/guide/reference/official-resources/)，或返回[按症状分流](/guide/reference/troubleshooting/)。
