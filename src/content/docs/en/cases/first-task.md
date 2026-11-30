---
caseCategory: office
directoryOrder: 120
contentType: case
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "This page is a low-risk introductory exercise within the handbook: limited to editing one file, no network access, requiring you to read the diff and check each acceptance criterion. Related prerequisite chapters (installation, practice project, verification) have been cross-checked; content does not depend on specific product version details."
  checkedAt: "2026-07-26"
title: First task
description: Complete a small change with a clear prompt and learn how to review results.
locale: en
source_locale: zh-CN
source_revision: '5d823cf'
translation_status: reviewed
translated_at: 2026-07-26
reviewed_at: "2026-11-30"
---


The example below assumes the **Desktop App** by default; CLI/IDE can use the same prompt.

## Meta information

| Field | Content |
|---|---|
| Audience | Beginners |
| Client | Desktop App (recommended) |
| Estimated time | 15–20 minutes |

## 1. Goal and background

**Goal:** Complete a safe file edit in a practice project.

**Success criteria:** Only the specified file is modified, the result matches the acceptance description, and you can read the diff.

## 2. Preparation

- Client installed and signed in
- Open a disposable practice folder and check that it contains `hello.md`. This is the only file you are authorizing Codex to edit.

## 3. Recommended prompt

```text
Goal: Append a section "Today's practice" at the end of hello.md with a three-item bullet list.
Constraints: Only modify hello.md; do not delete existing content; do not run network requests.
Acceptance: The heading and exactly three list items appear at the end of the file.
If information is insufficient, ask me first; do not guess.
```

## 4. Execution and review

1. Before sending the task, check the working directory and filename. Keep the original text for comparison.
2. An ordinary write may go ahead without a prompt. If a request does appear, check that it covers only this exercise. See [Approvals and sandbox](/en/guide/cli/approvals-and-sandbox/) for the different modes.
3. Compare before and after: only `hello.md` should have changed. Its original text should still be there, followed by the requested heading and exactly three list items.

## 5. Next steps

- [Prompt basics](/en/prompts/basics/)
- [Verification](/en/guide/quality/)
- [Start here](/en/guide/start-here/)
