---
title: 示例：升级依赖前先列影响面与回退点
description: 把“升级到这个版本”拆成可复核的影响清单、验证关卡和回退点，避免把一份计划误当成升级已完成。
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 标准库脚本与八项临时副本回归已实跑；触发样本为设计预期，未测自动路由、模型端到端表现或读者成功率。
  environment: Python 3.12.11 / Darwin arm64；本地合成材料，无网络或第三方依赖。
  evidence:
    - label: 本页实际命令、结果与未测范围
      href: /skills/examples/dependency-upgrade-planner/#怎么测试
assets:
  - path: /downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip
    purpose: 只读升级计划 Skill、正反例、脚本与测试记录
    license: CC0-1.0
    version: 1.0.0
---
把“升级到这个版本”拆成可复核的影响清单、验证关卡和回退点，避免把一份计划误当成升级已完成。读完后，你能用一份输入、一个只读脚本和一组反例，区分“脚本完成检查”与“任务结论可信”。

仓库材料位于 `examples/skills/dependency-upgrade-planner/`，包含 README、SKILL.md、fixtures、scripts、references、solution、validation 和 CC0 许可。所有数据均为合成。[下载完整 Skill 包 v1.0.0（ZIP）](/downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip) · [查看 SKILL.md](/downloads/skills/dependency-upgrade-planner/SKILL.md)。

![助手沿依赖积木的连线检查受影响位置，并在移动积木前保留原位副本。](/illustrations/zh/f-dependency-upgrade-plan.webp)

## 何时用，何时不用

| 请求 | 预期处理 |
|---|---|
| 升级 sample-kit 前，列引用位置、验证步骤与回退点，不执行安装。 | 触发，限定只读分析与报告 |
| 给列表页增加一个筛选按钮。 | 不由本 Skill 执行 |
| 帮我处理依赖。 | 先确认对象、范围和交付物 |

`fixtures/trigger-cases.json` 还提供显式调用及不相关请求。这些是作者设计的路由预期，不是实际触发率。概念与调用方式见[使用 Skill](/skills/use-a-skill/)。

## 最小示例

进入 `examples/skills/dependency-upgrade-planner/`，先独立运行教学脚本：

```sh
python3 scripts/inspect.py
```

正例命中 `src/app.js` 与 `tests/app.test.js`，标为 `major-change`。`negative.json` 请求一个清单中不存在的依赖，预期退出 2，而不是默默补造它。

脚本输出到标准输出，不安装 Skill、不改输入。退出 0 表示检查完成，退出 2 表示输入或执行错误；必须继续阅读报告，不能把退出 0 写成“没有问题”。

## 完整练习

阅读包内 `README.md`、`SKILL.md` 与 `references/format.md` 后，在支持的环境里确认 Skill 可用，再提出：

```text
$dependency-upgrade-planner 读取 fixtures/positive.json，为 sample-kit 从 ^1.2.0 到 2.0.0 写升级计划。只分析给定快照，不联网、不安装。
只把报告和未确认项写到 my-output/report.md，保留输入、参考答案和校验脚本。
区分实际运行结果与建议执行的步骤，不把合成材料写成真实项目记录。
```

读取依赖清单、目标版本、锁文件与相关引用；用户仅提供快照时明确范围，不把快照当完整仓库。列出直接引用、测试、配置及缺失材料。主版本变化仅为检查信号，不能单凭版本号断言兼容。

按依赖交付当前与目标版本、影响位置、待核对迁移项、建议验证命令、通过标准和回退点。迁移文档未提供时标为待核对，不编造新版本行为。脚本的文本命中不是导入图，漏掉动态导入和传递依赖的可能性必须保留。

`solution/expected.json` 是本地脚本生成的样本参考，不是一次 Codex 对话。先独立完成，再逐项对照；不同措辞不必强求相同，证据、范围和状态不能丢。

## 失败样本与改写

**设计反例**：“主版本一样，所以直接升级；失败再退清单。”这既把版本信号当兼容保证，也漏了锁文件。

改写为：

```text
保留主版本信号，但把兼容性写成未确认；列出待查的迁移资料与已有测试。先保存清单和锁文件的同一基线，计划中说明失败时成对恢复，当前不执行。
```

逐项核对引用位置、迁移资料是否真的读过、测试通过标准是否可观察、回退是否覆盖清单与锁文件。记录版本标签来源；不要把待执行命令写成“已通过”。

## 权限边界与失败恢复

不执行安装、包管理器生命周期脚本、构建、提交或文件恢复。升级计划中的命令是建议，执行需要另一个明确任务。回退应保存清单与锁文件的同一基线，不能只退 package.json。

文件缺失、解析失败或范围不清时，先恢复原材料或补齐约定，再在自己的副本重跑；不要改校验器迎合结果。报告问题与检查失败分开，保留原始输入。练习重置时只清理自己创建的 `my-output/`。

## 怎么测试

在同一包目录运行：

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

2026-11-30 在 Python 3.12.11 / Darwin arm64 实际运行：默认脚本完成，退出 0；回归测试 `Ran 8 tests`、`OK`，退出 0。子进程以 Python `-O` 检查临时副本，并验证运行前后输入字节不变、连续报告一致。包内 `validation/run-output.json` 保存实际 stdout、stderr、退出码及输入哈希，`record.md` 解释覆盖范围。

回归覆盖主版本变化、同主版本、未知版本格式、未知依赖、缺输入及只读性；不证明目标版本存在、升级兼容或自动触发成功。

接着阅读 [scripts/ 与测试](/skills/scripts-and-tests/)、[Skill 安全与版本](/skills/security/)，或返回 [Skill 示例目录](/skills/examples/)。
