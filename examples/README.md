# 实例库（examples）

本目录存放可复制的提示词、Skill/配置素材和可运行完整案例。解释性正文在 [`src/content/docs/`](../src/content/docs/)。

规范详见 [`docs/planning/examples-system.md`](../docs/planning/examples-system.md)。

## 目录（按能力）

```text
examples/
├── README.md
├── prompts/
│   ├── development/
│   ├── research/
│   └── meta-workflows/
├── hooks/
│   └── secret-guard/
├── skills/
└── complete-workflows/
    ├── beginner/
    ├── creator/
    ├── developer/
    ├── team/
    └── web/
```

下列索引覆盖当前一级示例组；仓库中的素材、fixture、预览和验证产物不会逐文件列出。链接完整性由 `pnpm check:links` 校验。

## 提示词索引（精选）

| ID | 文件 | 说明 |
|---|---|---|
| `prompt.fix-bug-with-tests` | [development/fix-bug-with-tests.md](prompts/development/fix-bug-with-tests.md) | 带测试验证的 Bug 修复 |
| `prompt.explore-codebase` | [development/explore-codebase.md](prompts/development/explore-codebase.md) | 只读代码库探索 |
| `prompt.source-backed-summary` | [research/source-backed-summary.md](prompts/research/source-backed-summary.md) | 带来源的研究摘要 |
| `prompt.epxv-starter` | [meta-workflows/epxv-starter.md](prompts/meta-workflows/epxv-starter.md) | EPXV 四阶段起步 |

## 完整案例

| ID | 目录 | 可验证结果 |
|---|---|---|
| `case.first-project` | [beginner/first-project](complete-workflows/beginner/first-project/README.md) | 五步完成并核对一份活动通知 |
| `case.article-to-slides` | [creator/article-to-slides](complete-workflows/creator/article-to-slides/README.md) | 八页 PPTX、PDF、预览和来源记录 |
| `case.sales-weekly-report` | [creator/sales-weekly-report](complete-workflows/creator/sales-weekly-report/README.md) | 46 行合成数据和独立核对脚本 |
| `case.source-backed-article` | [creator/source-backed-article](complete-workflows/creator/source-backed-article/README.md) | 三份合成资料、事实映射和结构校验 |
| `case.competitive-feature-matrix` | [creator/competitive-feature-matrix](complete-workflows/creator/competitive-feature-matrix/README.md) | 按七段资料填写六格，区分四个有依据的回答、一处冲突与一处缺失 |
| `case.verified-bug-fix` | [developer/verified-bug-fix](complete-workflows/developer/verified-bug-fix/README.md) | 起始代码 1 个测试失败，参考修复 3 个测试通过 |
| `case.issue-triage` | [team/issue-triage](complete-workflows/team/issue-triage/README.md) | 五份合成输入、schema 与人工队列；八项测试通过，无 GitHub 写入 |
| `case.docs-link-audit` | [team/docs-link-audit](complete-workflows/team/docs-link-audit/README.md) | 故障数 2→1→0，七项测试通过；外链未检查 |
| `case.failure-recovery` | [team/failure-recovery](complete-workflows/team/failure-recovery/README.md) | 五组实际失败/恢复 CLI，单变量修正，原始输入不变 |
| `case.prompt-comparison-results` | [team/prompt-comparison-results](complete-workflows/team/prompt-comparison-results/README.md) | 三组提示词的 12 次运行记录 |
| `case.prompt-comparisons` | [team/prompt-comparisons](complete-workflows/team/prompt-comparisons/README.md) | 固定输入的提示词对照材料 |
| `case.two-week-pilot` | [team/two-week-pilot](complete-workflows/team/two-week-pilot/README.md) | 两周团队试点包 |
| `case.usage-log` | [team/usage-log](complete-workflows/team/usage-log/README.md) | 用量与耗时记录模板 |
| `case.workflow-evaluation` | [team/workflow-evaluation](complete-workflows/team/workflow-evaluation/README.md) | 工作流评估方法与样本集 |
| `case.reading-event` | [web/reading-event](complete-workflows/web/reading-event/README.md) | 一页阅读分享会网站案例 |
| `case.file-organizer` | [beginner/file-organizer](complete-workflows/beginner/file-organizer/README.md) | 预览 6 个文件，只在临时副本移动 3 项，遇到同名保留原件并演练回退 |
| `case.meeting-actions` | [team/meeting-actions](complete-workflows/team/meeting-actions/README.md) | 由 5 句原话提取 4 项，核对哪些人确实承诺、哪些期限仍未定 |
| `case.feedback-evidence` | [team/feedback-evidence](complete-workflows/team/feedback-evidence/README.md) | 20 条反馈、14 位用户，核对重复报告、同词不同问题与少数意见 |
| `case.translation-drift` | [team/translation-drift](complete-workflows/team/translation-drift/README.md) | 从一份中文和两份旧译文开始，分开检验路径、下载地址与复核状态 |
| `case.pdf-change-review` | [creator/pdf-change-review](complete-workflows/creator/pdf-change-review/README.md) | 对照两份两页 PDF，区分日期改变、句子换页与扫描缺字 |
| `case.keyboard-event` | [web/keyboard-event](complete-workflows/web/keyboard-event/README.md) | 用同一组按键比较活动页的故障版与修复版，不提交报名 |
| `case.turn-data-into-charts` | [creator/turn-data-into-charts](complete-workflows/creator/turn-data-into-charts/README.md) | 月度合成数据到零基线图表与一句话结论，独立核对脚本与失败样本 |
| `case.batch-clean-documents` | [creator/batch-clean-documents](complete-workflows/creator/batch-clean-documents/README.md) | 批量整理合成文档：先预览、不覆盖原件、可撤销 |
| `case.decision-memo-from-options` | [creator/decision-memo-from-options](complete-workflows/creator/decision-memo-from-options/README.md) | 三个合成方案写成保留反对证据的决策备忘录 |
| `case.codebase-tour` | [developer/codebase-tour](complete-workflows/developer/codebase-tour/README.md) | 20 个文件的合成项目，核对请求主路径地图的引用 |
| `case.multi-agent-split` | [developer/multi-agent-split](complete-workflows/developer/multi-agent-split/README.md) | 三个文件边界拆分、汇总，含同文件冲突与回滚 |
| `case.pr-review-lab` | [developer/pr-review-lab](complete-workflows/developer/pr-review-lab/README.md) | 合成 PR 补丁中的真缺陷、缺测试与风格噪声分级审查 |
| `case.daily-report` | [team/daily-report](complete-workflows/team/daily-report/README.md) | 离线快照生成日报，约定 0/1/2 退出码，含失败样本 |
| `case.shared-instructions` | [team/shared-instructions](complete-workflows/team/shared-instructions/README.md) | 臃肿共享规则的精简、处置登记与 CHANGELOG 模板 |

## 扩展能力示例

| ID | 目录 | 可验证结果 |
|---|---|---|
| `hook.pre-tool-secret-guard` | [hooks/secret-guard](hooks/secret-guard/) | 标准库 Python 守护脚本的 3 个单元测试通过 |
| `skill.scoped-review` | [skills/scoped-review](skills/scoped-review/README.md) | 暂存、未暂存和分支范围收集；七项回归测试通过，触发用例为设计预期 |

| `skill.source-backed-writer` | [skills/source-backed-writer](skills/source-backed-writer/README.md) | 风格样本、来源与冲突映射；八项结构回归通过，模型写作质量未测 |

| `skill.evidence-research` | [skills/evidence-research](skills/evidence-research/README.md) | 来源状态、冲突与缺失；八项结构回归通过，研究语义仍需人工核对 |

| `skill.quiet-link-monitor` | [skills/quiet-link-monitor](skills/quiet-link-monitor/README.md) | 重复静默、故障恢复、三次异常暂停；八项本地测试通过，无消息投递 |

| `skill.dependency-upgrade-planner` | [skills/dependency-upgrade-planner](skills/dependency-upgrade-planner/README.md) | 只读升级计划与回退点；八项回归通过 |

| `skill.release-notes-drafter` | [skills/release-notes-drafter](skills/release-notes-drafter/README.md) | 区分用户可见与内部变更的发版说明草稿；八项回归通过 |

| `skill.security-review-lite` | [skills/security-review-lite](skills/security-review-lite/README.md) | 轻量静态巡检，非完整安全审计；八项回归通过 |

| `skill.doc-translation-sync` | [skills/doc-translation-sync](skills/doc-translation-sync/README.md) | 中文源文与译文漂移只读报告；八项回归通过 |

## 贡献

见手册 [添加提示词示例](/guide/contributing/add-a-prompt-example/)。
