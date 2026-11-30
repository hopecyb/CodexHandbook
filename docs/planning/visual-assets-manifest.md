# 视觉资产清单

本清单记录教学图示的用途、接入位置和可编辑来源。状态为 `planned` 的资产不得在正文中引用。

| 资产 | 类型 | 对应页面 | 教学目的 | 源文件 | 状态 |
|---|---|---|---|---|---|
| `codex-capability-ladder-zh-cn.svg` | 能力演进图 | `/skills/` | 从一次任务到复用资产；2026-10 修正节点文字重叠与多语言溢出 | 同名 SVG | integrated |
| `ai-application-roadmap-zh-cn.svg` | 时间线 | `/ai-roadmap/` | 按时间倒序总览代表事件；2026-10 日期与事件表对齐，接入多语言生成 | 同名 SVG，标签见 `scripts/i18n/diagram-labels.*.json` | integrated |
| `codex-work-system-architecture-zh-cn.svg` | 系统架构图 | `/skills/capability-map/` | 区分规则、流程、工具、触发和分发层 | `docs/visual-sources/codex-work-system-architecture.html` | integrated |
| `extension-selection-map-zh-cn.svg` | 决策图 | `/skills/choosing-an-extension-method/` | 根据需求选择提示词、AGENTS.md、Skill、MCP、Hook、Plugin 或 Scheduled task | 同名 SVG | integrated |
| `task-execution-loop-zh-cn.svg` | 流程图 | `/prompts/task-anatomy/` | 解释任务说明如何经过执行与验证形成反馈闭环 | 同名 SVG | integrated |
| `verified-bug-fix-workflow-zh-cn.svg` | 工作流图 | `/cases/use-cases/software-development/fix-a-bug-with-verification/` | 解释红灯、最小修复、绿灯和回归审查 | 同名 SVG | integrated |
| `hook-lifecycle-events-zh-cn.svg` | 生命周期图 | `/skills/hooks/hooks-overview/`、`/skills/hooks/hook-event-types/` | 区分会话、工具调用、压缩、子 Agent 和停止事件 | 同名 SVG | integrated |
| `scheduled-task-safety-loop-zh-cn.svg` | 运行闭环图 | `/skills/automations/scheduled-tasks/` | 解释手动验证、运行上下文、默认沙箱、Scheduled 收件箱和人工复核 | 同名 SVG | integrated |
| `codex-client-selection-zh-cn.svg` | 选择图 | `/guide/choose-your-client/` | 按工作位置与交互方式选择 App、CLI、IDE 或 Cloud | 同名 SVG | integrated |
| `sandbox-approval-flow-zh-cn.svg` | 流程图 | `/guide/permissions-and-sandbox/` | 解释沙箱内执行、越界审批、拒绝后的收窄与最终验证 | 同名 SVG | integrated |
| `subagent-orchestration-zh-cn.svg` | 架构图 | `/guide/agent-work/subagents/` | 解释上下文隔离、权限继承、共享工作区、证据汇总与最终验收 | 同名 SVG | integrated |

## 概念插画（2026-10）

不含文字的 AI 生成插画，所有语言共用同一张图，替代文字按语言分别撰写。生成工具为 `codex-img`，提示词与统一画风记录在 [illustrations-prompts.json](illustrations-prompts.json)，原始 PNG 存于本地 `temp/illustrations-src/`（不入库），站点使用 1600px 宽的 WebP。

| 资产 | 对应页面 | 教学目的 |
|---|---|---|
| `illustrations/what-is-codex.webp` | `/guide/start-here/what-is-codex/` | 把任务交给会用工具的 Agent |
| `illustrations/agent-basics.webp` | `/guide/foundations/agent-basics/` | 普通聊天与 Agent 循环的区别 |
| `illustrations/context-layers.webp` | `/guide/context/` | 规则、文件、对话三层上下文与噪音过滤 |
| `illustrations/sandbox-and-approval.webp` | `/guide/foundations/sandbox-and-network/` | 沙箱边界、网络隔离与人工批准 |
| `illustrations/local-vs-cloud.webp` | `/guide/foundations/local-vs-cloud/` | 本地执行与云端隔离并行 |
| `illustrations/verification.webp` | `/guide/quality/` | 审查 diff、清单与测试 |
| `illustrations/task-brief.webp` | `/prompts/` | 目标、上下文、约束、完成标准组成任务 |
| `illustrations/skills-toolkit.webp` | `/skills/overview/` | 成功流程封装为可复用 Skill |
| `illustrations/cases-deliverables.webp` | `/cases/` | 练习以可交付成果结束 |
| `illustrations/handoff-and-resume.webp` | `/guide/agent-work/handoff-and-resume/` | 交接与恢复不丢进度 |
| `illustrations/learning-paths.webp` | `/guide/learning-paths/` | 按角色选择学习路径 |
| `illustrations/team-guardrails.webp` | `/guide/team-enterprise/` | 团队协作中的规则与审查 |
| `illustrations/start-here.webp` | `/guide/start-here/` | 入门起点与路线选择 |
| `illustrations/getting-started.webp` | `/guide/getting-started/` | 安装、登录、项目、首个任务 |
| `illustrations/undo-and-recover.webp` | `/guide/getting-started/undo-and-recover/` | 版本快照与恢复 |
| `illustrations/permissions-approvals.webp` | `/guide/foundations/permissions-and-approvals/` | 读、写、执行、联网四级权限 |
| `illustrations/tokens-compaction.webp` | `/guide/foundations/tokens-context-and-compaction/` | 上下文上限与压缩 |
| `illustrations/threads-tasks-projects.webp` | `/guide/foundations/threads-tasks-and-projects/` | 项目、任务、线程的层级 |
| `illustrations/desktop-app.webp` | `/guide/desktop-app/` | 并行任务与 diff 审批 |
| `illustrations/cli.webp` | `/guide/cli/` | 终端、脚本与测试 |
| `illustrations/ide.webp` | `/guide/ide/` | 编辑器内的就地修改 |
| `illustrations/web-and-cloud.webp` | `/guide/web-and-cloud/` | 云端隔离执行与 PR |
| `illustrations/tools-overview.webp` | `/guide/tools/` | 按任务选择工具 |
| `illustrations/files-and-artifacts.webp` | `/guide/files-and-artifacts/` | 多种文件类型的检查 |
| `illustrations/agent-planning.webp` | `/guide/agent-work/planning/` | 先计划后执行 |
| `illustrations/agents-md.webp` | `/guide/customization/agents-md/what-is-agents-md/` | 项目说明文件与作用域 |
| `illustrations/prompt-injection.webp` | `/guide/team-enterprise/security/prompt-injection/` | 拦截隐藏指令 |
| `illustrations/mcp-overview.webp` | `/skills/mcp/mcp-overview/` | 标准协议连接外部服务 |
| `illustrations/plugins-overview.webp` | `/skills/plugins/plugins-overview/` | 扩展的打包、安装与卸载 |
| `illustrations/prompt-debugging.webp` | `/prompts/prompt-debugging/` | 对比产出并调整任务说明 |
| `illustrations/long-running-tasks.webp` | `/prompts/long-running-tasks/` | 检查点与中途纠偏 |
| `illustrations/failure-recovery.webp` | `/cases/workflows/failure-recovery/` | 按清单回退与重建 |

首页卡片配图（960px 宽，装饰性，`alt=""`）：`home-weekly-report`、`home-bug-fix`、`home-article`（任务卡片），`home-path-beginner`、`home-path-creator`、`home-path-developer`、`home-path-team`（角色卡片）。

插画只表达概念，不承载需要读者核对的事实；涉及步骤、界面或数据的内容仍使用带文字的 SVG 或真实截图。

## 维护规则

### 演示稿案例预览（2026-09-18）

- 公开路径：`public/downloads/article-to-slides/previews/slide-01.png` 至 `slide-08.png`，接入 `/cases/create-a-slide-deck/`；第一页展示最终成果，第六页展示冲突证据，其余逐页链接可查看。
- 来源：`examples/complete-workflows/creator/article-to-slides/solution/source-backed-writing.pptx`，由原生文本对象构成；用 LibreOfficeDev 26.8.0.0.alpha0 导出 PDF 后渲染 PNG，八页均已目视检查。无生成式位图或外来图片。
- 许可：本站原创合成教学资料，CC0 1.0。字体 Arial Unicode MS 只在本机使用，不随包分发。文件哈希与环境见同包 `validation/manifest.json`、`validation/record.md`。
- 状态：integrated。预览和下载包由 `scripts/package-teaching-examples.py` 从同一源目录生成，预览不替代可编辑源稿。

### 通用规则

- 新图先确定正文要解释的关系，再制作资产。
- SVG 需要 `<title>`、`<desc>`、`role="img"`、稳定 `viewBox` 和中文系统字体栈。
- 生成式位图需额外记录最终提示词、生成方式和版权检查结果。
- 替换资产时保留稳定路径，除非旧图表达本身错误；语义改变时使用新文件名。
- 每次构建后抽查图片真实加载，并在桌面与移动视口检查文字和连线。

## 中文手册 12 项教学配图（2026-11-30）

十二张插画沿用站点统一画风（深蓝软 3D、白色圆形机器人助手），由 Codex 生成无字底图，再由 `scripts/render-labeled-illustrations.mjs` 叠加简体、繁体和英文标签，输出 `public/illustrations/<语言>/<图名>.webp`（960 像素宽，另有 560 像素宽的 `-560.webp`，正文按屏幕尺寸加载）。原图不充当截图或验证记录，读者说明和替代文字保留在正文。

完整提示词见 [workshop-labeled-prompts.json](workshop-labeled-prompts.json)，标签文案见 [workshop-labels.json](workshop-labels.json)。

| 正文位置 | 插画要说明什么 | 生成提示 |
|---|---|---|
| [第 1 图](/guide/foundations/threads-tasks-and-projects/#state-after-close) | 四种记录各有去处，能找回其中一种，不等于得到了另外三种。 | `state-after-close` |
| [第 2 图](/guide/start-here/what-is-codex/#choose-human-script-or-codex) | 一处小改动可以自己做，反复执行的规则适合脚本，需要取舍的草稿留给人复核。 | `choose-human-script-or-codex` |
| [第 3 图](/guide/updates/#migration-quick-reference) | 像校对图纸一样核对版本：旧说法、新用法和自己的环境要分开看。 | `migration-quick-reference` |
| [第 4 图](/cases/use-cases/software-development/fix-a-bug-with-verification/#powershell-cart) | 红灯和绿灯都要测同一份工作副本，别用参考答案替自己的修复交卷。 | `powershell-cart` |
| [第 5 图](/cases/use-cases/content-creation/refactor-docs-with-review/#translation-drift) | 版本标记能提醒你去查；教读者改哪个文件、到哪里下载，还得沿正文核对。 | `translation-drift` |
| [第 6 图](/guide/files-and-artifacts/pdf-and-documents/#pdf-change-review) | 先找同一条，再比文字；图示不是练习原件，判断和引文请以两份 PDF 为准。 | `pdf-change-review` |
| [第 7 图](/guide/choose-your-client/#agent-import) | 只迁这次需要验证的约定，原来的项目和个人资料不必一起搬。 | `agent-import` |
| [第 8 图](/guide/context/file-and-folder-context/#organize-files) | 名字相同不是覆盖的理由。先把两份的当前位置写进预览，再决定要移动什么。 | `organize-files` |
| [第 9 图](/cases/workflows/artifact-first-work/#meeting-actions) | 记录谁说了什么，再决定这是一项承诺、一条建议，还是一件待确认的事。 | `meeting-actions` |
| [第 10 图](/cases/use-cases/research-and-learning/#feedback-evidence) | 同一个人可以写多条反馈；只出现一次的意见也要留得住、查得到。 | `feedback-evidence` |
| [第 11 图](/cases/build-a-website/#keyboard-event) | 盯住焦点框再按下一键。示意图不是实测截图，具体落点以练习页为准。 | `keyboard-event` |
| [第 12 图](/guide/quality/definition-of-done/#delivery-verdict) | 先用原话核对待发的那一行，再选你的决定。 | `delivery-verdict` |

## 2026-11-30 案例、团队、参考与 Skill 示例配图（15 张）

无字底图，12 个语言目录共用同一批文件（`public/illustrations/<语言>/<名>.webp`）；各语言只翻译替代文字。底图由 `codex-img` 按统一画风生成，提示词随文章工作包记录，状态均为 `integrated`。

| 页面 | 表达的概念 | 资产 |
|---|---|---|
| [自动化日报](/cases/automate-a-daily-report/) | 先验证记录，再汇总日报 | `a1-daily-report-gate` |
| [理解代码库](/cases/understand-a-codebase/) | 沿真实调用追踪，区分活动路径与旁支 | `a1-codebase-path` |
| [协调多 Agent](/cases/coordinate-multiple-agents/) | 独立文件边界与汇总验收 | `a2-parallel-lanes` |
| [审查 PR](/cases/review-a-pr/) | 区分真缺陷、缺测试与风格噪声 | `a2-review-triage` |
| [月度数据到图表](/cases/turn-data-into-charts/) | 图表忠于原值与零基线 | `b-chart-zero-baseline` |
| [批量整理文档](/cases/batch-clean-documents/) | 先预览、保留原件、可撤销 | `b-document-preview-gate` |
| [决策备忘录](/cases/decision-memo-from-options/) | 推荐保留反对证据与验证条件 | `b-balanced-evidence` |
| [共享规则维护](/guide/team-enterprise/shared-instructions-maintenance/) | 规则精简、专项外移与废弃归档 | `c-shared-rules-pruning` |
| [成本与用量护栏](/guide/team-enterprise/cost-and-usage-guardrails/) | 预算到线即停，保存成果等待复核 | `c-task-budget-stop` |
| [常见问题](/guide/reference/faq/) | 按症状分流检查 | `e-faq-routing` |
| [从其他工具迁移](/guide/reference/migrate-from-other-tools/) | 逐条检查迁移规则，凭据留在原处 | `e-migration-checkpoint` |
| [依赖升级规划](/skills/examples/dependency-upgrade-planner/) | 升级前检查影响面并保留回退点 | `f-dependency-upgrade-plan` |
| [发版说明起草](/skills/examples/release-notes-drafter/) | 区分用户可见、内部与待确认变更 | `f-release-notes-sort` |
| [轻量安全巡检](/skills/examples/security-review-lite/) | 有限范围巡检，不代表完整审计 | `f-security-review-scope` |
| [译文漂移检查](/skills/examples/doc-translation-sync/) | 对照漂移，只报告不改写 | `f-translation-drift` |
