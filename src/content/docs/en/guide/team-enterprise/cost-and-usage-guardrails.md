---
title: Cost and Usage Guardrails
description: Distinguish subscription usage from API bills, and use task budgets, stop conditions, and team weekly reports to prevent unbounded reruns.
contentType: guide
audiences: [team]
level: intermediate
outputs: [markdown, csv]
sidebar:
  order: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Checked official billing sources and ran budget decisions, aggregation, and error branches against synthetic logs; no real accounts or bills were read and no model was run. Stop conditions are a team design, not platform-enforced limits.
  environment: Darwin / arm64, Python 3.12.11, standard library.
  evidence:
    - label: Actual execution of synthetic materials and verification boundaries
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
    - label: Official Codex usage documentation
      href: https://learn.chatgpt.com/docs/pricing
    - label: Separate billing for ChatGPT and API
      href: https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform
    - label: Official API pricing
      href: https://developers.openai.com/api/docs/pricing
locale: en
source_locale: zh-CN
source_revision: '98caa29'
translation_status: draft
translated_at: 2026-11-30
---

Limiting team losses is not a request to “make it a little cheaper.” Before a task starts, specify how long it can remain unaccepted before stopping, how much rework is allowed, and who can approve another run. After reading this page, you can set a task budget and use a weekly report that includes failures to decide whether to continue, narrow scope, or pause.

For personal recordkeeping and model comparisons, see [Usage, time, and model choice](/en/guide/quality/usage-time-and-model-choice/); use the existing [usage log templates](/downloads/usage-log/README.md). For a pilot schedule, see the [two-week team path](/en/guide/learning-paths/team/). This page adds only the team decision-making layer, without duplicating model rankings or price tables.

![A task tray travels along a track; a gate beside an hourglass closes when the budget reaches its limit, while unfinished materials remain in a storage box](/illustrations/en/c-task-budget-stop.webp)

## First identify which account records the money and usage

The product facts below were checked on **2026-11-30**. Prices, allowances, account permissions, and available entry points change; use your account page as the authority.

| Route | What to confirm | What not to infer |
|---|---|---|
| Codex usage included with a subscription | Current account's usage window, remaining allowance, and reset time | Do not promise a fixed task count from message counts or directly convert the remaining percentage into an API amount |
| Additional credits or workspace billing | Rules applicable to the current plan and verified records | Do not treat all Codex consumption as the same subscription allowance |
| API key route | API organization, actual model and features, usage details, and bill | Do not substitute subscription fees for API rates or treat estimates as actual charges |
| Unknown route | Have someone authorized to view the account confirm it | Do not fill blanks with zero or switch routes yourself to continue running |

Official documentation directs users to the usage dashboard for current limits and reset times; API key usage is billed at API rates. This page gives no fixed allowances or purchasing advice. [Codex usage documentation](https://learn.chatgpt.com/docs/pricing)

ChatGPT and the API platform have separate billing systems. Credits associated with an API organization are not the same as the credit balance within ChatGPT. API costs depend on the model, token usage, and applicable items such as tools or storage. Check current pricing and bills rather than assuming the subscription covers API spending. [Official billing documentation](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform), [API pricing](https://developers.openai.com/api/docs/pricing)

Do not ask operators to share accounts or credentials. Use account aliases and references to redacted evidence in weekly reports; authorized people should verify the original records. If the available information is incomplete, write “use the account page as the authority.”

## Minimal budget: check before each rerun

Put the budget in the task brief. A budget is a team agreement, not an automatic platform hard limit just because it appears in a prompt. For long runs, operators must also check progress, and the owner must confirm the actual stopped state.

```text
Goal: deliver a verifiable task result; acceptance criteria do not decrease when the budget is insufficient.
Allowed scope: <inputs, editable files, allowed actions>.
Budget: cumulative model waiting <seconds>; cumulative human rework <minutes>; at most <count> reruns after the initial run.
After each round, save results, failure reasons, actual time, and remaining budget.
When any budget reaches its limit or the billing route is unknown, stop additional runs and submit current artifacts and a resumption entry point.
End when acceptance passes; continuing requires the owner's confirmation of the reason, new boundaries, and budget. Do not purchase allowance or switch billing yourself.
```

Record waiting, human review, and rework separately. If delivery deadlines also matter, set a separate wall-clock deadline from start to delivery. Waiting and human work can overlap, so simply adding them does not give total work hours. Nor can durations of parallel tasks simply be added and described as elapsed time.

## Complete example: three tasks without endless “almost done” retries

The materials share `examples/complete-workflows/team/shared-instructions/` with [Shared rules maintenance](/en/guide/team-enterprise/shared-instructions-maintenance/). Read `brief.md`, `starter/budgets.json`, and `starter/runs.csv`, then use `prompts/03-budget-review.md` to produce your weekly report. All run rows are manually synthesized, not measurements of Codex execution time.

The synthetic budgets are **900 seconds** of cumulative waiting, **10 minutes** of rework, and at most **1 rerun** after the initial run. These numbers are exercise parameters, not product prices, allowances, or general recommendations. Stop when the time or rework limit is reached; do not start another round after the rerun allowance is exhausted.

| Task | Observation | Decision |
|---|---|---|
| T01 | Both rounds failed; cumulative waiting reached 900 seconds, with 1 rerun used | Stop additional runs; investigate the failure first, without starting a third round |
| T02 | Accepted in one round; 240 seconds of waiting and zero rework | End after acceptance; do not keep polishing just because budget remains |
| T03 | Paused after one round; billing route is unknown | Stop additional runs; the owner must confirm the route first, not record zero cost |

The four records total 1,320 seconds of waiting, 8 minutes of human review, and 9 minutes of rework. The materials contain no account snapshots, API bills, or human baseline, so they support no conclusions about monetary amounts, remaining allowance, savings rates, or model efficiency.

Run inside the materials directory:

```sh
python3 validation/check.py
# PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# Also prints SELF-TEST: PASS (15 cases)
```

The script checks aggregation, stop decisions, and unknown/invalid numeric branches for the fixed logs. It neither monitors running tasks nor actively interrupts Codex. `solution/weekly-report.md` is a reference draft whose explanations still need human review. When changing your own budgets, update validation and expectations accordingly; passing a fixed sample does not prove arbitrary enterprise rules correct.

## Stop conditions must specify who takes over

| Condition | What the operator saves | What the owner confirms before resuming |
|---|---|---|
| Time or rework budget reached, or reruns exhausted | Input version, current artifacts, failure outputs, and cumulative figures | Whether failure comes from missing information, scope, or method; whether to narrow the task or complete it manually |
| The same error recurs without new evidence | Minimal reproduction and before-and-after differences | Fix the blocker first rather than resending the original prompt unchanged |
| Billing route, allowance, or cost evidence is unclear | Redacted logs and unknown items | An authorized person confirms account information and reapproves the budget |
| Unexpected permissions, data boundaries, or external actions | Active tasks, queues, and effects already produced | Follow existing [exception rollback arrangements](/en/guide/learning-paths/team/) rather than relaxing rules to save time |

After stopping new requests, also check whether existing processes, cloud tasks, and queues are still running. Saving artifacts does not undo external effects that have already occurred; this synthetic exercise provides no evidence of stopping real processes or capping charges.

## Read logs: failures first, totals second

Retain the existing one-run-per-row structure of `usage-log/runs.csv`, grouping runs by `task_id` and linking reruns with `retry_of`. Do not turn every failure into a new independent successful task. The materials' `starter/runs.csv` is a reduced table for practice, not a replacement for the complete template.

In weekly reviews, first filter for failures, interruptions, reruns, and unknown routes. Then assess comparability by input version, difficulty, model label, and rule version. Separate API amounts by currency and billing conditions; do not mix verified values, estimates, and unknowns into one total. Read subscription snapshots alongside window resets and parallel tasks; the difference between two snapshots cannot be attributed directly to one task.

**Bad example:** “Three successes this week, a small allowance drop, and low cost; rerun failures until they succeed.” This loses the failure denominator, billing evidence, and stop boundaries.

**Better:** “Three tasks and four rounds this week: one accepted, two failed, and one paused. T01 stopped at its limit, and T03's route needs confirmation. No cost evidence is available, so no monetary amount is reported. Next week, reproduce failures only; do not expand permissions or sample scope.”

## Team weekly report template and resumption decisions

```markdown
# Weekly usage report · <date range and time zone>
- Owner, task scope, and input/rule versions:
- Tasks / runs / reruns / accepted / failed / interrupted:
- Acceptance definitions and noncomparable samples:
- Waiting seconds / human review minutes / rework minutes:
- Subscription window, reset, parallel tasks, and snapshot evidence:
- Verified API amount and currency / estimation assumptions / unknown items:
- Stop conditions triggered, current artifacts, and confirmation that active tasks stopped:
- Cause categories, unresolved items, and resumption entry point:
- Continue/narrow/pause next week, single adjustment, owner, and review date:
- Untested items and human baseline gaps:
```

Resuming does not mean merely raising the budget. First have the owner read failure evidence and choose whether to add information, fix rules, split the task, or finish manually. Then define a new budget, reviewer, and stop point. If shared instructions caused the problem, review the change through the [shared instructions maintenance process](/en/guide/team-enterprise/shared-instructions-maintenance/), rather than adding a temporary exception in every task.
