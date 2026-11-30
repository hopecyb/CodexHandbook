---
title: PDF 与文档
description: 让 Codex 读取、摘要或生成 PDF 类文档时的范围、工具与验收要点。
contentType: guide
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: macOS arm64，Python 3.12.14、Poppler 26.11.0、pdfplumber 0.11.9。
  summary: 已渲染两份合成样本的全部四页，核对三条引文、跨页位置和图片缺损区；不是对其他 PDF 或任何客户端识别率的测试。
  evidence:
    - label: 样本制作、逐页渲染与提取记录
      href: /downloads/pdf-change-review/validation/record.md
assets:
  - path: /downloads/pdf-change-review/pdf-change-review-1.0.0.zip
    purpose: 两版虚构交接须知、空白核对单、逐条参考答案与实测材料
    license: CC0-1.0（原创材料）；OFL-1.1（嵌入字体）
    version: 1.0.0
sidebar:
  order: 30
---

PDF 常用于规范、论文、扫描件与导出报告。与纯文本不同，PDF **结构复杂、体积大、不易 diff**，需要单独约定任务方式。

把 PDF 交给 Codex 时，最常见的问题是结构理解不完整，或者你给的范围太大。

## 本页内容

- 如何让 Agent 正确「读」PDF 内容
- [拿两份 PDF 做一次逐条核对](#pdf-change-review)
- 生成或修改 PDF 时的格式与路径约定
- 验收时如何避免「看起来有文件其实打不开」

## 为什么 PDF 特别容易出问题

PDF 比文本文件更麻烦，因为它可能同时包含：

- 扫描图像
- 多栏排版
- 页眉页脚
- 表格
- 图片和文字混排

所以越是说清“看哪一段、要什么结果”，效果通常越稳。

## 读取 PDF

### 推荐做法

1. **指明文件路径**：`docs/spec.pdf` 或 @ 引用（视客户端支持）
2. **说明要什么**：摘要、对照某章节、提取表格数据
3. **页码或章节**：长文档限定范围，节省上下文
4. **敏感内容**：合同、身份证扫描等走 [敏感上下文](/guide/context/sensitive-context/) 流程

### 限制

- 扫描版 PDF 可能需 OCR，结果有误需人工抽查
- 复杂版式、多栏、脚注易丢结构
- 超大 PDF 不要整份塞进一次任务，分段处理，或者先转成 Markdown 提纲

<span id="pdf-change-review"></span>

## 两版 PDF，哪些条款真的变了？

布展前，你收到了两个版本的《展品交接须知》。接件人要知道的是“工作日历和箱签要不要改”，不是两份各自通顺的摘要。用[离线练习包](/downloads/pdf-change-review/pdf-change-review-1.0.0.zip)做一张三行核对单；活动和资料都是虚构的。

<figure class="workshop-illustration">
  <img src="/illustrations/zh/pdf-change-review.webp" srcset="/illustrations/zh/pdf-change-review-560.webp 560w, /illustrations/zh/pdf-change-review.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="两版校样并排，标记落在不同页，放大镜下是一处不清晰的印痕。" loading="lazy" decoding="async">
  <figcaption>先找同一条，再比文字；图示不是练习原件，判断和引文请以两份 PDF 为准。</figcaption>
</figure>

1. **认版本。** 并排打开 [清样 A（旧）](/downloads/pdf-change-review/input/old.pdf) 与 [清样 B（新）](/downloads/pdf-change-review/input/new.pdf)，各 2 页。复制[空白核对单](/downloads/pdf-change-review/starter/review.md)，只查第一至第三条，不把版标、页脚当作条款。
2. **按条号找，不按页硬对。** 抄下旧版页码和原句，再到新版找同一条。旧第 1 页某句消失时，先翻新第 2 页。原句一字未动，改的就是页码引用，不是接件做法。
3. **回到纸面。** 在新版第 2 页放大“第三条　签收”。标题可以选中，正文是图片；只抄看得清的字，在缺损处加方括号。提取工具没读到，不等于这条被删了，旧版的数也不能替新版作答。

```text
核对 input/old.pdf 和 input/new.pdf，只填我的核对单，不改原件。
每条给出旧页码＋原句、新页码＋原句、判断（内容改变／只换页／待核实）和影响。
先按条号找对应处，再看实际页面；辨不清的地方标出缺口，说明还要哪份材料。
用两句话告诉接件人：现在改什么，什么要等确认。
```

**验收：** 遮住“判断”列，另一位读者能凭两处页码独立复核吗？第一条应能指出日期变了而时刻未变；第二条要找齐两处相同的原句；第三条要指出缺的是哪个字段、该向谁要清晰原件。写完再看[逐条参考答案](/downloads/pdf-change-review/solution/review.md)和[四页实测记录](/downloads/pdf-change-review/validation/record.md)。这张表只回答纸面上能证实的差异，不判断真实合同的效力。

## 常见误会

### 1. 把整份 PDF 丢进去，也不一定能稳定提炼出重点

如果 PDF 很长、结构复杂、还混着扫描页，更稳的做法仍然是：

- 指定范围
- 指定任务
- 分段处理

### 2. 扫描版 PDF 和普通文本 PDF 差很多

扫描版往往要先靠 OCR，OCR 一错，后面的摘要、提取和判断都可能跟着歪。

### 3. 生成出一个 PDF 文件，不等于已经完成

你还得确认：

- 能不能打开
- 文字有没有乱码
- 页数、目录、表格是不是对的
- 中文字体有没有真的嵌进去

## 生成或更新 PDF

| 方式 | 适用 |
|---|---|
| 从 Markdown/LaTeX 编译 | 技术文档、报告（可复现） |
| 从 HTML 打印 | 简单版式 |
| 库生成（如 reportlab） | 程序化票据、标签 |

在 prompt 中写清：

- 输出路径与文件名
- 页面尺寸、语言、字体要求（中文 PDF 特别注意字体嵌入）
- 是否提交 Git（大二进制常用 artifact 或 release）

## 可以直接套用的写法

可以直接这样提：

```text
请只阅读 `docs/spec.pdf` 的第 12-18 页，提取其中的验收标准。
不要总结整份文档。
如果 OCR 或版式识别不确定，请明确标出来。
```

## 与仓库策略

- 大二进制 PDF 考虑 **Git LFS** 或不进仓库
- diff 不可读时，验收靠**打开文件** + 对照 [验证产物](/guide/quality/verify-artifacts/)
- 生成物列表见 [生成物验收](/guide/files-and-artifacts/generated-artifacts/)

## 常见错误

- 要求「改 PDF 里一个字」却不提供可编辑源文件（`.md` / `.tex`）
- 把机密 PDF 放进公共仓库再让 Cloud 处理
- 未打开验收，仅看「文件存在」

## 验收清单

- [ ] PDF 在目标阅读器/打印环境可打开
- [ ] 页数、目录、关键表格与预期一致
- [ ] 仓库体积与 LFS 策略符合团队规范

处理 PDF 时，范围越清楚越稳。生成 PDF 后，也别只看文件在不在，还要确认能正常打开，而且内容真的对。
