---
title: Run your first task
description: Complete a small change with a clear prompt.
locale: en
source_locale: zh-CN
source_revision: 'ab5f749'
translation_status: reviewed
translated_at: 2026-07-26
reviewed_at: "2026-11-30"
sidebar:
  order: 80
legacyVerification:
  status: verified
  products: App / CLI / IDE
  basis: Cross-checked against this handbook’s verified prompt basics, result review, undo and recovery, and practice-project chapters. This page covers a small, checkable, reversible first exercise.
  checkedAt: '2026-07-26'
---

The example below defaults to the **desktop App**; CLI/IDE can use the same prompt.

Many people try to make Codex “build a full website” or “refactor the whole project” on the first run. That often goes out of control quickly.

A small first task is safer. Completing the full loop once matters more than starting big.

## Why keep the first task this small

A good first task usually meets all three:

- Small change scope
- Result you can check at a glance
- Easy to undo if something goes wrong

So this page uses a tiny practice example.

## Example task

Open the practice directory and make sure its `hello.md` is a copy you are willing to change. Do this before sending the task below, not when an approval prompt appears.

```text
Goal: Append a section "Today's practice" at the end of hello.md with a three-item bullet list.
Constraints: Only modify hello.md; do not delete existing content; do not make network requests.
Acceptance: The file ends with that heading and exactly three list items.
If information is missing, ask me first—do not guess.
```

## What each part of the prompt does

This prompt separates several critical pieces:

- **Goal**: what to do
- **Constraints**: what must not be changed
- **Acceptance**: how to know it is done
- **Ask me first if information is missing**: stop it from guessing

This is not a fixed template—it just makes the parts that are easiest to leave vague explicit.

## Common misconceptions

### 1. A bigger first task teaches you more

The first run is about completing the full loop, not doing the biggest possible job.

### 2. Once the prompt is written, let it improvise

On the first task, watch three things:

- Whether scope stays within bounds
- Whether it is editing the files you named
- Whether the result matches acceptance

### 3. If it gets the first task wrong, I must be doing it wrong

The first task is supposed to include:

- Spotting what went wrong
- Pointing out the problem
- Knowing how to roll it back

## While it runs

Ordinary writes in the workspace may go ahead without a prompt, depending on permissions and organizational policy. If prompted, approve only actions that fit this one-file exercise. Even if there is no prompt, open the file afterward and inspect the diff. See [Approvals and sandbox](/en/guide/cli/approvals-and-sandbox/) and [Review the result](/en/guide/getting-started/review-the-result/).

## What to check when it finishes

Focus on three things:

1. Did it only change `hello.md`?
2. Does the end of the file really contain that new section?
3. Are there exactly three list items?

If all three pass, the small first task basically worked.

## If it got it wrong

Getting it wrong the first time is normal. You can continue like this:

```text
You changed too much. Revert edits to other files and keep only the hello.md changes.
```

Or:

```text
Do not make more edits. Tell me exactly what you changed just now.
```

Prompting basics: [Prompt basics](/en/prompts/basics/).
