---
caseCategory: development
casePreparation: own-input
directoryOrder: 70
contentType: case
outputs: [markdown]
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "OpenAI Developers' current Codex use cases still include \"Review GitHub pull requests,\" emphasizing catching regressions and potential issues before human review; this page only requires structured diff review with P0/P1 and file paths—not dependent on a specific UI or fixed command."
  checkedAt: "2026-07-26"
title: Review a PR
description: Use Codex for structured diff review before merge.
locale: en
source_locale: zh-CN
source_revision: '632adcb'
translation_status: reviewed
translated_at: 2026-07-26
reviewed_at: "2026-11-30"
---


## Meta information

| Field | Content |
|---|---|
| Audience | Developers / teams |
| Client | CLI / IDE / Cloud |
| Estimated time | 20–40 minutes |

## 1. Goal and background

**Goal:** Before merge, catch scope creep, security risks, and test gaps.

**Success criteria:** Review output traces to specific files/lines; P0 items handled or merge blocked.

## 2. Recommended prompt

```text
First confirm this PR’s actual target branch. Review only the committed changes from its merge base with the current branch to HEAD. Exclude local uncommitted changes and do not edit code:
1. Does it exceed issue scope?
2. Obvious security risks (secrets, injection, permissions)?
3. Missing tests or docs?
Output checklist with P0/P1, include file paths.
```

## 3. Team capture

- After installing the [review Skill from this handbook](/en/skills/examples/review-skill/), call `$scoped-review` explicitly and name the PR’s actual target branch. Use `main` only if it is the target.
- CI integration: [Code review automation](/en/guide/developer-platform/ci-cd/code-review-automation/)

## 4. Related

- [Review template](/en/prompts/templates/review/)
- [Review before merge](/en/cases/workflows/review-before-merge/)
