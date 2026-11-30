---
caseCategory: office
directoryOrder: 70
title: 把月度数据变成图表与一句话结论
description: 这页解决“数字算对了，图和结论却让人误会”的问题。
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 35
outputs: [markdown, csv, svg]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 标准库参考实现、独立校验与设计失败样本已实跑；未经过读者实测、第二位人工复核或浏览器视觉验收。
  environment: Darwin arm64 / Python 3.12.11；离线标准库，不依赖特定 Codex 客户端。
  evidence:
    - label: 本页运行摘要与材料内记录
      href: /cases/turn-data-into-charts/#verification
assets:
  - path: /downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip
    purpose: 月度合成数据、参考图表、独立核对脚本与失败样本
    license: CC0-1.0
    version: 1.0.0
---

这页解决“数字算对了，图和结论却让人误会”的问题。读完后，你能够把六个月的合成数据做成一张图和一句可核对的结论，而不把次数写成人数、不把相关变化写成原因。

需要能向 Codex 提供本地材料；阅读和人工核对不要求编程，执行包内参考脚本需要 Python 3.10+。预计用时为编辑估算，未经读者计时。

![六根柱从同一条零基线升起，放大镜把柱高与原始数据逐项对照](/illustrations/zh/b-chart-zero-baseline.webp)

## 先看最小结果

输入是六个完整自然月，浏览次数依次为 1200、1500、1350、1800、1650、2100。最小结论是：

> 2026 年 6 月总浏览次数为 2100 次，比 1 月增加 900 次（75%），期间并非逐月上涨。

这不是六个月合计，也不是每篇内容表现。字典说明：当月总浏览次数可能来自往期发布内容，不能用总次数除以当月发布篇数来评价单篇质量。

## 材料与交付

仓库材料目录：`examples/complete-workflows/creator/turn-data-into-charts/`。打开该目录，阅读 `README.md` 和 `brief.md`。材料按 CC0 1.0 公开，全部为合成数据；[下载完整练习包 v1.0.0（ZIP）](/downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip)，或只看 [README](/downloads/turn-data-into-charts/README.md)。

| 目录或文件 | 用途 |
|---|---|
| `input/monthly.csv`、`input/data-dictionary.md` | 六个月原表、口径与图表约束 |
| `prompts/01-inspect.md` 至 `03-verify.md` | 读材料、制作、独立核对三步任务 |
| `solution/` | 标准库生成器、参考图、数据 CSV 和汇报页 |
| `validation/` | 独立校验、失败测试、输入哈希、人工清单和运行记录 |

最终产物为 `my-output/chart.svg`、`chart-data.csv`、`report.md`。SVG 是可在浏览器离线打开的矢量图；本例不安装绘图库、不访问网络。图中月份和数值为精确生成的教学产物，不是概念插画。

## 1. 先选图，再约定坐标

单系列月度总量可用柱形图比较高低，折线图也能表达时间趋势；本练习统一用柱形图，方便逐根对照。月份不是整体份额，不用饼图。发布篇数与浏览次数单位不同，不放在同一纵轴上，也不靠双轴放大关联。

纵轴从 0 到 2400 次，每格 600 次；横轴按 1—6 月排序。每根柱顶标原值，标题说明时间和口径。这个上限适用于当前样本，换数据后必须重新检查是否超出画布。

将最小任务交给 Codex：

```text
读取 brief.md、input/monthly.csv 和 input/data-dictionary.md，不看 solution。
先列月份、单位、缺失与重复检查，说明为何用柱形图。
写入新建的 my-output/：chart.svg、chart-data.csv、report.md。
纵轴从 0 开始，上限 2400、间隔 600；每柱标原值。
只写一句数据支持的结论，附来源和口径，不写增长原因。
不改 input、solution、validation；发现冲突先报告。
```

完整过程使用 `prompts/` 三段提示词。先让它确认读到六行数据，再生成图表；不要先给结论，再让它寻找“证明”。

## 2. 独立核对图、表与结论

在材料目录运行：

```sh
python3 validation/check.py --output my-output
```

校验器不导入生成函数，独立读原表、检查 CSV、解析 SVG 柱高和基线，并核对结论中的关键数。它针对本练习固定格式，不是任意 SVG 的通用审图工具。

手工再算：2100 − 1200 = 900；900 ÷ 1200 = 75%。3 月比 2 月少 150，5 月比 4 月少 150，因此“连续上涨”不成立。浏览次数不等于去重人数，数据也没有解释变化的原因。

## 3. 错误示例与改写

**设计反例，不是模型实录**：“从 600 开始画柱形图，让增长更明显；结论写每月持续增长，证明内容质量提高。”

改写：“柱形基线恢复为 0，保留所有月份；只比较首末月，明确中间存在回落，不解释原因。”负向测试在临时副本把柱高减掉相当于 600 次的长度，确认校验器拒绝。详见 `validation/failure.md`。

## 4. 失败恢复与交付清单

| 现象 | 恢复动作 |
|---|---|
| 找不到输入 | 回到材料目录确认文件存在，不让模型编造六个月数据 |
| 中文乱码或图像裁切 | 用浏览器打开 SVG 检查本地字体、标签位置；仅修生成副本 |
| 数值相同但图形误导 | 同时核对零基线、柱高、刻度与标签，重新生成图 |
| 校验失败 | 对照错误修复 my-output，不改原表或校验器 |

- [ ] 六个月齐全，图表 CSV 与原表逐项一致。
- [ ] 柱形从零起画，单位是次数，浏览器可读。
- [ ] 结论包含比较基期，未声称连续增长、去重人数或原因。
- [ ] 运行记录与人工审读分开保存；原输入哈希不变。

需要重做时保留旧 `my-output/` 作为对照，在新目录生成，不覆盖原表。继续阅读[销售周报案例](/cases/analyze-a-spreadsheet/)理解清洗与汇总；本页专注图表表达，不重复交易清洗流程。

<a id="verification"></a>

## 运行记录与范围

2026-11-30，作者在 Darwin arm64 / Python 3.12.11 运行参考实现、`python3 validation/check.py` 和 `python3 validation/test_failures.py`，均退出 0。独立核对输出：

```text
CHECK PASS: 6 bars; zero baseline; 900 / 1200 = 75%
```

失败样本中的校验或执行子命令按预期退出 1，测试脚本确认拒绝后退出 0。完整命令、原样输出和退出码见材料内 `validation/record.md`。输入 SHA-256 见 `validation/input-manifest.json`。

没有运行站点构建、真实客户端任务或读者计时；图表视觉、自然语言判断及插画待人工验收。脚本通过只覆盖本练习固定材料与约定结构。
