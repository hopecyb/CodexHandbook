---
title: 示例：只报告中文源文与译文的结构漂移
description: 把中文源文与译文并排核对，找出段落数、链接、代码块和术语的漂移；脚本只报告，不自动改写译文。
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 53
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 标准库脚本与八项临时副本回归已实跑；触发样本为设计预期，未测自动路由、模型端到端表现或读者成功率。
  environment: Python 3.12.11 / Darwin arm64；本地合成材料，无网络或第三方依赖。
  evidence:
    - label: 本页实际命令、结果与未测范围
      href: /skills/examples/doc-translation-sync/#怎么测试
assets:
  - path: /downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip
    purpose: 译文漂移检查 Skill、正反例、脚本与测试记录
    license: CC0-1.0
    version: 1.0.0
---
把中文源文与译文并排核对，找出段落数、链接、代码块和术语的漂移；脚本只报告，不自动改写译文。读完后，你能用一份输入、一个只读脚本和一组反例，区分“脚本完成检查”与“任务结论可信”。

仓库材料位于 `examples/skills/doc-translation-sync/`，包含 README、SKILL.md、fixtures、scripts、references、solution、validation 和 CC0 许可。所有数据均为合成。[下载完整 Skill 包 v1.0.0（ZIP）](/downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip) · [查看 SKILL.md](/downloads/skills/doc-translation-sync/SKILL.md)。

![助手对齐两列文档卡片，用连线标出缺失与错位，笔保持收起。](/illustrations/zh/f-translation-drift.webp)

## 何时用，何时不用

| 请求 | 预期处理 |
|---|---|
| 检查中文源文与英文译文是否漏同步，按四类差异报告，不改写。 | 触发，限定只读分析与报告 |
| 把这篇新文章翻成英文并覆盖旧文件。 | 不由本 Skill 执行 |
| 帮我同步文档。 | 先确认对象、范围和交付物 |

`fixtures/trigger-cases.json` 还提供显式调用及不相关请求。这些是作者设计的路由预期，不是实际触发率。概念与调用方式见[使用 Skill](/skills/use-a-skill/)。

## 最小示例

进入 `examples/skills/doc-translation-sync/`，先独立运行教学脚本：

```sh
python3 scripts/inspect.py
```

正例结构一致。`negative.json` 将两段合为一段、改链接、改代码并漏术语，预期报告四类漂移，但退出码仍为 0，表示检查完成而不是“没有漂移”。

脚本输出到标准输出，不安装 Skill、不改输入。退出 0 表示检查完成，退出 2 表示输入或执行错误；必须继续阅读报告，不能把退出 0 写成“没有问题”。

## 完整练习

阅读包内 `README.md`、`SKILL.md` 与 `references/format.md` 后，在支持的环境里确认 Skill 可用，再提出：

```text
$doc-translation-sync 对照 fixtures/positive.json 的中文源文、译文与术语表，报告段落、链接、代码块和术语漂移。保留原文，不生成替换稿。
只把报告和未确认项写到 my-output/report.md，保留输入、参考答案和校验脚本。
区分实际运行结果与建议执行的步骤，不把合成材料写成真实项目记录。
```

确定源文与译文的配对、版本和术语约定。输入没有修订号时标为未确认，不凭译文修改时间推断已同步。教学脚本只比较给定文本。

按段落计数、链接目标及重复次数、完整围栏代码块、术语存在性列差异。差异是复核候选，不自动等同翻译错误；本地化链接可能有意不同，真实项目应先确定映射。最终报告保留配对编号、规则、左右值和人工复核建议，不输出替换正文。

`solution/expected.json` 是本地脚本生成的样本参考，不是一次 Codex 对话。先独立完成，再逐项对照；不同措辞不必强求相同，证据、范围和状态不能丢。

## 失败样本与改写

**设计反例**：“段落数相同，所以译文完全同步；发现链接不同，我自动换掉了。”相同结构可以容纳完全相反的意思，链接也可能是有意本地化。

改写为：

```text
将结构检查与语义复核分开。列出链接的左右目标并标为待确认，保留输入。即使 aligned-structure，也需要人工检查否定词、范围、数字和源修订号，不自动替换文本。
```

逐条确认差异是否为授权的本地化变更；结构无漂移时仍核对否定词、数字、限定条件和版本。术语存在不代表每一处翻译都正确。

## 权限边界与失败恢复

只读输入、只交付差异报告，不写源文或译文，不自动修订术语，不把结构一致说成翻译正确。输入缺失或围栏不闭合时停止，不能将解析失败当成无漂移。

文件缺失、解析失败或范围不清时，先恢复原材料或补齐约定，再在自己的副本重跑；不要改校验器迎合结果。报告问题与检查失败分开，保留原始输入。练习重置时只清理自己创建的 `my-output/`。

## 怎么测试

在同一包目录运行：

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

2026-11-30 在 Python 3.12.11 / Darwin arm64 实际运行：默认脚本完成，退出 0；回归测试 `Ran 8 tests`、`OK`，退出 0。子进程以 Python `-O` 检查临时副本，并验证运行前后输入字节不变、连续报告一致。包内 `validation/run-output.json` 保存实际 stdout、stderr、退出码及输入哈希，`record.md` 解释覆盖范围。

回归覆盖四类漂移、重复链接、未闭合围栏与相反语义仍通过的盲点；不测翻译质量、真实模型触发或所有 Markdown/MDX 语法。

接着阅读 [scripts/ 与测试](/skills/scripts-and-tests/)、[Skill 安全与版本](/skills/security/)，或返回 [Skill 示例目录](/skills/examples/)。
