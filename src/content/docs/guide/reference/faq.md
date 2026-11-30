---
title: 常见问题
description: 按安装、登录、执行、结果、权限、费用和隐私查找下一步，共 30 个短答。
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: 已交叉阅读站内安装、认证、账号、权限和验证专题；本页为问题导航，不声明固定价格或默认权限，未实测账户、安装及客户端界面。
  evidence:
    - label: 安装 CLI
      href: /guide/getting-started/install-cli/
    - label: 登录与身份验证
      href: /guide/getting-started/sign-in-and-authentication/
    - label: 账号、套餐与访问
      href: /guide/getting-started/account-plans-and-access/
    - label: 验证与人工复核
      href: /guide/foundations/verification-and-human-review/
sidebar:
  order: 20
---

这页帮你把零散问题送到对应的权威页，不替代完整操作说明。先找症状，再点短答中的链接；有完整报错时直接看[错误与提示参考](/guide/reference/error-reference/)。

![一束故障信号经过分流盘，分别进入工具箱、钥匙孔和放大镜，只有对应通道亮起](/illustrations/zh/e-faq-routing.webp)

## 装不上

**1. 第一次该装哪个客户端？**

按工作位置选：桌面管理任务、终端运行命令、编辑器内协作或云端仓库任务。见[选择客户端](/guide/choose-your-client/)，不必同时安装所有入口。

**2. 终端提示 `command not found: codex`，该重新登录吗？**

先检查安装与当前 shell 的 `PATH`；命令还找不到时，认证不是第一排查项。见[安装 CLI](/guide/getting-started/install-cli/)。

**3. 可以把网上一条安装命令用于所有系统吗？**

不要跨系统照搬。按系统和包管理方式选择官方安装入口，再检查版本。见[安装 CLI](/guide/getting-started/install-cli/)。

**4. IDE 扩展打不开，和 CLI 安装失败是一回事吗？**

先按实际入口排查编辑器、扩展和登录状态，不用重装所有客户端。见[IDE 排障](/guide/ide/troubleshooting/)；桌面问题见[桌面排障](/guide/desktop-app/troubleshooting/)。

## 登不上

**5. ChatGPT 登录和 API key 登录可以混着理解吗？**

两者的计费与管理边界不同。先确认当前身份和入口，再核对账户页。见[登录与身份验证](/guide/getting-started/sign-in-and-authentication/)。

**6. 有账号为什么还进不了目标功能？**

登录不等于拥有全部访问权限；继续检查计划、工作区、席位、角色和管理员策略。见[账号、套餐与访问](/guide/getting-started/account-plans-and-access/)。

**7. 登录成功却像用了另一个账号，先看哪里？**

先核对活动账号、工作区或 API organization，不把同一邮箱下的个人空间与团队空间混为一谈。见[登录与身份验证](/guide/getting-started/sign-in-and-authentication/)。

**8. 本地 API key 能用，Cloud 却用不了，是故障吗？**

不一定。本站认证页说明 Cloud 要求 ChatGPT 登录，还需核对计划和工作区权限；当前要求以官方文档为准。见[账号与访问](/guide/getting-started/account-plans-and-access/)。

## 跑不动

**9. 能启动，但总说找不到文件，先改提示词吗？**

先确认实际工作目录、相对路径和输入文件是否存在，不让 Agent 猜测缺失内容。见[CLI 排障](/guide/cli/troubleshooting/)。

**10. 长任务越聊越慢、忘记前面的条件怎么办？**

把目标、已确认结论和剩余步骤整理成短交接，缩小下一轮输入。见[保持上下文聚焦](/guide/context/keep-context-focused/)和[压缩上下文](/guide/context/compaction/)。

**11. Cloud 任务卡在准备环境，去哪里查？**

先看环境准备阶段的日志，区分依赖、仓库访问与执行阶段问题。见[Cloud 排障](/guide/web-and-cloud/troubleshooting/)，不要直接把它判成模型失败。

**12. 模型选项不可用，要换客户端吗？**

先核对当前账号访问、入口和模型说明，不凭名称猜支持情况。见[模型选择](/guide/reference/model-selection/)；可用项以官方文档和账户页为准。

**13. 能否把交互任务直接放进 CI？**

先把输入、允许范围、输出和失败条件写完整，再设计无人值守权限。见[非交互模式](/guide/cli/non-interactive-mode/)，不要原样塞入整段聊天。

## 结果不对

**14. Codex 说“完成”，就代表测试通过吗？**

不代表。要看实际命令、退出状态、输出和 diff；没跑的检查应单列。见[验证与人工复核](/guide/foundations/verification-and-human-review/)。

**15. 改了不该改的文件，怎样恢复？**

先停止扩大修改范围，保留 diff，分清原有工作与本次变更，再定向撤回。见[撤销与恢复](/guide/getting-started/undo-and-recover/)，不要直接清空整个工作区。

**16. 提示词太宽泛，有最小改写方式吗？**

把“帮我修好”改成“读取指定文件，只改指定范围，按指定命令验收，并报告未验证项”。见[好任务的结构](/prompts/task-anatomy/)和[提示词排错](/prompts/prompt-debugging/)。

**17. `AGENTS.md` 没生效，重复粘贴全文有用吗？**

先检查启动目录、适用文件、覆盖规则和冲突；改指令后用新会话验证来源。见[作用域与优先级](/guide/customization/agents-md/scope-and-precedence/)。

**18. 从别的工具搬来规则，结果为什么变了？**

规则内容可迁，加载方式、权限和会话状态不应默认等价。见[从其他工具迁移](/guide/reference/migrate-from-other-tools/)；先迁一条规则并做烟雾测试。

## 权限卡住

**19. 审批和沙盒是一回事吗？**

不是。审批决定何时询问，沙盒约束执行边界；还要看环境和组织策略。见[权限与审批](/guide/foundations/permissions-and-approvals/)及[沙盒与网络](/guide/foundations/sandbox-and-network/)。

**20. 写了“允许所有操作”，就不会再被拦吗？**

项目指令不能替代实际权限配置，也不能解除托管限制。见[什么是 AGENTS.md](/guide/customization/agents-md/what-is-agents-md/)。

**21. 文件可写但网络被拒绝，是否异常？**

文件访问与网络访问是不同边界。先确认哪一步需要联网及目标域名。见[沙盒与网络](/guide/foundations/sandbox-and-network/)，Cloud 另看[互联网访问](/guide/web-and-cloud/internet-access/)。

**22. MCP 工具不出现，是不是给全权限就能解决？**

先分配置、启动、认证和工具调用四层排查。模型上下文协议（MCP）连接还受外部服务权限影响。见[MCP 排障](/skills/mcp/debugging-mcp/)。

## 用量与费用

**23. ChatGPT 订阅是否等于 API 额度？**

不要把两种账单当成同一个额度池；先确认本次登录和计费方式，具体权益以账户页为准。见[账号、套餐与访问](/guide/getting-started/account-plans-and-access/)。

**24. 现在每月多少钱、能用多少次？**

本页不固化价格和额度；查[套餐选择与价格来源](/chatgpt-pricing/)并核对[官方实时价格页](https://learn.chatgpt.com/docs/pricing)及自己的账户页。

**25. 出现用量限制后，重装有帮助吗？**

先核对当前身份、用量和限额窗口，不把额度问题按安装故障处理。见[账号与访问](/guide/getting-started/account-plans-and-access/)，恢复时间以账户提示为准。

**26. 怎样减少无效消耗？**

缩小任务、先确认输入和验收条件，再按任务选择模型；不承诺固定节省比例。见[用量、时间与模型选择](/guide/quality/usage-time-and-model-choice/)。

## 数据与隐私

**27. 本机运行是不是代表所有数据都留在本机？**

不能用运行位置推导完整数据流；还要核对模型服务、联网和外部工具。见[沙盒与网络](/guide/foundations/sandbox-and-network/)与[团队安全](/guide/team-enterprise/security/)。

**28. 可以把登录文件或 API key 贴到工单吗？**

不要提交或粘贴凭据。日志先脱敏，保留错误和阶段即可。见[登录与身份验证中的凭据安全](/guide/getting-started/sign-in-and-authentication/)。

**29. 项目数据是否用于训练、保留多久？**

不要由客户端名称推断；按登录方式、账户的数据设置和组织策略核对，以官方文档与账户页为准。见[官方认证与数据策略入口](https://learn.chatgpt.com/docs/auth)和[团队可接受使用政策](/guide/team-enterprise/governance/acceptable-use/)。

**30. 接入插件或 MCP 后，还要检查数据去向吗？**

要。逐项检查连接来源、授权范围和外部动作，不能把已安装当成已审查。见[Plugin 与 MCP 风险](/guide/team-enterprise/security/plugin-and-mcp-risk/)。

## 仍未解决时怎样提问

最小示例：“CLI 能显示帮助，但找不到输入文件。当前目录是练习副本，输入相对路径是 `starter/input.md`。”完整记录再补客户端版本、系统、脱敏后的命令与日志、预期和实际结果、已尝试的一项改变。

错误示例：“全都坏了，重装一遍。”改写：“保留当前配置，先判断失败发生在安装、认证还是执行；每次只改一个变量，检查结果后再继续。”

验证时按专题页检查实际结果，不以回复语气判断。失败后保留原始证据、撤回无效尝试，再回到[故障排查索引](/guide/reference/troubleshooting/)选择下一条路线。
