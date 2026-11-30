---
title: 故障排查索引
description: 按症状、失败阶段与可观察证据选择排障路线。
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: 已交叉阅读站内 CLI、认证、权限、Cloud 与 MCP 排障页；此页为症状导航，不声明已复现账户或客户端故障。
  evidence:
    - label: CLI 排障
      href: /guide/cli/troubleshooting/
    - label: 登录与身份验证
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Cloud 排障
      href: /guide/web-and-cloud/troubleshooting/
    - label: MCP 排障
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 110
---

遇到问题但不知道该去 App、CLI、IDE 还是 Cloud 排查时，用这张表选下一页。先找**最早失败的阶段**：安装、登录、启动、执行还是验收；不要同时重装、改配置和换模型。

## 症状 → 去哪页

| 症状 | 先确认的证据 | 去哪页 | 暂时不要做 |
|---|---|---|---|
| 装不上，或找不到命令 | 使用的客户端、系统、安装方式；CLI 能否显示帮助 | [安装 CLI](/guide/getting-started/install-cli/) · [桌面排障](/guide/desktop-app/troubleshooting/) · [IDE 排障](/guide/ide/troubleshooting/) | 对所有客户端一起重装 |
| 登不上或认证失败 | 当前身份、工作区、脱敏错误和发生阶段 | [登录与身份验证](/guide/getting-started/sign-in-and-authentication/) | 粘贴登录文件或密钥 |
| 已登录，但模型或功能不可用 | 账户访问、计划、角色、用量与管理员策略 | [账号与访问](/guide/getting-started/account-plans-and-access/) · [模型选择](/guide/reference/model-selection/) | 把访问限制当安装失败 |
| CLI 启动或配置异常 | 版本、帮助输出、最近单项配置变更 | [CLI 排障](/guide/cli/troubleshooting/) · [配置基础](/guide/customization/configuration/config-basics/) | 删除全部配置 |
| 找不到文件、改错目录 | 实际工作目录与输入相对路径 | [CLI 排障](/guide/cli/troubleshooting/) | 让 Agent 重建缺失输入 |
| 文件写入或工具操作被拒绝 | 被拒绝的目标、动作和权限设置 | [权限与审批](/guide/foundations/permissions-and-approvals/) · [CLI 审批与沙盒](/guide/cli/approvals-and-sandbox/) | 为消除提示而放开全部权限 |
| 能读写但网络失败 | 需要连接的域名、运行位置与失败阶段 | [沙盒与网络](/guide/foundations/sandbox-and-network/) · [Cloud 互联网访问](/guide/web-and-cloud/internet-access/) | 用文件权限推断联网权限 |
| Cloud 克隆或环境准备失败 | 仓库授权与准备阶段日志 | [连接 GitHub](/guide/web-and-cloud/connect-github/) · [Cloud 排障](/guide/web-and-cloud/troubleshooting/) | 直接改业务代码 |
| Cloud 缺变量或 PR 失败 | 变量名与范围、目标分支和原始提示 | [Secrets 与变量](/guide/web-and-cloud/secrets-and-variables/) · [创建 PR](/guide/web-and-cloud/create-pull-requests/) | 打印 secret 或取消分支保护 |
| MCP 不启动、工具不出现或超时 | 配置、启动、鉴权与调用分别在哪层失败 | [MCP 排障](/skills/mcp/debugging-mcp/) | 同时更新所有服务器 |
| 长任务忘约束、上下文混乱 | 当前目标、必要文件、冲突或重复指令 | [保持聚焦](/guide/context/keep-context-focused/) · [压缩上下文](/guide/context/compaction/) | 继续堆入整段旧聊天 |
| 跑完但结果不对，或 exec 失败 | 实际 diff、退出状态、产物与独立检查 | [检查结果](/guide/getting-started/review-the-result/) · [非交互模式](/guide/cli/non-interactive-mode/) · [提示词排错](/prompts/prompt-debugging/) | 仅凭“完成”接受结果 |
| 改坏文件或越界修改 | 变更前状态、原有工作与本次 diff | [撤销与恢复](/guide/getting-started/undo-and-recover/) | 重置整个工作区 |
| 迁移后规则失效或权限变了 | 源规则、目标规则、作用域与迁移差异 | [从其他工具迁移](/guide/reference/migrate-from-other-tools/) | 假设改名就完全兼容 |
| 不知道选什么入口或怎么计费 | 工作位置、登录与计费方式 | [选择客户端](/guide/choose-your-client/) · [常见问题](/guide/reference/faq/) | 把工具选择当成故障修复 |

## 从最小记录到单变量复查

最小示例：“CLI 能显示帮助；从练习副本读取 `README.md` 时提示找不到文件。”先核对目录，而不是立刻重新登录。

完整记录可以复制这个模板，先去掉私人信息：

```text
客户端与版本：
系统与工作目录：
输入文件及允许修改范围：
实际命令或最短操作：
预期结果：
实际结果、退出状态与脱敏日志：
最早失败阶段：
本轮只改变的一项：
复查结果与未验证项：
```

错误示例：“它不工作，已经换了模型、网络和配置。”改写：“保留原始报错；固定模型、输入和网络，只修正启动目录后重试。”

验证时比较同一个最小输入的前后结果。无效时撤回本轮单项更改，保留证据；不要覆盖原有工作。具体操作见[错误与提示参考](/guide/reference/error-reference/)，简短问答见[FAQ](/guide/reference/faq/)。

## 带日志跟做

[五种失败恢复实录](/guide/reference/troubleshooting/failure-recovery-lab/)提供可下载输入和真实命令日志，练习来源误改、引用编号、建议输入绑定、目录范围与状态损坏。每例都有单变量修正和恢复记录；这些是本地设计演练，不是客户端登录或网络事故。

## 仍未定位时

带着上面的脱敏记录查[官方资源](/guide/reference/official-resources/)。不要把未知原因写成已经确认的产品缺陷，也不要把未执行的恢复步骤写成成功记录。
