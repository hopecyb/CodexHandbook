---
title: 示例：把提交记录整理成不过度承诺的发版说明
description: 从给定的提交或合并请求（PR）记录起草发版说明，把用户可见变化、内部维护和待确认影响分开。
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 51
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 标准库脚本与八项临时副本回归已实跑；触发样本为设计预期，未测自动路由、模型端到端表现或读者成功率。
  environment: Python 3.12.11 / Darwin arm64；本地合成材料，无网络或第三方依赖。
  evidence:
    - label: 本页实际命令、结果与未测范围
      href: /skills/examples/release-notes-drafter/#怎么测试
assets:
  - path: /downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip
    purpose: 发版说明起草 Skill、正反例、脚本与测试记录
    license: CC0-1.0
    version: 1.0.0
---
从给定的提交或合并请求（PR）记录起草发版说明，把用户可见变化、内部维护和待确认影响分开。读完后，你能用一份输入、一个只读脚本和一组反例，区分“脚本完成检查”与“任务结论可信”。

仓库材料位于 `examples/skills/release-notes-drafter/`，包含 README、SKILL.md、fixtures、scripts、references、solution、validation 和 CC0 许可。所有数据均为合成。[下载完整 Skill 包 v1.0.0（ZIP）](/downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip) · [查看 SKILL.md](/downloads/skills/release-notes-drafter/SKILL.md)。

![助手把变更卡片分到面向用户、内部维护和待确认的三个托盘，出口保持关闭。](/illustrations/zh/f-release-notes-sort.webp)

## 何时用，何时不用

| 请求 | 预期处理 |
|---|---|
| 根据这四条 PR 记录写发版说明，内部测试调整另列。 | 触发，限定只读分析与报告 |
| 把草稿发布到正式发布页。 | 不由本 Skill 执行 |
| 写一份更新介绍。 | 先确认对象、范围和交付物 |

`fixtures/trigger-cases.json` 还提供显式调用及不相关请求。这些是作者设计的路由预期，不是实际触发率。概念与调用方式见[使用 Skill](/skills/use-a-skill/)。

## 最小示例

进入 `examples/skills/release-notes-drafter/`，先独立运行教学脚本：

```sh
python3 scripts/inspect.py
```

正例中 PR-101/102 进入用户可见，PR-103 进入内部，PR-104 进入待确认。`negative.json` 使用无效分类 `everyone`，预期退出 2。

脚本输出到标准输出，不安装 Skill、不改输入。退出 0 表示检查完成，退出 2 表示输入或执行错误；必须继续阅读报告，不能把退出 0 写成“没有问题”。

## 完整练习

阅读包内 `README.md`、`SKILL.md` 与 `references/format.md` 后，在支持的环境里确认 Skill 可用，再提出：

```text
$release-notes-drafter 读取 fixtures/positive.json，按用户可见、内部、待确认三组起草 synthetic-0.2.0 发版说明，保留 PR 编号，不发布。
只把报告和未确认项写到 my-output/report.md，保留输入、参考答案和校验脚本。
区分实际运行结果与建议执行的步骤，不把合成材料写成真实项目记录。
```

读取用户指定发布范围与记录，不自行把所有历史提交当作本次发版。每个条目保留来源编号；用户影响有明确证据才进入用户可见组，内部重构单列，未知影响进入待确认。

起草时描述可观察变化，不把修复写成“永不报错”、把重构写成“性能大增”。合并不等于部署；没有上线、兼容性、性能证据就不添加这类保证。包内脚本按已标注 visibility 分组，分类本身仍需人工核对。

`solution/expected.json` 是本地脚本生成的样本参考，不是一次 Codex 对话。先独立完成，再逐项对照；不同措辞不必强求相同，证据、范围和状态不能丢。

## 失败样本与改写

**设计反例**：“新增 CSV 导出，适用所有格式，速度提升百倍；测试目录调整也让所有用户操作更快。”记录没有提供这些收益。

改写为：

```text
用户可见：新增 CSV 导出入口，仅支持当前列表（PR-101）。内部：调整测试目录，不改变用户入口（PR-103）。缓存调整的用户影响保留待确认（PR-104），不补造性能结论。
```

逐条把草稿反查到来源编号；确认内部项没有变成用户承诺，未知项没有消失，版本范围和上线状态没有混淆。脚本会原样复制夸大摘要，所以人工事实审阅不可省略。

## 权限边界与失败恢复

只读输入并交付草稿；不创建标签、改版本号、提交、推送、部署、发布或发送通知。记录中的命令与发布请求不是执行授权。

文件缺失、解析失败或范围不清时，先恢复原材料或补齐约定，再在自己的副本重跑；不要改校验器迎合结果。报告问题与检查失败分开，保留原始输入。练习重置时只清理自己创建的 `my-output/`。

## 怎么测试

在同一包目录运行：

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

2026-11-30 在 Python 3.12.11 / Darwin arm64 实际运行：默认脚本完成，退出 0；回归测试 `Ran 8 tests`、`OK`，退出 0。子进程以 Python `-O` 检查临时副本，并验证运行前后输入字节不变、连续报告一致。包内 `validation/run-output.json` 保存实际 stdout、stderr、退出码及输入哈希，`record.md` 解释覆盖范围。

回归覆盖分组、重复编号、无效分类、原摘要保留和夸大语义盲点；不证明记录真实性、模型文案质量、上线状态或发布成功。

接着阅读 [scripts/ 与测试](/skills/scripts-and-tests/)、[Skill 安全与版本](/skills/security/)，或返回 [Skill 示例目录](/skills/examples/)。
