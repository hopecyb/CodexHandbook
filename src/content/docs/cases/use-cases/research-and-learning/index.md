---
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: macOS arm64 / Python 3.12.11；随包本地样本。
  summary: 固定样本中按编号核对 20 条反馈与 14 位不同用户，不推断总体或技术根因。
  evidence:
    - label: 样本、验收口径与复跑方法
      href: /downloads/feedback-evidence/README.md
assets:
  - path: /downloads/feedback-evidence/feedback-evidence-1.0.0.zip
    purpose: 20 条反馈、空表、分组答案与核对脚本
    license: CC0-1.0
    version: 1.0.0
title: 研究与学习
description: 带来源的调研、对比和学习型案例入口，重点看检索、引用和结论边界。
---

研究类任务和普通“问答”最大的区别是：

> **你不只是想要一个答案，还想知道这个答案是怎么来的、靠不靠谱。**

## 本组入口

- [竞品功能对比表](/cases/use-cases/research-and-learning/competitive-feature-matrix/)：下载两款虚构产品的资料和空表，填完六格，再用原句核对结论。

<span id="feedback-evidence"></span>

## 把 20 条用户反馈整理成问题表

“上传卡在最后”和“付款卡在等待人工核对”都用了“卡”，该算同一个问题吗？[下载用户反馈练习包（ZIP）](/downloads/feedback-evidence/feedback-evidence-1.0.0.zip)。输入是 `starter/feedback.csv`：每条有反馈编号、用户编号和原话。输出是一张能顺着编号找回原话的问题表。

<figure class="workshop-illustration">
  <img src="/illustrations/zh/feedback-evidence.webp" srcset="/illustrations/zh/feedback-evidence-560.webp 560w, /illustrations/zh/feedback-evidence.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="多张带相同印记的反馈被夹在一起，一张印记独特的便条也单独保留。" loading="lazy" decoding="async">
  <figcaption>同一个人可以写多条反馈；只出现一次的意见也要留得住、查得到。</figcaption>
</figure>

```text
按 starter/issues-template.csv 的表头把 starter/feedback.csv 整理为 my-issues.csv。按具体环节和现象归组，每条反馈只归一个主问题。分开写反馈条数和组内独立用户数，列全反馈编号（空格分隔），为每组摘一条原话并注明编号。只有一人提的也保留，把未证实的原因改写成要核实的问题。沿用原表的简体中文列名，逐字引用，不转换引文字形。另报全表去重人数。
```

**怎样查账：** F01、F08 是同一人两次报告上传问题，计 2 条、1 人；F02 讲的是付款，不归入上传问题。F06 只有一人反馈，却关系到读屏用户能否找到入口，别用“其他”盖过去。

与 `solution/issues.csv` 对照：6 个问题共 20 条反馈，全表 14 位独立用户。按组加人数会得到 15，因为 U03 出现在两组。用 `python3 scripts/check.py my-issues.csv` 检查每个编号是否恰好用过一次、引文是否逐字相符；问题严重不严重，仍要另外判断。

## 这组重点

- 怎样要求来源和引用
- 怎样把“我觉得”变成“我查到的证据”
- 怎样限制结论别超出资料本身能支持的范围
