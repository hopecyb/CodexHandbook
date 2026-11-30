---
caseCategory: office
directoryOrder: 80
title: 先预览，再批量整理杂乱文档
description: 这页解决“一批文档命名、格式和字段都不一致，怎样整理而不丢原件”的问题。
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
      href: /cases/batch-clean-documents/#verification
assets:
  - path: /downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip
    purpose: 合成杂乱文档、预览与撤销脚本、参考结果和失败样本
    license: CC0-1.0
    version: 1.0.0
---

这页解决“一批文档命名、格式和字段都不一致，怎样整理而不丢原件”的问题。读完后，你能够先审预览，再把三份合成纯文本文档整理成规范副本与字段表，并撤销本次生成结果。

需要能向 Codex 提供本地材料；阅读和人工核对不要求编程，执行包内参考脚本需要 Python 3.10+。预计用时为编辑估算，未经读者计时。

![杂乱文档先经过预览闸门，再生成整齐副本，原件留在独立托盘](/illustrations/zh/b-document-preview-gate.webp)

## 与“整理文件”练习有什么不同

[整理文件，遇到重名怎么办](/guide/context/file-and-folder-context/#organize-files)练习目录上下文与重名处理。本页不再搬动一堆文件，而是处理**文件内部**的字段别名、日期格式与正文结构，同时输出可查来源的字段表。

范围是三份 UTF-8 纯文本，不包括 Word 样式、PDF 排版或扫描识别。文件名规范化只是交付的一部分，原 txt 始终保留。

## 最小示例与材料

`零散记录 甲.txt` 中的 `日期：2026/06/03`、`主题：选题会` 变为 `documents/2026-06-03_DOC-01.md`，字段表记录 `DOC-01,2026-06-03,选题会,角色甲`。正文只去外侧空白，不润色“确认两篇草稿”。

仓库材料目录：`examples/complete-workflows/creator/batch-clean-documents/`。所有人名位置都是合成角色，材料采用 CC0 1.0。[下载完整练习包 v1.0.0（ZIP）](/downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip)，或只看 [README](/downloads/batch-clean-documents/README.md)。

| 材料 | 内容 |
|---|---|
| `brief.md`、`input/rules.md` | 修改范围、字段别名、日期和命名规则 |
| `input/*.txt` | 三份命名和冒号不一致的合成文档 |
| `prompts/` | 先读、再预览与执行、最后核对 |
| `solution/clean.py`、`solution/preview.json`、`solution/reference/` | 标准库参考工具、预览与交付副本 |
| `validation/` | 独立预期值、输入哈希、失败/回退测试和记录 |

## 1. 预览必须先于执行

```text
读取 brief.md、input/rules.md 和三个 txt，不看 solution。
列出源名、目标名、编号、日期、标题、负责人和正文处理决定。
日期统一 YYYY-MM-DD；ID/编号、主题/标题、内容/正文按规则对应。
先输出 preview.json，不写最终文档，等待我核对三条映射。
缺字段、重复 ID、未知字段或非法日期就停止，不猜测。
原件不动，结果只能写到新建的 my-output/。
```

人工逐条检查目标名和日期，也要看正文是否被意外删改。预览不只是“将处理 3 个文件”的计数。包内 `prompts/02-produce.md` 要求此处停下来确认，而不是一条指令把预览和执行自动连在一起。

参考工具的预览命令如下。在材料目录运行，需要 Python 3.10+：

```sh
python3 solution/clean.py preview --plan preview.json
```

它不生成最终文档；预览包含源文件 SHA-256（用于检查字节是否改变的指纹）以及完整字段。已有同名预览时拒绝覆盖，复查后选新名字。

## 2. 确认后生成副本和字段表

确认预览之后，再单独运行：

```sh
python3 solution/clean.py apply --plan preview.json --output my-output
python3 validation/check.py --output my-output
```

交付包括三份 `documents/*.md`、`fields.csv`、`execution.json`。工具重读原件，将完整预览与当前内容比较；输入变化或预览被手改就停止。输出目录必须不存在，已有目录时不覆盖、不自动追加后缀。

独立校验器不调用清洗函数，用固定的三组预期值检查命名、正文、字段和原件哈希。人工再打开三份文档：编号、日期和负责人必须与原件一一对应。文件数正确不代表内容正确。

## 3. 错误示例与改写

**设计反例**：“把所有文档改成一个格式，重名覆盖，缺负责人你补一个。”这会混淆同名与同内容，也会编造记录。

改写：“字段缺失时列问题，不补人名；先审三条映射；新目录已有就停止。保留原件，在副本上统一结构。”负向测试实际覆盖了过期预览、改动后的预览、重复执行和编辑后的撤销；它不是模型对话实录。

## 4. 怎样撤销而不丢后续修改

仅撤销未改动的本次生成结果：

```sh
python3 solution/clean.py rollback --output my-output
```

撤销会删除**整个本次产物目录**，原件保持原状；执行前确认交付是否还需要，必要时另存副本。工具会核对执行清单、文件哈希和额外文件/目录。结果被编辑、原件变化或目录多了文件时拒绝删除，保留现场供人工检查，不强行清理。

| 现象 | 下一步 |
|---|---|
| 输入改变，预览过期 | 阅读差异，用新预览名重新生成并确认 |
| 输出已存在 | 保留旧目录，改用新的空目标路径 |
| 缺字段或重复 ID | 回到原资料核对，不修改校验器绕过 |
| 撤销拒绝 | 查看执行清单和后续改动，另存需保留内容，再人工决定 |

- [ ] 人工确认三条预览，而非仅确认数量。
- [ ] 三份文档和字段表逐项对应，正文没有被改写。
- [ ] 输入哈希不变，执行清单可追踪来源。
- [ ] 在临时副本测试拒绝与撤销；最终交付目录仍保留。

继续阅读[验证结果](/guide/quality/)。本例的回退来自“不改原件”，不是承诺能恢复任意已经覆盖的文件。

<a id="verification"></a>

## 运行记录与范围

2026-11-30，作者在 Darwin arm64 / Python 3.12.11 运行参考实现、`python3 validation/check.py` 和 `python3 validation/test_failures.py`，均退出 0。独立核对输出：

```text
CHECK PASS: 3 names, bodies, fields; input hashes unchanged
```

失败样本中的校验或执行子命令按预期退出 1，测试脚本确认拒绝后退出 0。完整命令、原样输出和退出码见材料内 `validation/record.md`。输入 SHA-256 见 `validation/input-manifest.json`。

没有运行站点构建、真实客户端任务或读者计时；图表视觉、自然语言判断及插画待人工验收。脚本通过只覆盖本练习固定材料与约定结构。
