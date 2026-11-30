---
title: 'Fix a Bug: Where to Start'
description: Choose an entry point for diagnosis, reproduction, or pre-merge review; the complete repair case is maintained on the verified bug-fix page.
contentType: case
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: Consolidated this page into a navigation entry point and checked the canonical case path; this page neither duplicates runnable materials nor claims to have reverified the canonical case.
locale: en
source_locale: zh-CN
source_revision: '677624e'
translation_status: draft
translated_at: 2026-11-30
---

This is a short entry point. **The canonical complete case is [Fix a bug with verification](/en/cases/use-cases/software-development/fix-a-bug-with-verification/)**: the task brief, starter code, staged prompts, red/green tests, and failure recovery are all maintained there. This page does not duplicate steps or test counts.

## Choose an entry point for your current situation

| Your situation | Next step |
|---|---|
| You only know that “the result is wrong,” without a reliable reproduction | [Diagnose before fixing](/en/cases/workflows/diagnose-before-fixing/) |
| You can reproduce the issue and are ready to locate and fix it | [Fix a bug with verification: the canonical complete case](/en/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| You are unfamiliar with the relevant modules | [Understand a codebase](/en/cases/understand-a-codebase/) |
| Tests fail intermittently and results are unstable | [Run tests](/en/guide/quality/run-tests/) |
| The fix is complete and ready to merge | [Review a PR](/en/cases/review-a-pr/) |

In the complete case, preserve the originals and use the same working copy to reproduce the failure, make the smallest fix, and verify recovery. If you have not reproduced a failing test, check the inputs and tests first; one passing run is not evidence of a fix.
