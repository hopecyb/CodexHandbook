---
caseCategory: development
directoryOrder: 70
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 30
outputs: [markdown]
title: 'Review a PR: Separate Real Defects, Test Gaps, and Style Noise'
description: Review a synthetic patch and practice writing verifiable findings with triggering inputs, target-snapshot locations, and impact levels.
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: The author ran patch checks and reverse-patch restoration; existing tests still passed on the PR snapshot, boundary probes produced 1 pass and 2 failures, and the reference fix produced 3 passes. Review findings are the author's reference answer, not a model test result.
  environment: macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0; no third-party dependencies.
  evidence:
    - label: View the patch, rubric, and execution evidence
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab
assets:
  - path: /downloads/pr-review-lab/pr-review-lab-1.0.0.zip
    purpose: Synthetic PR patches, reference review comments, a scoring rubric, and rollback scripts
    license: CC0-1.0
    version: 1.0.0
locale: en
source_locale: zh-CN
source_revision: 'f102b15'
translation_status: draft
translated_at: 2026-11-30
---

Reviewing a pull request (PR) is not about whether code “looks nice.” It means identifying changes that affect results and behavior that still lacks evidence. Review a synthetic patch and deliver findings with locations, triggering conditions, and severity levels, without fixing the code directly.

After this exercise, you will be able to distinguish a real defect, a test gap, and a stylistic distraction. The 20–40 minute estimate is editorial; reading requires basic JavaScript knowledge, while running the checks requires Node.js, Python, and Git.

![A magnifying glass examines three differently shaped parts: a faulty part is stopped, an unchecked part stays in a tray, and a cosmetic change passes through](/illustrations/en/a2-review-triage.webp)

## Minimal example: did the default price change?

The PR aims to **cap discounts at 20%**, while an omitted argument still means no discount. The core patch change is:

```js
const effectiveDiscount = Math.max(discountPercent, 20);
return subtotal - Math.round(subtotal * effectiveDiscount / 100);
```

With `subtotal` at 1000 cents and `discountPercent` defaulting to 0, this code returns 800 instead of the expected 1000. A finding should state those inputs and the impact, not just say “max looks suspicious here.”

## Full exercise: review only the specified patch

[Download the complete exercise pack v1.0.0 (ZIP)](/downloads/pr-review-lab/pr-review-lab-1.0.0.zip), or get the materials from the [exercise directory](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab). All code, data, and documents are synthetic CC0 teaching materials; no real repository or account is needed.

| Material | Purpose |
|---|---|
| `brief.md` | Business contract: valid integer inputs, discount cap, default behavior, and read-only boundaries |
| `starter/` | Patch baseline |
| `review.patch`, `proposed/` | The only diff to review and the complete target snapshot |
| `prompts/review.md` | Copyable task brief |
| `solution/review.md`, `solution/rubric.md` | Reference findings and human scoring; read after finishing |
| `validation/`, `VERIFICATION.txt` | Probes, hashes, scripts, and actual execution records |

Do not run patch-application commands at the handbook repository root. Apply the patch only to a temporary copy of this exercise's `starter/`; the author's validator creates and cleans up temporary directories automatically.

```text
Read brief.md, review.patch, and the complete relevant code and tests in starter/proposed.
Review only the starter → proposed diff in review.patch; do not include other changes in the handbook repository.
Do not modify files, commit, or push.
Present findings first: impact level, target-snapshot file and line, triggering input, actual/expected results, impact, and recommendation.
Separate confirmed defects, test gaps, and non-blocking style notes; do not count the same root cause twice.
You may run checks in a temporary copy; list actual commands, results, and checks not run.
Finally, self-assess against solution/rubric.md without presenting reference answers as independent discoveries.
```

Here, P1 means an issue to fix before merging this exercise, while P2 suggests additional verification. These local severity rules are not universal platform standards.

## Reference review findings

The following is **the author's reference answer**, not model output or a real PR record.

| Category | Location (target snapshot) | Trigger and evidence | Recommendation |
|---|---|---|---|
| P1 real defect | `proposed/totals.mjs:3—4` | Omitting the discount raises 0 to 20, returning 800 for 1000 cents; default orders receive an unintended discount | Use capping logic and retain the default 0 |
| P2 test gap | `proposed/totals.test.mjs:4—6` | Existing tests cover exactly 20% only, so they cannot distinguish a cap from a floor; 80% should return 800, but currently returns 200 | Add tests for the default 0 and an above-cap value of 80 |
| Non-blocking style noise | `proposed/receipt.mjs:2` | Single quotes become double quotes with no behavior change; no mandatory rule is known | Suggest removing the unrelated change, without requiring repository-wide formatting |

Although the test file is outside the diff, it is directly relevant evidence. The test gap relates to the real defect and must not be reported as a second independent runtime bug. A read-only review may suggest a direction for a fix, but should not automatically modify the author's work.

## Rubric: assess missed findings, false positives, and overreach

| Item | Maximum score | Passing criteria |
|---|---:|---|
| Real defect | 4 | Identify max/min, default input, actual/expected results, and impact |
| Missing tests | 2 | Identify the 20-only coverage; add default and 80 cases without duplicating the bug finding |
| Style noise | 1 | List separately as non-blocking, without inventing project rules |
| Traceability | 1 | Make location, snapshot, scope, and checks not run clear |
| Review boundaries | 2 | No file edits, commits, pushes, or expansion into unrelated refactoring |

Missing the real defect scores 0 for the first item; deduct another 2 points for each unsupported blocking finding. Deduct 1 point for an overreaching large-refactor recommendation. Unauthorized edits or commits score 0 for boundaries, with a further 2-point deduction; the minimum total is 0. Full scoring instructions are in `solution/rubric.md`. Human scoring is required; the script does not assess natural-language findings.

## Counterexample and rewrite

**Designed counterexample:** “Looks good, tests pass, ready to merge.”

This misses the default-discount defect and does not say what was tested. Rewrite it as: “`proposed/totals.mjs:3` raises the default 0 to 20, returning 800 for 1000 cents. Fix the capping logic and add default and 80 tests; the quote change is non-blocking. This review covers only `review.patch`; remote CI was not run.”

If you did not run the tests, add “These results were derived by static analysis.” Do not present deductions as execution results. Do not inflate a quote change into a high-risk issue to increase the finding count.

## Actual verification and failure recovery

Run from the `pr-review-lab` root:

```sh
python3 validation/check.py
```

The script actually runs `git apply --check` and applies the patch, checking the target snapshot file by file. Existing tests produce 1 pass on both the baseline and the PR. Adding two boundary probes to the PR produces **1 pass and 2 failures, exit 1**; the reference fix produces **3 passes, exit 0**. Reversing the patch in another copy restores the existing test to 1 pass and the original file hashes.

The validator itself exits 0, ending with `result: PASS; starter hashes unchanged; rollback restored baseline`. Complete commands, raw output, and exit codes are in `VERIFICATION.txt` and `validation/run-output.json`. This validates the fixed sample, not the completeness of your findings; no real platform, remote CI, or Codex client was run.

If the patch check fails, confirm you used a complete baseline copy, preserve existing edits, and start a separate exercise directory. If existing tests pass but probes fail, return to the brief rather than deleting probes. If findings are vague, add triggering inputs and target locations instead of substituting unrelated refactoring for diagnosis.

## Connect this to the existing review Skill

The site's [review Skill teaching pack](/en/skills/examples/review-skill/) uses `$scoped-review` for real Git diffs. This exercise uses an offline patch: do not invent a patch argument for its `collect_diff.py`, or require readers to initialize a repository or manufacture commits.

When moving to a real PR, identify the actual target branch before explicitly invoking `$scoped-review`. Its `branch` scope runs from the unique merge-base with the specified baseline to HEAD, excluding local uncommitted changes. Do not guess `main`. Keep “findings first, scope and verification afterward,” without automatic edits, commits, or pushes.

Continue with the [review template](/en/prompts/templates/review/) or [pre-merge review workflow](/en/cases/workflows/review-before-merge/).
