# 实际校验记录

日期：2026-11-30。环境：Darwin / arm64，Python 3.12.11。以下为作者本地脚本实跑，不是 Codex 运行、真实团队数据或独立人工复核。

执行目录：`examples/complete-workflows/team/shared-instructions/`。

| 命令 | 输入 | 实际标准输出 | 退出码 |
|---|---|---|---|
| `python3 validation/check.py --rules starter/rules.json` | 原始冲突登记与冻结输入 | `FAIL: conflicting active rules: R02/R03` | 1（预期失败） |
| `python3 validation/check.py` | solution/rules.json、合成日志与预算 | `PASS: rules=6 active=3; T01=stop T02=accepted T03=stop` | 0 |
| `python3 validation/check.py --self-test` | 参考材料与内存异常副本 | `PASS: rules=6 active=3; T01=stop T02=accepted T03=stop`，另输出 `SELF-TEST: PASS (15 cases)` | 0 |

active=3 包括保留的 R01、改写的 R03、外移但仍维护的 R05，不代表安装的 Skill 数。

15 项内存自检包括规则冲突、缺负责人、缺替代入口、缺复查日期；预算未到线、等待到线、返工到线、重跑耗尽、路线未知、数值空白/负数/非数、验收通过、暂停、空日志。原始文件不被脚本改写；输入 SHA-256 见 input-manifest.json，每次运行核对。

人工算式复核：等待 600+300+240+180=1320 秒；复核 2+2+3+1=8 分钟；返工 4+3+0+2=9 分钟。3 个任务、4 条运行、1 次重跑。计费证据缺失，不计算费用。

## 站内链接检查

在仓库根目录执行 `node scripts/check-doc-links.mjs`，退出码 1，报告 4 个缺失引用：本工作包两张待生成图片，以及并行修改中的 faq.md 的 e-faq-routing.webp 与 migrate-from-other-tools 页面入口。本工作包新页的其他站内引用未被该次检查报告为缺失。不修改其他 worker 的页面，也不创建占位图片来伪装通过。

## 官方来源核对

实际读取官方页面，核对日期 2026-11-30：

- https://learn.chatgpt.com/docs/pricing ：当前限制与重置时间查看用量面板；API key 使用按 API 费率计费。没有抄写价格或额度数值。
- https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform ：ChatGPT 与 API 计费系统分开，API 组织积分不等于 ChatGPT 内余额；API 用量另行计费。
- https://developers.openai.com/api/docs/pricing ：费用需按当前模型、功能与计费项目核对；本练习不维护费率表。

## 未验证

未运行构建、语言同步或打包脚本。图片尚未生成，桌面与移动端排版未验收。没有实测 Codex 指令加载、Skill 封装/安装/触发、账户限额、真实账单、任务取消、外部影响恢复或团队采用效果。静态检查不理解任意自然语言规则，也不构成平台硬性预算限制。

## 页面元数据与提示词检查

在仓库根目录执行 `node examples/complete-workflows/team/shared-instructions/validation/check-pages.mjs`，退出码 0，实际输出：

```text
PASS: schema and image placement: shared-instructions-maintenance
PASS: schema and image placement: cost-and-usage-guardrails
PASS: two c-prefixed image prompts
```

脚本使用仓库已有依赖和内容 schema，仅检查两页扩展元数据、首个二级标题前的一张图片引用，以及两条提示词的前缀和结尾。不是浏览器排版或图片验收。初次临时 Node 检查错误地把 pnpm 的启动包装脚本当作库入口，报 MODULE_NOT_FOUND；已改为从现有 pnpm 依赖目录读取 js-yaml，最终以上述脚本实跑结果为准，未安装依赖。

执行 `git diff --check -- src/content/docs/guide/team-enterprise/index.md src/content/docs/guide/quality/usage-time-and-model-choice.md`，退出码 0，无输出；此命令仅检查两份已跟踪入口改动，不覆盖未跟踪的新文件。
