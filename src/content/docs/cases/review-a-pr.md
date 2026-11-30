---
caseCategory: development
casePreparation: own-input
directoryOrder: 70
contentType: case
outputs: [markdown]
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "OpenAI Developers 当前 Codex use cases 仍包含“Review GitHub pull requests”，强调在人工审查前捕捉回归与潜在问题；本页示例仅要求对 diff 做结构化审查、输出 P0/P1 与文件路径，不依赖特定界面或固定命令。"
  checkedAt: "2026-07-26"
title: 审查 PR
description: 合并前用 Codex 做结构化 diff 审查。
---

## 元信息

| 字段 | 内容 |
|---|---|
| 适用读者 | 开发者 / 团队 |
| 客户端 | CLI / IDE / Cloud |
| 预估耗时 | 20–40 分钟 |

## 1. 目标与背景

**目标：** 在合并前发现范围蔓延、安全风险与测试缺口。

**成功标准：** 审查输出可追溯到具体文件/行，P0 已处理或阻断合并。

## 2. 推荐提示词

```text
先确认这个 PR 的实际目标分支，以它与当前分支的共同祖先为基线，只审查到 HEAD 的提交差异（不混入本地未提交改动，也不改文件）：
1. 是否超出 issue 范围
2. 是否有明显安全风险（密钥、注入、权限）
3. 是否缺测试或文档
输出 checklist，标 P0/P1，附文件路径。
```

## 3. 团队沉淀

- 使用本站的[审查 Skill 教学包](/skills/examples/review-skill/)时，安装后显式调用 `$scoped-review`，并写明 PR 的目标分支；目标不是 `main` 就使用实际分支。
- CI 集成见 [代码审查自动化](/guide/developer-platform/ci-cd/code-review-automation/)

## 4. 相关

- [审查模板](/prompts/templates/review/)
- [合并前审查](/cases/workflows/review-before-merge/)
