---
caseCategory: office
directoryOrder: 90
title: 把三个方案写成可追问的决策备忘录
description: 这页解决“方案材料都看了，推荐却只挑有利证据”的问题。
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 40
outputs: [markdown, csv]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 标准库参考实现、独立校验与设计失败样本已实跑；未经过读者实测、第二位人工复核或浏览器视觉验收。
  environment: Darwin arm64 / Python 3.12.11；离线标准库，不依赖特定 Codex 客户端。
  evidence:
    - label: 本页运行摘要与材料内记录
      href: /cases/decision-memo-from-options/#verification
assets:
  - path: /downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip
    purpose: 三个合成方案材料、参考备忘录、独立核对脚本与反例
    license: CC0-1.0
    version: 1.0.0
---

这页解决“方案材料都看了，推荐却只挑有利证据”的问题。读完后，你能够把三份合成方案放到同一标准下，写出带反对证据、风险和改变推荐条件的决策备忘录。

需要能向 Codex 提供本地材料；阅读和人工核对不要求编程，执行包内参考脚本需要 Python 3.10+。预计用时为编辑估算，未经读者计时。

![三个方案的证据放上同一架天平，推荐方案的风险仍被保留](/illustrations/zh/b-balanced-evidence.webp)

## 最小示例：推荐必须附带反对证据

> 有条件推荐 B：它满足预算、时限和导出要求，也支持轮值维护；但比 A 多花 1200 元、多等 3 天，续年价格未知，附件导出未实测。验证和报价确认完成前不付款。

这里的目标不是让推荐听起来坚定，而是让同事能追问“哪条材料支持它，什么变化会推翻它”。这是合成的办公协作方案练习，不是现实采购建议。

## 材料与统一比较口径

仓库材料目录：`examples/complete-workflows/creator/decision-memo-from-options/`。输入、文稿和代码全部为原创合成材料，按 CC0 1.0 公开；[下载完整练习包 v1.0.0（ZIP）](/downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip)，或只看 [README](/downloads/decision-memo-from-options/README.md)。

| 材料 | 用途 |
|---|---|
| `input/criteria.md` | 预算、时间、导出硬门槛，权限和轮值偏好 |
| `input/option-A.md` 至 `option-C.md` | 三份方案，每条证据有 A-1 等稳定编号 |
| `brief.md`、`prompts/` | 任务范围和三步提示词 |
| `solution/` | 参考矩阵、备忘录、固定编排脚本与模板 |
| `validation/` | 独立数值/来源检查、偏见反例、人工清单和记录 |

硬门槛是必须满足的条件：首年固定费用 ≤2400 元、搭建 ≤7 天、支持 CSV 导出。偏好是满足门槛后才比较的便利性：角色权限和轮值维护。不做没有依据的“综合 98 分”，也不把首年固定费说成长期总成本。

## 1. 先做矩阵，不急着推荐

```text
读取 brief.md 和 input/ 全部材料，不看 solution。
先做 matrix.csv：option,cost_cny,setup_days,csv_export,eligible,evidence。
三方案统一比较首年固定费用、搭建时间、CSV 导出；先判硬门槛再比偏好。
evidence 列保留各方案三条来源编号，用分号分隔；eligible 用 yes/no。
将结果放入新建的 my-output/，不改 input、solution、validation。
每个方案同时列支持与反对证据；未知写未知，不造评分或效率收益。
```

| 方案 | 首年固定费用 | 搭建时间 | 硬门槛 |
|---|---:|---:|---|
| A | 600 元 | 2 天 | 通过 |
| B | 1800 元 | 5 天 | 通过 |
| C | 3600 元 | 10 天 | 费用、时限均不通过 |

三者都声称支持 CSV 导出，但“支持”不等于附件完整性经过实测。引用必须指向文件和证据编号，例如 `input/option-B.md，B-3`；“据资料显示”不足以回查。

## 2. 把推荐、风险与暂停条件一起写

继续使用包内 `prompts/02-produce.md`：写 `memo.md`，包含推荐与条件、三方案正反比较、取舍、未知和下一步。

B 的权限和轮值维护符合本组偏好，但这不是已经测出的生产率提升。A 的低价和快搭建不能被省略；C 有细粒度权限，仍不能抵消超预算和超时。保留不被选中方案的真实优点，能暴露推荐依赖了哪些条件。

参考答案要求角色甲在 2026-06-10 前试导出附件，角色乙在采购前确认续年报价；完成前不付款。B 导出失败时暂停推荐，不默认 A 一定解决问题；预算收紧至 1000 元时，B 不再满足门槛，A 也要重新核对权限需求。

参考脚本只是把固定材料整理成示例答案，不是通用决策引擎；更换材料后不能照搬推荐 B。

## 3. 被说服型错误与改写

**设计反例，非模型实录**，见 `validation/failures/biased-memo.md`：

> 推荐 B。权限和轮值说明它最适合，A 功能少，C 价格高；采用 B 后必然提高效率，直接付款即可。

它没有把数字全算错，而是筛掉反对推荐的证据，把未知变成确定。即使对比表正确，这份文稿仍不合格。

改写：“有条件推荐 B，保留 A 的低价和快搭建优势，明确 B 的续年价格与附件风险，验证前不付款。”不能只在附录补几个来源编号，正文却继续声称 B 没有风险。

## 4. 核对与失败恢复

在材料目录运行：

```sh
python3 validation/check.py --output my-output
```

独立校验从原材料提取报价与天数，重判门槛，检查矩阵、来源编号及必要条件。负向测试保留正确矩阵、换入偏见备忘录，确认被拒绝。**出现全部编号不代表语义公正**，自动检查不能代替人工审读。

- [ ] 每条关键事实能回查三份材料，不补造收益或长期成本。
- [ ] 对推荐方案保留反对证据，对淘汰方案保留优势。
- [ ] 费用差 1800 − 600 = 1200 元；时差 5 − 2 = 3 天。
- [ ] 未知、确认责任、截止点与暂停条件齐全。
- [ ] 做一次反向阅读：如果我要反对 B，现有文稿是否如实提供证据？

门槛改动时先保留旧矩阵，再重新判定，不只改推荐句。来源冲突时列冲突并暂停确定推荐；校验失败时只修 `my-output/`，不更改原材料迎合结论。继续阅读[验证结果](/guide/quality/)，或回到[实战案例](/cases/)。

<a id="verification"></a>

## 运行记录与范围

2026-11-30，作者在 Darwin arm64 / Python 3.12.11 运行参考实现、`python3 validation/check.py` 和 `python3 validation/test_failures.py`，均退出 0。独立核对输出：

```text
CHECK PASS: A/B eligible; C excluded; evidence IDs and conditions present
```

失败样本中的校验或执行子命令按预期退出 1，测试脚本确认拒绝后退出 0。完整命令、原样输出和退出码见材料内 `validation/record.md`。输入 SHA-256 见 `validation/input-manifest.json`。

没有运行站点构建、真实客户端任务或读者计时；图表视觉、自然语言判断及插画待人工验收。脚本通过只覆盖本练习固定材料与约定结构。
