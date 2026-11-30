---
prev: false
next:
  link: /en/prompts/basics/
  label: Prompt basics
title: Prompts
description: Learn how to state tasks, context, inputs, constraints, and acceptance criteria clearly.
locale: en
source_locale: zh-CN
source_revision: '7cf021d'
translation_status: reviewed
translated_at: 2026-09-20
reviewed_at: "2026-11-30"
---

The prompts section explains how to state a task so Codex knows its goal, context, boundaries, and completion criteria. A useful prompt also lets uncertainty surface during execution, makes room for necessary confirmation, and asks for a result you can inspect.

![Illustration: four puzzle pieces—goal, context, constraints, and definition of done—snap into one complete task card for the agent](/illustrations/en/task-brief.webp)

## Recommended order

1. [Prompt basics](/en/prompts/basics/)
2. [When to execute directly and when to plan first](/en/prompts/ask-for-a-plan/)
3. [Task anatomy](/en/prompts/task-anatomy/)
4. [Goals and context](/en/prompts/goals-and-context/)
5. [Constraints and boundaries](/en/prompts/constraints-and-boundaries/)
6. [Define done](/en/prompts/define-done/)
7. [Prompting with images](/en/prompts/prompting-with-images/)
8. [Long-running tasks](/en/prompts/long-running-tasks/)
9. [Prompt debugging](/en/prompts/prompt-debugging/)
10. [Anti-patterns](/en/prompts/anti-patterns/)
11. Use [prompt templates](/en/prompts/templates/) for common task types

## Fixed-input comparison

[Compare prompts on three tasks](/en/prompts/comparison-lab/) using fixed A/B inputs and common scoring criteria for a weekly report, an article and a bug fix. Each pair was run twice per task: 12 runs in total. Inspect the [elapsed times](/downloads/prompt-comparison-results/runs.json) and [criterion-by-criterion review](/downloads/prompt-comparison-results/review.md). This small, unblinded sample does not establish which prompt is generally faster or better.

## Reusable resources

- [Prompt template library](/en/prompts/templates/): start with a task type, then replace its variables.
- [Task anatomy checklist](/en/prompts/task-anatomy/): check whether the goal, context, inputs, constraints, and completion criteria are complete.
- [Prompt debugging method](/en/prompts/prompt-debugging/): when results vary, locate the problem in the goal, context, or boundaries.
