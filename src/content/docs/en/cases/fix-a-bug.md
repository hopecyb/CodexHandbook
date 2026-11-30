---
legacyVerification:
  status: "verified"
  products: "CLI / IDE"
  basis: "This entry page maintains only path selection and a stable engineering loop. The expected failing and passing commands were run in the current repository."
  checkedAt: "2026-08-25"
title: 'Fix a bug: where to start'
description: Choose the bug-fix path that matches your situation and continue to the complete runnable case.
locale: en
source_locale: zh-CN
source_revision: "b62a6dc"
translation_status: reviewed
translated_at: 2026-08-26
reviewed_at: "2026-11-30"
---

This is a short entry page. The complete steps, runnable code, red/green test evidence, and phase-specific prompts are maintained in [Verified bug fixing](/en/cases/use-cases/software-development/fix-a-bug-with-verification/) so the two pages do not drift.

## Identify the missing step

| Current situation | Start here |
|---|---|
| You only know the result is wrong; there is no stable reproduction | [Diagnose before fixing](/en/cases/workflows/diagnose-before-fixing/) |
| A test fails reliably | [Verified bug fixing](/en/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| You do not know the module | [Understand a codebase](/en/cases/understand-a-codebase/) |
| The fix is complete and ready to merge | [Review a PR](/en/cases/review-a-pr/) |
| The test itself is unstable | Read [Run tests](/en/guide/quality/run-tests/) first; a flaky test is not repair evidence |

## Minimal evidence loop

Keep this evidence chain in any language or framework:

1. Reproduce the original failure reliably with an explicit command.
2. Save the failing assertion, error output, and input conditions.
3. Explain the root cause before making the smallest repair.
4. Make the original failing test and new boundary tests pass.
5. Run broader regression checks.
6. Read the diff manually and reject unrelated changes.

Step 4 without step 1 does not prove that the test covers the original issue. A green full suite without diff review also does not prove that the change scope is correct.

## Practice directly

Get the code from the [shopping-cart exercise](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix) and follow the [full case](/en/cases/use-cases/software-development/fix-a-bug-with-verification/) to copy `starter/` to `work/`. From the exercise root, run `node --test work/cart.test.js` against the same copy before and after the repair: expect 2 passes and 1 failure initially, then 3 passes after editing only `work/cart.js`. Use `solution/` for comparison afterwards.
