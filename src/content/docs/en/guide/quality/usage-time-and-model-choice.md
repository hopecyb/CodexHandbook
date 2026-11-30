---
title: Usage, Time, and Model Choice
description: Track subscription allowance, API costs, waiting, and rework separately; choose models using comparable tasks rather than treating consumption as quality.
contentType: guide
audiences: [beginner, creator, developer, team]
level: intermediate
outputs: [csv]
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-09-18"
  summary: Checked official usage, API pricing, and reasoning billing documentation; the recording templates and estimates are teaching designs, with no measurements of model speed, costs, or savings percentages.
  evidence:
    - label: Official Codex usage and pricing
      href: https://learn.chatgpt.com/docs/pricing
    - label: Official API pricing
      href: https://developers.openai.com/api/docs/pricing
    - label: Reasoning model documentation
      href: https://developers.openai.com/api/docs/guides/reasoning
assets:
  - path: /downloads/usage-log/usage-log-1.0.0.zip
    purpose: Two recording templates for run costs and time and allowance snapshots, plus source notes
    license: CC0-1.0
    version: 1.0.0
locale: en
source_locale: zh-CN
source_revision: 'b859055'
translation_status: draft
translated_at: 2026-11-30
---

First clarify what you are recording: remaining account allowance, the cost of one API call, time spent waiting, or human rework. These use different units and cannot substitute for one another.

[Download the recording templates](/downloads/usage-log/usage-log-1.0.0.zip) · [Instructions](/downloads/usage-log/README.md)

## Keep four separate records

| Metric | Recording basis | Common misreading |
|---|---|---|
| Subscription allowance | Window, remaining percentage, and reset time shown in the current interface | Converting the remaining percentage directly into dollars or a fixed task count |
| API costs | Actual usage, model, and applicable prices for the run; reconcile against the bill | Substituting subscription prices for API rates, or treating an estimate as an actual charge |
| Waiting time | Start, end, queuing, and retries for the same task | Recording only the final successful round and omitting time spent on failures |
| Human effort | Time review and rework separately | Counting all model waiting time as saved human effort |

Official pricing documentation states that task usage depends on the model, context, reasoning, tools, and caching; estimated message counts are not fixed limits. Use the usage dashboard for your current allowance; in a CLI session, use `/status`. API key usage is billed at API rates. [Official documentation](https://learn.chatgpt.com/docs/pricing)

Allowance snapshots may include other tasks and window resets. Do not claim that a task always consumes 5% because the balance dropped by 5%, much less promise readers a remaining number of runs on that basis.

## Confirm the billing basis before estimating API costs

Look up the applicable price by model, input/cached/output category, and service conditions, then calculate using actual usage. Add any other billable items separately. This page does not maintain another fixed model price table. [API pricing](https://developers.openai.com/api/docs/pricing)

Reasoning tokens are billed as output tokens. Check whether the reported field already includes reasoning to avoid counting it twice. Also verify which reasoning levels the particular model supports. [Reasoning model documentation](https://developers.openai.com/api/docs/guides/reasoning)

Teaching calculation: assume 10,000 input tokens and 2,000 output tokens, with no caching or other charges. At **fictional** rates of $2 per million input tokens and $10 per million output tokens, the estimate is $0.04. This only demonstrates unit conversion; it is not a model quote or a real bill.

## Compare settings using the same tasks

Choose a set of tasks with explicit acceptance criteria and establish a baseline using currently available settings. Keep inputs, tool permissions, project instructions, and evaluation methods the same. Change only one major factor—model or reasoning setting—at a time.

Compare correctness, boundaries, evidence, and rework item by item, not just response speed. If lighter settings do not consistently meet acceptance criteria, determine whether the failure comes from missing information, unclear scope, or insufficient reasoning before increasing the settings. Higher settings do not replace source checks and tests.

This is the handbook's evaluation advice, not a measured finding that one model always wins. Use the [three prompt comparison sets](/en/prompts/comparison-lab/) and [workflow evaluation samples](/en/guide/quality/workflow-evaluation/) to record your own observations.

## Record sampling conditions

The [run log](/downloads/usage-log/runs.csv) records input hashes, actual model labels, clients, reasoning settings, billing routes, time, retries, results, and cost evidence. The [allowance snapshot log](/downloads/usage-log/allowance-snapshots.csv) records windows and reset times separately.

Retain failures and interruptions, and record human review and rework separately. Leave unknown fields blank and explain them; do not enter zero to imply no consumption. Use account aliases, and exclude keys, account identifiers, and private logs from public materials.

The downloadable tables currently contain no measured runs. Do not calculate savings without a matching human baseline, or claim a consistent speed advantage without repeated samples. Even shorter model waits may not be worthwhile if they create more rework.

## What to do when approaching a limit

Save current artifacts, unresolved items, and a resumption entry point first. Check whether the task is stuck in repeated retries or reading irrelevant material. Reduce nonessential scope in line with the goal while retaining quality and safety acceptance checks; do not omit critical checks to finish before the allowance runs out.

If you need to continue, check your current allowance and billing route before choosing how. This page does not automatically switch to API billing, purchase allowance, or change account settings. Teams can use the [two-week pilot path](/en/guide/learning-paths/team/) to record adoption reasons and rollback conditions.

For current models, differences between entry points, and task suggestions, see [Model selection: find a starting point for your task](/en/guide/reference/model-selection/).

For team execution, continue with [cost and usage guardrails](/en/guide/team-enterprise/cost-and-usage-guardrails/) to connect logs to task budgets, stop conditions, and weekly report decisions. Review rule-related issues through [shared instructions maintenance](/en/guide/team-enterprise/shared-instructions-maintenance/).
