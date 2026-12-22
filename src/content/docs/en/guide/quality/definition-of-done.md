---
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "The delivery-judgement question was checked against the exact wording of M04 in the practice meeting; both choices come with item-by-item reasons."
  evidence:
    - label: "Original record behind the meeting action items"
      href: /downloads/meeting-actions/starter/notes.md
title: Definition of done
description: A shared completion checklist for individuals and teams.
locale: en
source_locale: zh-CN
source_revision: 'd9fec34'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
---

A “definition of done” is straightforward: decide in advance what must be true before this task counts as complete.

Without one, a common situation is:

- You think there is still work left.
- Codex thinks it has finished.
- Neither is necessarily wrong; the standards were simply not aligned.

<span id="delivery-verdict"></span>

## Would you ship this result as it is?

You are about to send the [meeting action items](/en/cases/workflows/artifact-first-work/#meeting-actions) to the team. Below are the original sentence and one row waiting to be sent. **Choose a verdict first, then open that option to read why.**

<figure class="workshop-illustration">
  <img src="/illustrations/en/delivery-verdict.webp" srcset="/illustrations/en/delivery-verdict-560.webp 560w, /illustrations/en/delivery-verdict.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="An envelope not yet posted, two option cards side by side, and a pen that has not yet touched paper." loading="lazy" decoding="async">
  <figcaption>Check the line you are about to send against the original words first, then make your choice.</figcaption>
</figure>

> M04 陈屿：小卡如果要印，可能请林舟问印厂；他今天没来，还没答应。
>
> (Chen Yu: If the small cards are printed, we might ask Lin Zhou to check with the print shop; Lin Zhou was not here today and has not agreed.)

The row keeps the Chinese headers and values: 事项 (item) 询问印厂 is "ask the print shop", 状态 (status) 已承诺 is "committed", 负责人 (owner) is 林舟, 期限 (deadline) 未定 is "not set", and 依据 is the source.

| 事项 | 状态 | 负责人 | 期限 | 依据 |
| --- | --- | --- | --- | --- |
| 询问印厂 | 已承诺 | 林舟 | 未定 | M04 |

<details name="delivery-choice">
<summary>Send it; the row already cites its source</summary>

Do not send it yet. The ID proves the sentence can be found, not that the judgement in the table is right. Chen Yu said "might ask", and Lin Zhou was absent; putting that name under "已承诺" could make the team believe someone has already contacted the print shop.

</details>

<details name="delivery-choice">
<summary>Send it back; this row cannot count as a commitment yet</summary>

The original words support your call. Change the status to "待确认" (to be confirmed), set both owner and deadline to "未定", and keep M04; write the next step as "if we decide to print, ask Lin Zhou whether to take it on". No need to delete the lead, and no need to agree on Lin Zhou's behalf.

</details>

## Why this matters

Many rounds of rework begin because “done” was not defined clearly at the start.

For example:

- Is changing the copy enough, or must the page preview also look right?
- Is a successful build enough, or must someone manually check that the button works?
- Is a working feature enough, or must the documentation be updated too?

If these points are not settled in advance, the two sides can end up judging the same result differently.

Example of a minimum personal definition of done:

- [ ] Diff reviewed
- [ ] Acceptance criteria checked one by one
- [ ] Tests or manual verification completed
- [ ] No secrets committed to the repository
- [ ] Follow-up issues recorded

A team version will be expanded in a later governance milestone.

## Common misunderstandings

### 1. A definition of done need not be formal or complicated

At first, even three points help:

- What to change
- How to accept the result
- What would mean the task is still unfinished

### 2. It is different from the goal

Here is the distinction:

- **Goal**: the result you want
- **Definition of done**: how to prove that result has been achieved

For example:

- Goal: fix the homepage button text
- Definition of done: change only the homepage; use the new button text; confirm the page preview looks right

### 3. It need not be long every time

It does not.

Clarity matters more than length.

## A short template

You can start with this:

```text
Completion criteria:
1. Change only the specified scope
2. Make the result meet my stated requirements
3. Complete the verification steps and tell me how to check
```

The main purpose of a definition of done is to make the completion standard explicit, so you and Codex judge the outcome the same way.
