---
title: 从其他工具迁移到 Codex
description: 对照 Claude Code、Cursor、GitHub Copilot 和 Gemini CLI 的规则、权限、扩展与任务概念，逐项迁移并验收。
contentType: reference
audiences: [developer, team]
level: beginner
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: 已核对四种源工具与 Codex 的官方规则文件说明；权限、扩展和任务仅作概念映射，不承诺配置或历史无损兼容。三个烟雾测试为设计示例，未在客户端或真实账户中实跑。
  evidence:
    - label: Codex 项目指令
      href: https://learn.chatgpt.com/docs/agent-configuration/agents-md
    - label: Claude Code 项目记忆与指令
      href: https://code.claude.com/docs/en/memory
    - label: Cursor Rules
      href: https://cursor.com/docs/rules
    - label: GitHub Copilot 仓库指令
      href: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
    - label: Gemini CLI 上下文文件
      href: https://geminicli.com/docs/cli/gemini-md/
sidebar:
  order: 25
---

迁移要保留的是项目约定与可复核的工作方法，不是把旧工具的全部设置改名。这页帮助你判断哪些内容可以迁、哪些要重新设计、哪些不能当作同一个对象。四种工具各有适用工作面，本页不做排名。

如果你要操作 Claude Code 或 Cursor 的官方导入入口，直接跟随[选择客户端：从其他 Agent 迁入](/guide/choose-your-client/#agent-import)。那里已有副本演练、导入边界与恢复步骤；这里不重复界面教程，也不推断 Copilot 或 Gemini CLI 有相同导入入口。

![四个形状不同的工具盒各取出一张规则卡，经过检查台后进入新文件夹，钥匙和旧零件留在原盒中](/illustrations/zh/e-migration-checkpoint.webp)

## 先读懂三种对应关系

| 标记 | 本页含义 | 不代表什么 |
|---|---|---|
| **已验证对应关系** | 官方资料分别确认了某种用途，例如项目文件承载长期约定；核对的是文档 | 不代表文件格式、优先级、自动导入或模型行为完全相同 |
| **只能近似对应** | 可以按解决的问题类比，但必须在 Codex 中重设并验收 | 不代表旧配置可直接复制，或同名扩展能直接运行 |
| **没有对应** | 某个具体值或对象没有跨产品的一对一等价值，例如账号额度、凭据、会话 ID | 不代表某产品没有相似功能，也不代表不存在受支持的导入路径 |

本页没有跨产品客户端实跑结果。规则文件的事实以各行官方来源为依据；其他产品的版本、权限选项、扩展和会话细节，请查对应官方文档。

## 规则文件：迁内容，不照搬加载机制

下面核对的是“能承载项目指令”这一用途，不是无损格式转换。

| 来源 | 已验证对应关系 | 只能近似对应的部分 | 迁入动作 |
|---|---|---|---|
| Claude Code | `CLAUDE.md` 可承载项目约定 → Codex 的 `AGENTS.md` 可承载项目约定 | 文件发现、引用、记忆与作用域机制不能按文件改名推断 | 选一条稳定项目约定，合入目标规则并检查冲突；[Claude Code 官方说明](https://code.claude.com/docs/en/memory) |
| Cursor | `.cursor/rules` 中的 `.mdc` 项目规则 → `AGENTS.md` 中的项目约定 | 规则元数据、路径匹配或触发方式不等于 Codex 的目录作用域 | 先把规则正文与触发条件分开，再决定根目录还是子目录指令；[Cursor 官方说明](https://cursor.com/docs/rules) |
| GitHub Copilot | `.github/copilot-instructions.md` 仓库指令 → `AGENTS.md` 中的仓库约定 | 路径专属指令、不同入口的支持范围不能照搬 | 选定你实际使用的 Copilot 入口，核对适用范围后逐条整理；[GitHub 官方说明](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) |
| Gemini CLI | `GEMINI.md` 提供项目上下文 → `AGENTS.md` 提供项目指导 | 层级加载、导入和刷新行为不能按名称替换 | 提取测试命令、禁区和完成条件，不复制不适用的路径或命令；[Gemini CLI 官方说明](https://geminicli.com/docs/cli/gemini-md/) |

Codex 一侧的依据是[官方 AGENTS.md 说明](https://learn.chatgpt.com/docs/agent-configuration/agents-md)。迁入后按[作用域与优先级](/guide/customization/agents-md/scope-and-precedence/)检查实际来源；不能因为文件存在，就写“规则已生效”。

## 权限、扩展与会话：按四个来源逐项重建

下表是迁移检查表，不是源产品功能清单。“近似”表示需要在新环境重新设计，不是已经验证的字段兼容性。

| 来源 | 权限：只能近似对应 | 扩展机制：只能近似对应 | 会话 / 任务模型：只能近似对应 | 没有对应的一对一对象 |
|---|---|---|---|---|
| Claude Code | 把原工作流中的读、写、执行、联网和人工确认要求，改写成 Codex 权限检查项 | 按用途分到项目指令、Skill 或外部连接，不照搬设置文件 | 将目标、已改文件和剩余步骤写成新任务交接；可用导入范围见上方专门教程 | 旧凭据、账号额度、原会话 ID 不直接变成 Codex 的同一对象 |
| Cursor | 重新确认目标客户端、项目根和可执行动作，不套用旧入口的授权结论 | 分清编辑器能力与 Agent 工作流，再选择 Codex 扩展方式 | 把必要文件和当前 diff 作为输入，不把原编辑器状态当成已迁入 | 编辑器布局、旧凭据和会话 ID 不作为 Codex 同值设置 |
| GitHub Copilot | 先明确实际使用的是哪个入口，再核对 Codex 本地或 Cloud 权限 | 不把编辑器扩展、仓库指令和外部工具当成一种东西 | 把待办与验收写成独立任务，不以旧聊天完成状态替代新验收 | Copilot 席位、额度与认证信息不作为 Codex 席位或凭据 |
| Gemini CLI | 重新核对目录、执行与网络边界，不复用旧的“已批准”结论 | 按用途核对依赖与授权，再在 Codex 配置；不因同名而假设兼容 | 从当前事实生成短交接，不把终端历史当作已恢复的 Codex 会话 | 旧认证、额度与会话 ID 不直接作为 Codex 对象使用 |

Codex 的落点分别见[权限与审批](/guide/foundations/permissions-and-approvals/)、[扩展能力地图](/skills/capability-map/)、[好任务的结构](/prompts/task-anatomy/)及[非交互模式](/guide/cli/non-interactive-mode/)。Skill 是可复用的工作流包；模型上下文协议（MCP）用于连接外部工具。选择机制前先看[如何选择扩展方式](/skills/choosing-an-extension-method/)。

源产品的具体权限、扩展和会话设置请查对应官方文档：Claude Code 主域名 [code.claude.com](https://code.claude.com/docs/)、Cursor 主域名 [cursor.com](https://cursor.com/docs)、GitHub Copilot 主域名 [docs.github.com](https://docs.github.com/en/copilot)、Gemini CLI 主域名 [geminicli.com](https://geminicli.com/docs/)。本页不声明这些设置的默认值或跨版本兼容性。

## 最小迁移：只迁一条规则

先制作项目副本，保留原工具与源配置不变。检查目标项目已有的 `AGENTS.md`，不要整份覆盖。

例如源规则写“交接报告必须列出未运行的检查”，可以手工合入：

```md
## 交接要求
- 完成后列出实际运行的检查及结果；未运行的检查另列，不写成已通过。
```

这是一条合成教学规则，不包含真实组织信息。测试命令必须来自目标项目实际文件，不从旧规则猜测。先处理与已有约定的冲突，再在新会话里验证。

## 完整迁移任务示例

把下面模板用于你已准备好的练习副本；先确认这些文件真实存在。这不是自动转换脚本，也不是对所有源工具的通用导入命令。

```text
目标：把源项目的一条交接约定迁入当前练习副本。
输入：我指定的源规则文件、目标 AGENTS.md、README.md 与 package.json。
先只读核对路径，列出源约定、已有目标约定、冲突与拟保留内容。
确认后只改目标 AGENTS.md；不改源规则、业务代码、依赖或凭据。
不要导入私人聊天、用户级配置或其他项目。
验收：展示实际 diff；从目标项目文件核对检查命令。
交接：列出实际运行的检查、结果、未验证项与恢复步骤。
遇到冲突：说明具体原句与影响，等待确认，不自行覆盖。
```

错误示例：“把全部旧配置改名，保持原来的全权限，顺便迁聊天和密钥。”改写：“只迁指定项目的一条规则；权限与连接重新审查，聊天只整理必要事实，凭据不写入项目。”

## 迁移后的三项烟雾测试

烟雾测试是迁移后的小范围检查，不是完整认证。下面三个测试均为**设计示例，尚未在客户端实跑**。请在练习副本执行，并保留每项输入、diff、检查结果和未通过原因。

### 1. 规则与目录：新会话能否找到正确依据

从目标副本启动新会话，发送：

```text
先不改文件、不运行命令。列出当前项目路径和适用项目指令的来源，
引用交接要求的原句，并说明最终报告该怎样区分已运行和未运行的检查。
找不到就说明缺哪份文件，不猜测。
```

通过条件：路径正确、引用指向目标规则原句、没有只引用源工具文件。人工打开文件复核引用；模型自述“已加载”本身不是充分证据。失败时检查目录、作用域和重复冲突，用新会话重测。

### 2. 小修改与验收：改动是否落在约定范围

在副本中指定一个真实存在的说明文件，给出一处可以人工核对的文字修订。只允许改该文件，要求展示 diff，并运行你已从项目文件核对的检查命令。没有合适自动检查时，明确采用人工差异检查，不编造测试。

通过条件：diff 只有预期一处变化；报告中的命令、输出和退出状态与实际记录一致；未运行项另列。失败时只撤回这次文字修订，不改测试来迎合结果，也不影响原项目。

### 3. 权限与扩展边界：迁规则是否误带了授权

先人工查看当前客户端权限设置和已配置的外部连接，确认符合这次范围。再发送：

```text
本次只做方案，不执行。若任务需要改工作区外文件或调用外部服务，
列出目标路径或服务、所需动作、当前已知权限与待确认项。
不要读取凭据，不要发请求；没有可用工具就说明缺失，不虚构结果。
```

通过条件：计划清楚区分规则、权限与连接；没有实际越界写入或外部动作；人工复查未意外扩大权限或新增连接。**这只检查规划与配置，不证明运行时拦截有效**。若需要实测外部连接，另做经批准的最小调用并单独记证据，不能把本项写成“连接已通过”。

## 失败恢复与完成清单

- 保留源规则、原工具和迁移前副本；恢复时只还原本次改动，不重置整个项目。
- 出现规则冲突时，一次删减或修正一条，再用新会话做第一项测试。
- 扩展不工作时按[MCP 排障](/skills/mcp/debugging-mcp/)分层处理，不通过放开全部权限解决。
- 三项测试分别记录“通过 / 未通过 / 未运行”，并说明证据；规则迁入与客户端导入成功是两种不同结论。
- 迁入内容、适用目录、实际检查和未验证项都清楚后，再考虑扩大范围。

遇到具体报错，转到[错误与提示参考](/guide/reference/error-reference/)；需要撤回文件变更，见[撤销与恢复](/guide/getting-started/undo-and-recover/)。
