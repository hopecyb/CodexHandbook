---
caseCategory: creation
directoryOrder: 85
contentType: case
level: beginner
audiences: [creator, team]
outputs: [markdown]
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: 按七段合成材料逐格核对作者答案。未测试模型输出或独立读者完成率。
assets:
  - path: /downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip
    purpose: 三份带日期的合成资料摘录、六格空表、作者答案与复核说明
    license: CC0-1.0
    version: 1.0.0
title: 案例：竞品功能对比表
description: 用两款虚构产品练习逐格引用：比较评论、版本历史和导出方式，把有依据的结论与待确认项分开。
---

团队要选任务工具，先问了三个问题：访客能评论吗？旧版本保留几天？任务清单能直接导出 CSV 吗？你要交付的不是产品排名，而是一张 **2 款产品 × 3 个问题**的表，让同事能核对每个回答，也知道哪些事还得问供应方。

[下载离线练习包（ZIP）](/downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip) · [查看资料摘录](/downloads/competitive-feature-matrix/starter/sources.md) · [查看空表](/downloads/competitive-feature-matrix/starter/matrix.md)

## 1. 准备自己的工作表

解压后把 `starter/` 复制为新的 `work/`，只打开 `work/`。里面有 `sources.md`（三份文档、七段编号摘录）和 `matrix.md`（空表）。先别看作者答案。你可以用文本编辑器手填，也可以让 Codex 协助；主练习不需要联网。

资料截至 2026-11-30，仅比较虚构的**纸桥 2.0 团队版**与**页舟 3.1 团队版**。把“日期较新”“格式可以转换”当成推断线索，不当成产品承诺。

## 2. 先填一格，再用同一标准填其余五格

例如，Q1 同时说明了访客可以评论、不可编辑正文。纸桥的第一格可以写成 **“已确认：受邀访客可以评论，不能改任务正文 [Q1]”**。若写成“访客能编辑任务”，即使引用的编号正确，结论仍然错了。

| 遇到的证据 | 单元格怎么写 |
|---|---|
| 同一版本和角色有明确原句 | 写“已确认”，给出是、否或数值，附原句编号及必要限定 |
| 两份资料对同一问题给出不同答案 | 写“资料冲突，待确认”，并列两说和两个编号，不按文档日期猜哪条生效 |
| 材料提到了相关功能，但没有回答这个问题 | 写“资料不足，待确认”，指出缺哪项信息，并引用最接近的段落 |

在 `work/` 中可以这样交代任务：

```text
只读 sources.md，只填写 matrix.md。比较纸桥 2.0 与页舟 3.1 的团队版，不联网，不读作者答案。
逐格写状态、结论或缺口、段落编号。保留访客/管理员、直接导出等限定。
如有冲突，列出相反的两条原句及编号；没有天数就不要补数字。
在表后对每个待确认项写一个能向供应方核实的具体问题。
```

## 3. 交付前沿着引用倒查一遍

从自己表里的六格出发，逐个找回 `sources.md` 的原句。重点看：恢复旧版本能否证明保留天数？“只提供 XLSX”和“文档没提 CSV”支持的是不是同一种结论？同一版本的两份说明互相冲突时，是否保留了双方证据？

再打开[作者参考表与逐格说明](/downloads/competitive-feature-matrix/solution/matrix.md)。应有 **4 格已确认、1 格资料冲突、1 格资料不足**。数量对了还不算完成：每格的结论都要被它所引的段落支持，两处待确认都要有具体追问。发现自己把缺失写成“不支持”时，只改这一格，并写明原句实际证明了什么。

最终保留你自己的 `work/matrix.md`，不要交作者答案。这个练习核对的是引用和推断，不评选哪款产品更好。

## 选做：换成真实产品

固定版本、套餐、角色和查阅日期，用官方来源替换合成摘录，给每一段保留网址和章节名。把团队内部试用观察与公开文档分开记；联系厂商前保留待确认项，不先补成确定结论。需要可复用的证据表时，参考[带来源的研究 Skill](/skills/examples/research-skill/)和[验证来源](/guide/quality/validate-sources/)。
