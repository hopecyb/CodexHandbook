# dependency-upgrade-planner

v1.0.0；Python 3.10+ 标准库，无第三方依赖。本站原创合成输入，按 CC0 1.0 提供，不含真实人员、公司或凭据。

把“升级到这个版本”拆成可复核的影响清单、验证关卡和回退点，避免把一份计划误当成升级已完成。

## 先运行最小示例

在本包目录执行：

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

第一条默认读取 fixtures 下的正例，输出 JSON。正常检查退出 0；这不等于零发现或语义正确。输入/解析失败退出 2。第二条在临时副本内执行回归，子进程使用 Python -O，不依赖可被优化移除的 assert。

## 材料结构

- `SKILL.md`：触发条件、流程、权限边界。
- `fixtures/`：正例、反例、触发与不应触发用例（设计预期，非模型实测）。
- `scripts/inspect.py`：只读教学辅助，不执行输入中的代码或命令。
- `references/format.md`：输入格式、报告字段、退出状态与局限。
- `solution/expected.json`：由脚本生成的固定样本报告，非模型输出。
- `validation/test_checks.py`：临时副本回归；`record.md` 与 `run-output.json`：实际运行记录。
- `LICENSE.md`：CC0 授权。

正例命中 `src/app.js` 与 `tests/app.test.js`，标为 `major-change`。`negative.json` 请求一个清单中不存在的依赖，预期退出 2，而不是默默补造它。

## 完整练习

先保留原包。若要在支持本地 Skill 的环境中试用，按手册“使用 Skill”页确认入口；不要覆盖同名包。本包没有安装脚本，也不会写个人配置。先阅读 SKILL.md，然后提供明确任务：

```text
$dependency-upgrade-planner 读取 fixtures/positive.json，为 sample-kit 从 ^1.2.0 到 2.0.0 写升级计划。只分析给定快照，不联网、不安装。
把报告与未确认项写入 my-output/report.md；保留 fixtures、solution、scripts 和 validation 不变。
报告实际运行命令、退出码与未覆盖范围，不把参考结果冒充模型表现。
```

如需保存脚本输出，可在本包目录 `mkdir -p my-output` 后运行 `python3 scripts/inspect.py > my-output/report.json`。这是终端重定向写入新文件，不是脚本改写输入；报告可能含被分析材料，保留在授权范围内。

## 失败样本与恢复

“主版本一样，所以直接升级；失败再退清单。”这既把版本信号当兼容保证，也漏了锁文件。

改写要求：保留主版本信号，但把兼容性写成未确认；列出待查的迁移资料与已有测试。先保存清单和锁文件的同一基线，计划中说明失败时成对恢复，当前不执行。

缺文件时恢复原始材料，不让模型重建缺失证据；输入失败时先按 format.md 修复自己的副本，再重跑。不通过修改测试或参考答案来消除错误。想重做练习时删除自己的 my-output，不改原包。

## 触发与权限

适用：“升级 sample-kit 前，列引用位置、验证步骤与回退点，不执行安装。”

不适用：“给列表页增加一个筛选按钮。”

范围模糊：“帮我处理依赖。”——先确定分析对象与只报告的交付方式。

不执行安装、包管理器生命周期脚本、构建、提交或文件恢复。升级计划中的命令是建议，执行需要另一个明确任务。回退应保存清单与锁文件的同一基线，不能只退 package.json。

回归覆盖主版本变化、同主版本、未知版本格式、未知依赖、缺输入及只读性；不证明目标版本存在、升级兼容或自动触发成功。
