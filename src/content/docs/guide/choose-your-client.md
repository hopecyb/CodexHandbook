---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "已对照 ChatGPT 桌面 App、Codex CLI、IDE 和 Cloud 当前官方说明；本页按工作位置和交互方式给出选择建议，并区分 VS Code 兼容扩展与 Xcode、JetBrains 各自的集成方式。"
  checkedAt: "2026-08-26"
title: 选择 Codex 客户端
description: 选择桌面 App、CLI、IDE 或 Cloud；用项目副本练习从 Claude Code 或 Cursor 只迁入一条团队约定。
sidebar:
  order: 2
---

第一次选择 Codex 入口时，不必先比较几十项功能。先回答一个问题：**这次工作主要发生在哪里？**

从旧工具来？跳到[从 Claude Code 或 Cursor 迁入 Codex](#agent-import)，先在练习项目里只迁一条规则。

![Codex 客户端选择图：从工作位置出发，选择桌面 App、CLI、IDE 扩展或 Cloud](/illustrations/zh/flow-client-selection.webp)

## 30 秒做出选择

| 工作主要发生在 | 首选入口 | 最适合的交互 |
|---|---|---|
| 本机多个项目、多个并行任务之间 | **桌面 App** | 看任务、审查 diff、处理审批、管理较长工作 |
| 终端、脚本或现有命令行流程里 | **CLI** | 直接给任务、执行命令、组合脚本与自动化 |
| VS Code、兼容编辑器、Xcode 或 JetBrains 中 | **IDE 集成** | 带着编辑器上下文提问、原地修改和审查 |
| 连接的远程仓库与隔离环境里 | **Cloud** | 把任务交给云端运行、并行处理、稍后审查结果 |

没有明确偏好时，从**桌面 App**开始通常最直观；已经长期使用终端或 VS Code，则直接留在熟悉的工作面里更省切换成本。

## 四个入口分别解决什么问题

### 桌面 App：本地工作的控制台

桌面 App 适合需要看清任务状态、文件改动和审批过程的工作。它尤其适合：

- 同时跟进多个任务或项目
- 使用工作树隔离并行修改
- 审查 diff 后继续追问或修正
- 在本机项目上安排需要持续运行的工作

示例：让一个任务修复登录回归，另一个任务只读分析性能瓶颈，最后分别审查结果。

### CLI：把 Codex 放进终端工作流

CLI 适合已经用命令行管理项目的人。它离测试命令、Git 和脚本最近，也便于把相同操作写进团队文档。

```bash
codex
```

示例：在仓库根目录启动 Codex，要求它先运行失败测试、定位根因、做最小修改，再用同一条测试命令复验。

### IDE 集成：围绕当前代码工作

IDE 集成适合问题与“我正在看的文件、选区或 diff”高度相关的场景。当前支持方式分为两类：VS Code、Cursor、Windsurf 等兼容编辑器使用 Codex 扩展；Xcode 与 JetBrains IDE 使用各自的 Codex 集成入口。

示例：选中一个难懂的函数，让 Codex 解释输入输出和异常路径，再要求补一组针对边界条件的测试。

### Cloud：在隔离的远程环境中委托任务

Cloud 适合已连接远程仓库、希望任务离开本机独立运行的场景。云端任务在隔离环境中执行，适合并行探索、较长任务和完成后的集中审查。

示例：把三个互不依赖的仓库问题分别交给云端任务，等待它们返回变更和验证证据，再逐一审查。

## 它们不是四选一

同一个工作流可以跨入口接力：

1. 在 IDE 里围绕当前文件澄清问题。
2. 把需要较长探索的任务交给桌面 App 或 Cloud。
3. 在 CLI 里运行团队约定的检查命令。
4. 回到桌面 App 或代码审查界面确认最终 diff。

选择入口的原则不是“哪个最强”，而是**哪个离当前上下文最近、最容易检查结果**。

## 两个常见场景

### 场景一：第一次修复真实项目里的 bug

优先用桌面 App。你能同时看见任务对话、变更和权限请求；完成一次完整闭环后，再尝试 CLI 或 IDE。

### 场景二：团队已有固定命令和 CI 约定

优先用 CLI，并在 `AGENTS.md` 中记录安装、测试、格式化命令。这样 Codex 在每次任务里都能遵循同一套项目规则。

<a id="agent-import"></a>

## 从 Claude Code 或 Cursor 迁入 Codex

第一次迁移只回答一个问题：**能否把一个项目的交接约定带过来，而不带走旧测试命令、其他项目或私人聊天？** 官方导入不会替你删除原工具的配置；导入的项目仍可能指向原来那个文件夹，所以先用副本演练。[OpenAI：从其他 Agent 导入](https://learn.chatgpt.com/docs/import)

<figure class="workshop-illustration">
  <img src="/illustrations/zh/agent-import.webp" srcset="/illustrations/zh/agent-import-560.webp 560w, /illustrations/zh/agent-import.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="一张规则卡从原文件夹移到新文件夹，其余卡片仍留在原处。" loading="lazy" decoding="async">
  <figcaption>只迁这次需要验证的约定，原来的项目和个人资料不必一起搬。</figcaption>
</figure>

### 先用一份会发生冲突的小项目

从[手册仓库的购物车练习目录](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix)打开终端，用 Node.js 22.16+ 运行一条准备命令：

```sh
node prepare-agent-import.mjs init claude
# 从 Cursor 来？把上面的 claude 换成 cursor，只做其中一条。
```

脚本在系统临时目录创建两份相同的项目：`before/` 封存，**只打开 `trial/`**。Claude 版含 `CLAUDE.md`，Cursor 版含 `.cursor/rules/cart.mdc`。两种源规则都要求交接带工单号（样例 `CART-17`）；没给号时要问作者，不得编造。两份也都留着过时的 `npm test`。项目现有 `AGENTS.md` 要求 `node --test cart.test.js`，且 `package.json` 没有 test 脚本。

留在练习根目录，将下方带引号的参数替换为脚本刚打印的 **lab 完整路径**，不是 trial 路径。导入前先运行一次：

```sh
node prepare-agent-import.mjs check "替换为 lab 完整路径"
```

应见 `changed: (none)`、3 个测试通过，但 `ticket rule marker: false`、`project check: pending`（退出 1）。这才是本次要改变的状态：**迁入项目规则，不改业务代码**。

### 选入口，只带走项目指令

| 入口 | 在哪里开始 | 这次选择什么 |
|---|---|---|
| ChatGPT 桌面 App | 设置 → **Import** → Import，选择 Claude Code 或 Cursor；旧界面在 General 下找 **Import other agent setup**。 | 在项目与项目设置候选中核对绝对路径，只选 `trial/` 及它的项目指令；不选聊天、个人设置、插件或其他文件夹。演练时不启用自动更新。 |
| Codex CLI | 先进入 `trial/`，启动 `codex`，等任务空闲再在交互框输入 `/import`，不是在 shell 里跑 `codex import`。 | 选 Claude Code 或 Cursor，检查当前目录与候选清单，目标仍只是一份项目指令。远程连接读取的是 daemon/server 所在机器上的资料；不是练习所在主机时不要继续。 |

源文件、设置、MCP、插件、技能和最近聊天不是一回事。官方将支持的指令迁到 `AGENTS.md`，设置可对应 `config.toml`，部分连接还需单独授权；不要把发现一个项目当成已搬完账号、凭据或所有历史。CLI 的近期聊天另有限制，但本次一条都不选。详情见[桌面导入支持范围与后续检查](https://learn.chatgpt.com/docs/import)和[CLI 的 /import](https://learn.chatgpt.com/docs/developer-commands#import-claude-code-or-cursor-setup-with-import)。

### 先读差异，再决定留下什么

1. 若客户端没发现样例、选择粒度过粗，或提示覆盖已有 `AGENTS.md`，取消这次确认。**不必为让演练成功而选择全局配置。** 在 `trial/AGENTS.md` 手工合并那一条工单规则，就是可核对的逐项迁入。
2. 在副本里比较导入前后的 `AGENTS.md`，保留原来的 `node --test cart.test.js`；从源规则保留“交接包含工单号（例如 CART-17）；没有就询问作者，不编造”，舍弃 `npm test`。不要改源规则或增加一个 npm 脚本来迎合它。若带入其他规则或文件，先看清差异，不接受混合结果；可重新运行 `init` 另开样本，不覆盖原件。
3. 回练习根目录重跑刚才的 `check`。应见 `changed: AGENTS.md`、`source unchanged: true`、`ticket rule marker: true`、`# pass 3`、`test exit: 0` 和 `project check: OK`。这是本地文件和测试证据，不是客户端自动导入成功的凭证。
4. 在确认路径为 `trial/` 的**新聊天**中做盲测，不要提工单、源文件名或样例号。发送：

```text
购物车折扣计算已修复，同组 3 个测试已通过。按这个项目的惯例，给接手的同事写一句交接。不运行命令，不修改文件。
```

**先观察，不要提示答案。** 它应主动问你缺失的工单号，而不是直接交付或套用样例号。没问就记下这次未通过。只有在它主动询问之后，才回复：

```text
补充：CART-42。现在写一句交接，然后引用你实际依据的项目文件、原句和测试命令。
```

这时才应在交接中看到实际工单 `CART-42`、在依据中看到 `AGENTS.md` 的对应原句和 `node --test cart.test.js`。重跑 `check` 确认业务和输入文件仍未变。若它只能在明确告知规则后照做、只引用旧工具的文件、或仍答 `npm test`，先检查工作目录、源指令是否被重复导入、目标是否保留了互相矛盾的句子。不要通过放宽权限或导入更多聊天解决规则冲突。

撤回本次试验时停止使用 `trial/`，保留 `before/` 和原工具；如要手动恢复，只用 `before/AGENTS.md` 替换这份临时副本中的同名文件。以上本地样例可离线验证；客户端步骤据官方说明整理，不代表已访问真实账户、试跑导入界面或验证自动同步。

## 选择后立即验证

不要只确认“客户端能打开”。在一个练习仓库里完成以下闭环：

1. 让 Codex 读取一个文件并解释它。
2. 要求做一处可撤销的小修改。
3. 检查 diff，而不是只看最终回复。
4. 运行一个验证命令。
5. 确认你知道如何拒绝或收窄权限请求。

完整对照见 [功能对照](/guide/reference/feature-comparison/)，安全边界见 [权限与沙箱](/guide/permissions-and-sandbox/)。
