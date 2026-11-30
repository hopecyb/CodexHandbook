---
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: macOS arm64 / Python 3.12.11；随包本地样本。
  summary: 固定样本共 4 项；检查承诺、提议、负责人和期限，不评价自由措辞。
  evidence:
    - label: 样本、验收口径与复跑方法
      href: /downloads/meeting-actions/README.md
assets:
  - path: /downloads/meeting-actions/meeting-actions-1.0.0.zip
    purpose: 会议原话、行动项空表、参考答案与字段检查
    license: CC0-1.0
    version: 1.0.0
title: 产物优先
description: 先约定最终产物形态与路径，再反推步骤——适合文档、配置、报表等交付物。
---

**产物优先**是先把交付物的形态和位置说明白，再让 Codex 反推步骤。它适合 Markdown 文档、OpenAPI、迁移脚本、幻灯片大纲这类输出明确的任务，也可以和 [规格驱动](/cases/workflows/specification-driven-work/) 配合使用。

## 这页重点

- 如何描述产物结构而非过程细节
- 多文件产物的一致性检查
- 与 [文件与产物](/guide/files-and-artifacts/) 能力对齐

<span id="meeting-actions"></span>

## 把会议记录变成可以跟进的行动项

会后发给同事的表，要能区分“我负责”和“可以问问他”。[下载会议行动项练习包（ZIP）](/downloads/meeting-actions/meeting-actions-1.0.0.zip)，解压后把 `starter/notes.md` 里的 5 句会议记录交给 Codex。表中使用三种固定状态：`已承诺`、`提议`、`待确认`。

<figure class="workshop-illustration">
  <img src="/illustrations/zh/meeting-actions.webp" srcset="/illustrations/zh/meeting-actions-560.webp 560w, /illustrations/zh/meeting-actions.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="会议桌旁有一把空椅；桌上分别放着有人落笔的任务卡和仍待认领的便条。" loading="lazy" decoding="async">
  <figcaption>记录谁说了什么，再决定这是一项承诺、一条建议，还是一件待确认的事。</figcaption>
</figure>

```text
按 starter/actions-template.csv 的表头把会议记录整理为 my-actions.csv，不改原稿。每项写清事项、状态（沿用 README.md 的三种状态原文）、负责人、期限、原句编号和原话，再写下一步怎么跟进。没有确定的人或时间就填“未定”，不要把提出建议的人当执行人。保留材料的简体中文表头、状态和逐字引文，不做字形转换。确定的期限用 YYYY-MM-DD HH:MM。
```

**验收时别只数行。** M02 里方晴既接了报名页文案，也给了截止时间；M05 里周禾答应复核路线图，却没有给日期。这两行都属于承诺，只有第一行能填期限。再检查两行：M03 是提议，M04 中被提到的林舟并未接活。

先用自己的话读一遍输出，再对照 `solution/actions.csv`，或请 Codex 在练习包里运行 `python3 scripts/check.py my-actions.csv` 核对四条引用和关键字段。下一步可做[交付判断题](/guide/quality/definition-of-done/#delivery-verdict)。

## 最小可用做法

```text
目标产物：
- docs/api/auth.md（含 3 个小节：概述、端点、错误码）
- 风格与 @docs/api/users.md 一致

先输出目录大纲与每节要点，不要写全文；
我确认后再生成，并自检内部链接是否有效。
```

## 推荐工作流

```text
定义产物清单（路径 + 格式 + 样例引用）
    → 大纲或骨架文件
    → 人工确认
    → 填充内容 + 交叉链接
    → 验证（lint、链接检查、预览）
```

可视化产物可要求截图或预览说明，见 [验证产物](/guide/quality/verify-artifacts/)。

## 常见错误

- 产物路径与仓库约定不一致（放错目录）
- 只生成单文件，忽略导航与 index 更新
- 未对照样例，风格割裂
- 二进制产物（pptx/docx）未说明如何人工打开验收

## 安全边界

- 生成物若含第三方版权内容，需人工合规检查
- 不要覆盖生产配置路径，先在分支或 `draft/` 下产出

## 验收清单

- [ ] 所有声明的文件存在且可打开
- [ ] 格式与引用样例一致
- [ ] 链接/目录/Frontmatter 有效
- [ ] 符合 [定义完成](/prompts/define-done/)
