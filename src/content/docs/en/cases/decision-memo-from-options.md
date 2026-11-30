---
caseCategory: office
directoryOrder: 90
title: Turn three options into a decision memo that stands up to questions
description: Address recommendations that cherry-pick favorable evidence even after all option materials have been read.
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
  summary: The standard-library reference implementation, independent validator, and designed failure samples were run; reader testing, a second human review, and browser visual acceptance checks have not been performed.
  environment: Darwin arm64 / Python 3.12.11; offline standard library, independent of a particular Codex client.
  evidence:
    - label: Run summary on this page and records in the materials
      href: /cases/decision-memo-from-options/#verification
assets:
  - path: /downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip
    purpose: Materials for three synthetic options, a reference memo, independent validation scripts, and counterexamples
    license: CC0-1.0
    version: 1.0.0
locale: en
source_locale: zh-CN
source_revision: '31845b5'
translation_status: draft
translated_at: 2026-11-30
---

This page addresses recommendations that cherry-pick favorable evidence even after all option materials have been read. After reading, you can compare three synthetic options against the same criteria and write a decision memo that includes counterevidence, risks, and conditions that would change the recommendation.

You need to be able to provide local materials to Codex. Reading and manual checks require no programming; running the package's reference script requires Python 3.10+. The time estimate is editorial and has not been timed with readers.

![Evidence for three options sits on the same balance scale, with risks of the recommended option still retained](/illustrations/en/b-balanced-evidence.webp)

## Minimal example: include counterevidence with the recommendation

> Conditionally recommend B: it meets the budget, timeline, and export requirements and supports rotating maintenance. However, it costs CNY 1,200 more than A and takes three days longer; next-year pricing is unknown, and attachment export has not been tested. Do not pay until verification and pricing confirmation are complete.

The goal is not to sound decisive, but to let colleagues ask “Which evidence supports this, and what would overturn it?” This is an exercise with synthetic office collaboration options, not real procurement advice.

## Materials and consistent comparison criteria

Repository materials directory: `examples/complete-workflows/creator/decision-memo-from-options/`. All inputs, text, and code are original synthetic materials released under CC0 1.0; [Download the complete exercise pack v1.0.0 (ZIP)](/downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip), or just read the [README](/downloads/decision-memo-from-options/README.md).

| Material | Purpose |
|---|---|
| `input/criteria.md` | Hard requirements for budget, time, and export; preferences for permissions and rotation |
| `input/option-A.md` through `option-C.md` | Three options, each with stable evidence IDs such as A-1 |
| `brief.md`, `prompts/` | Task scope and three-step prompts |
| `solution/` | Reference matrix, memo, fixed orchestration script, and template |
| `validation/` | Independent numerical/source checks, bias counterexamples, manual checklist, and records |

Hard requirements must be met: first-year fixed fees ≤ CNY 2,400, setup ≤ 7 days, and CSV export support. Preferences compare convenience only after these requirements are met: role-based permissions and rotating maintenance. Do not invent an unsupported “overall score of 98” or describe first-year fixed fees as long-term total cost.

## 1. Build the matrix before recommending

```text
Read brief.md and all materials in input/ without looking at solution.
First create matrix.csv: option,cost_cny,setup_days,csv_export,eligible,evidence.
Compare all three options by first-year fixed fees, setup time, and CSV export; check hard requirements before preferences.
Keep three source IDs per option in evidence, separated by semicolons; use yes/no for eligible.
Put results in a new my-output/ directory without changing input, solution, or validation.
List supporting and opposing evidence for every option; mark unknowns as unknown and invent no scores or efficiency gains.
```

| Option | First-year fixed fees | Setup time | Hard requirements |
|---|---:|---:|---|
| A | CNY 600 | 2 days | Pass |
| B | CNY 1,800 | 5 days | Pass |
| C | CNY 3,600 | 10 days | Fails both cost and timeline |

All three claim CSV export support, but “supported” does not mean attachment completeness was tested. Citations must identify the file and evidence ID, such as `input/option-B.md, B-3`; “according to the materials” is not traceable enough.

## 2. Write the recommendation, risks, and pause conditions together

Continue with the package's `prompts/02-produce.md`: write `memo.md` with the recommendation and conditions, pros and cons of all three options, trade-offs, unknowns, and next steps.

B's permissions and rotating maintenance match this group's preferences, but this is not a measured productivity gain. Do not omit A's lower price and faster setup. C has fine-grained permissions, but these do not offset its budget and timeline overruns. Retaining genuine strengths of options not selected reveals the conditions on which the recommendation depends.

The reference answer requires Role A to test attachment export by 2026-06-10 and Role B to confirm next-year pricing before procurement; do not pay before completion. If B's export fails, pause the recommendation rather than assuming A solves the problem. If the budget drops to CNY 1,000, B no longer qualifies, and A's fit with permission requirements must also be reassessed.

The reference script only arranges fixed materials into an example answer; it is not a general decision engine. Do not carry over the recommendation of B after changing the materials.

## 3. Persuasion-driven errors and a rewrite

**Designed counterexample, not a model transcript**, in `validation/failures/biased-memo.md`:

> Recommend B. Its permissions and rotation make it the best fit; A lacks features and C is expensive. B will definitely improve efficiency, so pay directly.

The problem is not that every number is wrong, but that it filters out opposing evidence and turns unknowns into certainties. Even with a correct comparison table, this memo is unacceptable.

Rewrite: “Conditionally recommend B, retain A's advantages in price and setup time, state B's next-year pricing and attachment risks, and do not pay before verification.” Adding a few source IDs in an appendix is not enough if the body still claims B has no risks.

## 4. Checks and failure recovery

Run in the materials directory:

```sh
python3 validation/check.py --output my-output
```

The independent validator extracts prices and days from the original materials, reassesses eligibility, and checks the matrix, source IDs, and required conditions. The negative test keeps the correct matrix but substitutes the biased memo to confirm rejection. **Including every ID does not establish semantic fairness**; automated checks cannot replace human review.

- [ ] Every key fact is traceable to the three source documents, without invented benefits or long-term costs.
- [ ] Counterevidence for the recommendation and strengths of rejected options are retained.
- [ ] The cost difference is 1,800 − 600 = CNY 1,200; the time difference is 5 − 2 = 3 days.
- [ ] Unknowns, confirmation owners, deadlines, and pause conditions are complete.
- [ ] Read against the recommendation once: if I wanted to oppose B, would this memo present the evidence fairly?

When requirements change, preserve the old matrix before reassessing; do not just change the recommendation sentence. If sources conflict, list the conflict and pause a definite recommendation. If validation fails, fix only `my-output/`, not the original materials to fit the conclusion. Continue with [verifying results](/en/guide/quality/) or return to [cases](/en/cases/).

<a id="verification"></a>

## Run record and scope

On 2026-11-30, the author ran the reference implementation, `python3 validation/check.py`, and `python3 validation/test_failures.py` on Darwin arm64 / Python 3.12.11; all exited 0. The independent check output was:

```text
CHECK PASS: A/B eligible; C excluded; evidence IDs and conditions present
```

Validation or execution subcommands for the failure samples exited 1 as expected; the test script confirmed rejection and exited 0. Full commands, literal outputs, and exit codes are in the materials' `validation/record.md`. Input SHA-256 hashes are in `validation/input-manifest.json`.

No site build, real client task, or reader timing was performed. Chart visuals, natural-language judgments, and illustrations await human acceptance checks. Passing scripts cover only this exercise's fixed materials and agreed structure.
