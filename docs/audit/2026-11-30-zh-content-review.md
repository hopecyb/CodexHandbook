# 中文站内容复审：先修正会让读者做错的步骤

2026-11-30 · 简体中文为基准 · 仓库快照 `46b63120` · 本次交付是审查报告，未改网站正文。

**结论：需要完善，但不建议扩充一级栏目。** 首页已经给了“做周报、修 Bug、写文章”三个具体起点，四类读者也有学习路径。最值得花编辑时间的地方是：让速查页告诉读者操作会不会立即生效，让两篇连读的教程始终修改同一份文件，让下载说明与读者手里的材料一致。修完这些，再把一个只有提纲的案例做成完整练习。[中文首页](https://codexhandbook.com/) · [案例目录](https://codexhandbook.com/cases/)

与[11 月 19 日审计](2026-11-19-zh-content-audit.md)相比，本次不照抄旧清单：审批专页已经修订，问题出在仍沿用旧说法的入门页；演示稿和研究 Skill 已有可下载材料，也不列作待建项目。

## 先修：会改变读者操作结果的两处问题

### 1. 写文件不一定会先弹窗

[CLI 命令与快捷方式](../../src/content/docs/guide/cli/commands-and-shortcuts.md)第 86 行把请求执行命令或写文件描述为会弹出审批；[第一次任务](../../src/content/docs/guide/getting-started/run-your-first-task.md)第 76、85 行也把检查路径放在审批这一步。但[本站审批专页](../../src/content/docs/guide/cli/approvals-and-sandbox.md)第 34–43 行已经说清楚：常见 Auto 模式下，工作区内的普通写入和命令可以直接执行。读者若打算在弹窗出现时再检查目录，文件可能已经改了。[OpenAI 审批组合表](https://learn.chatgpt.com/docs/agent-approvals-security#common-sandbox-and-approval-combinations)

**建议替换为：**“发任务前确认当前目录和允许修改的文件。工作区内的普通操作可能直接执行；如果出现审批，再核对请求的动作和范围。完成后检查文件差异。”在速查和新手页引用同一份审批说明，不再各写一套规则。**验收：**无论有没有弹窗，读者都知道在哪一步检查范围和结果。

### 2. 同一套购物车练习，一篇改副本，另一篇改原件

[开发者路径](../../src/content/docs/guide/learning-paths/developer/index.md)第 34–45、65–77 行要求把 `starter/` 复制为 `work/`，只改 `work/cart.js`；它链接的[完整 Bug 案例](../../src/content/docs/cases/use-cases/software-development/fix-a-bug-with-verification.md)第 49 行提到副本，第 112 行可直接复制的提示词却要求修改 `starter/cart.js`。两页单看各有逻辑，连读时会改错对象。

**复现：**在临时目录保留两份相同起点，用 Node.js 22.16.0 跑各自的 `cart.test.js`，都是 2 过、1 败（退出码 1）。模拟按案例操作，只把随仓库的参考修复放入 `starter/cart.js` 后，`starter/` 变为 3 过（退出码 0），**路径要验收的 `work/` 仍是 2 过、1 败**。这不是参考答案有错，而是教程没有约定同一个工作目录。

**修法与验收：**两页统一从练习根目录操作；`starter/` 保留基线，`work/` 用于修改和测试，`solution/` 只作对照。按页面顺序复制提示词和命令走一遍，结束时应是“原件仍红、副本变绿、测试文件不变”。

## 下一批：让入口、正文和材料说同一件事

| 位置 | 已核实的落差 | 最小改法与验收 |
|---|---|---|
| [初学者路径](../../src/content/docs/guide/learning-paths/beginner/index.md)第 39–41 行 | “包里有什么”列出 `validation/`；实际公开 ZIP 有 13 个条目，里面没有这个目录。[打包脚本](../../scripts/package-teaching-examples.py)明确把它留作作者核验。主练习的三个起始文件和模板都在。 | 改目录说明，不必把作者脚本重新公开。拿公开 ZIP 逐项对照；读者只用包内材料就能跟做五步。 |
| [审查 PR](../../src/content/docs/cases/review-a-pr.md)第 41 行 | 链接文字叫 `$pr-review`，目标[教学包](../../src/content/docs/skills/examples/review-skill.md)和 ZIP 内的 `SKILL.md` 声明的名称都是 `scoped-review`。装了链接中的包仍可能找不到页面叫的那个名字。 | 此处改用 `$scoped-review`，说明审查的是相对哪个基线的改动。不要全站替换：另有[从零创建名为 pr-review 的练习](../../src/content/docs/skills/create-your-first-skill.md)。 |
| [命令参考](../../src/content/docs/guide/reference/commands/index.md)第 53 行、[斜杠命令](../../src/content/docs/guide/reference/slash-commands.md)第 82 行 | `codex queue` 写成“查看或管理队列”，实际是向已有会话投递文本，不是只读查询；`/title` 配置终端窗口或标签页标题，重命名聊天用 `/rename`。本机 CLI 0.162.1 的 `codex queue --help` 还明确要求线程和消息；本次只看帮助，没有投递。 | 每条写出“作用对象＋结果”，区分查看与投递、窗口名与聊天名。以[官方开发者命令参考](https://learn.chatgpt.com/docs/developer-commands?surface=cli)校对，不用某一版本的完整菜单充当永久清单。 |
| [提示词入口](../../src/content/docs/prompts/index.md)第 30 行 | 入口仍说“当前是实验设计”，而[实验正文](../../src/content/docs/prompts/comparison-lab.md)和[运行数据](../../public/downloads/prompt-comparison-results/runs.json)已有三组 A/B、共 12 条记录，记录了产物和耗时。没有普遍胜率结论，与没有实际记录是两回事。 | 入口改为“已有 12 次样本运行，可查看产物、耗时和限制；不据此判断哪种提示词普遍更好”。 |
| [案例目录](../../src/content/docs/cases/index.mdx)第 18 行 | 引言让人期待看到验证状态；[卡片实现](../../src/components/CaseDirectory.astro)第 42–46 行展示类别、难度、产物和是否有下载材料，没有展示验证类型。15 张卡里 6 张声明了下载资产；其余 9 张不等于没有示例，购物车代码就在仓库。 | 用“可直接下载／代码在仓库／需自备输入”等短语标明准备方式。若保留“示例实跑”，就链接具体验证记录；否则收窄引言。验收时对照周报、购物车、竞品表三张卡，不把有 ZIP 等同于已实跑。 |

## 最值得补的一项内容：一份能核对的竞品功能表

[竞品功能对比表](../../src/content/docs/cases/use-cases/research-and-learning/competitive-feature-matrix.md)面向产品、运营和研究者。第 25 行承诺每个结论附来源，第 43–50 行给出 A/B/C 提示词并要求点开三个网址，但没有给读者固定输入，也没展示“网页能打开、仍然不足以支持该格结论”长什么样。这是比再写一篇“怎样研究”更具体的缺口。

**建议在原页补一个小例子：**两款虚构产品、三个功能维度、带日期的资料摘录、一格版本冲突、一格资料不足；同时给空表与参考答案。借用现有[研究 Skill](../../public/downloads/skills/evidence-research/README.md)的来源编号和证据表格式，不必另造一套工具。**验收标准：**读者能从每个已填单元格回到支持它的原句，也能解释哪一格应该写“待确认”。实时联网调研留作选做，保证离线也能练判断。

## 维护顺序与证据边界

- **先改中文，再同步译文。** 第一批修审批、工作副本、命令及 Skill 名；第二批同步包目录、案例卡和提示词摘要。在[手册更新页](../../src/content/docs/guide/updates/index.md)补一条“旧说法 → 新步骤 → 影响页面”：当前最新条目仍是 9 月 18 日，而审批和命令参考在 11 月已有修订。这里记手册变更，不需要照抄产品发布日志。
- **保留销售周报作为案例范本。** 将仓库里的[销售周报公开包](../../public/downloads/sales-weekly-report/sales-weekly-report-1.0.0.zip)解压到临时目录，运行 `python3 solution/build_report.py` 和 `python3 validation/check.py`，两者均退出 0；46 行输入、44 行计入，本期净额为 4,644.75 元，与[首页](https://codexhandbook.com/)相符。这个案例值得复制的是“输入、参考结果、独立核对方法”三件事，不是篇幅。复跑脚本不等于普通读者已经通关。
- **盘点口径。** 全量统计根语言首页及七个正文目录中的 Markdown/MDX：指南 180、提示词 20、Skills 29、案例 36、路线图 13、宠物 3、主题 1、首页 1，合计 **283 页**。不含翻译和独立 Astro 页面。52 页有结构化 `verification`（13 编辑审阅、26 来源核对、13 示例实跑）；字段覆盖率不是准确率，不建议为凑数给全站贴“已验证”。
- **检查方式。** 全量做目录与元数据统计；对首页引出的路径、练习材料、速查页做重点核对，而非逐页逐句认证。公开抓取交叉查看了[中文首页](https://codexhandbook.com/)与[案例目录](https://codexhandbook.com/cases/)；其余以仓库、包清单、本地复现和上文所链官方文档为准。源码内链检查、既有构建的下载目标检查均通过；这两项都查不出“链接可打开但里面的命令名写错”。未重新构建、部署或采集流量，也未做独立读者测试，不由此推断访问量、完成率或全站错误率。
