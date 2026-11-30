---
caseCategory: development
casePreparation: repository
level: beginner
directoryOrder: 50
contentType: case
outputs: [code, tests, markdown]
legacyVerification:
  status: "verified"
  products: "CLI / IDE"
  basis: "The starter was verified with one expected failure out of three; the reference solution passes all three. The evidence chain is organized as red, root cause, minimal repair, green, regression, and human review."
  checkedAt: "2026-08-25"
title: "Case: verified bug fixing"
description: Use a runnable discount-calculation bug to reproduce red, locate the root cause, make the smallest fix, verify passing tests, run regression checks, and review the diff.
locale: en
source_locale: zh-CN
source_revision: "6562e47"
translation_status: reviewed
reviewed_at: "2026-11-30"
translated_at: 2026-09-20
---

Run the repository’s shopping-cart example in your own copy. First reproduce the failing test; then use the same tests to show that your change, not the author’s reference answer, fixes the bug.

## Metadata

| Field | Value |
|---|---|
| Audience | Developers |
| Client | CLI or IDE with a local repository |
| Estimated time | 25–45 minutes |
| Prerequisite | Run one Node.js command and read simple JavaScript |
| Dependency | Built-in `node:test`; no third-party package |
| Original case record | [Earlier test results for the starter and reference solution](/downloads/developer-path/run-record.json); verify your own copy separately. |

## 1. Goal and background

**Business context:** `calculateTotal` receives a percentage discount. A zero discount works, but `10`, intended to mean 10%, is multiplied as a ratio and produces a negative total.

**Goal:** locate the calculation error, make the smallest repair, and prove that the same tests move from red to green.

**Success criteria:**

- Starter suite reliably has one failure: expected 36, actual -360.
- All three tests pass after repair.
- Only percentage conversion changes; the cart API is not rewritten.
- You can explain why post-fix green must be stored with pre-fix red.

**Out of scope:** monetary precision libraries, tax, currency conversion, upgrades, UI.

![Verified bug-fix workflow](/illustrations/en/flow-bug-fix.webp)

The two return paths matter: a related-test failure returns to the minimal repair; regression or diff failure returns to root-cause analysis. Never delete assertions or broaden changes only to reach green.

## 2. Prepare material

Get the code from the [exercise in the handbook repository](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix). If you start at the repository root, change to the exercise directory:

```sh
cd examples/complete-workflows/developer/verified-bug-fix
```

Open this directory in Codex; you should see `brief.md` and `starter/`. Run every command below here. On your first attempt, make a fresh working copy. If you already created `work/` on the [developer path](/en/guide/learning-paths/developer/), use it rather than copying again.

```sh
test ! -e work && cp -R starter work
```

| Directory | Purpose |
|---|---|
| `starter/` | Original code with the bug. Leave it untouched for comparison. |
| `work/` | Your copy. Reproduce, fix, and test the bug here. |
| `solution/` | The author’s reference answer. Look at it last; its tests do not verify your copy. |

Read `brief.md` first. To start over when `work/` already contains edits, take a fresh copy of the whole exercise directory and keep your previous work.

## 3. Reproduce red

From the exercise root, test the untouched working copy. Keep the failure summary from the terminal:

```bash
node --test work/cart.test.js
```

Expected: non-zero exit, one failure out of three. Key evidence resembles:

```text
Expected values to be strictly equal:

-360 !== 36
```

If the test passes, stop. Check that you did not run `solution/`, and compare the implementation and tests in `work/` with `starter/`. Establish a reproducible failure before editing.

## 4. Read-only exploration

### Explore

```text
Do not edit. Read:
- brief.md
- work/cart.js
- work/cart.test.js

In at most six points state:
1. triggering input;
2. expected and actual values;
3. percentage versus ratio in the formula;
4. exact minimal repair location;
5. public behavior that must remain;
6. post-fix verification commands.
```

A valid explanation says callers pass `10` for 10%, but the implementation computes `subtotal * 10` without dividing by `100`.

## 5. Plan and make the smallest repair

```text
Modify only percentage conversion in work/cart.js.
Leave starter/ and solution/ unchanged.
Do not change the function name, parameters, assertions, file structure, or dependencies.

Then:
1. run node --test work/cart.test.js;
2. show the actual test summary;
3. explain the changed line;
4. do not commit or push.
```

The core repair is:

```js
const discount = subtotal * (discountPercent / 100);
```

Changing expected `36` to `-360` only rewrites the expectation; it does not repair the rule.

## 6. Verify green

From the same exercise root, rerun the command that failed and compare your files with the originals:

```sh
node --test work/cart.test.js
diff -u starter/cart.js work/cart.js
diff -u starter/cart.test.js work/cart.test.js
```

The first command should report 3 passing tests and exit 0. The implementation diff should show only the percentage conversion (exit 1 means differences were found); the test diff should print nothing and exit 0. Finally run `node --test starter/cart.test.js`: the original should still have 2 passes and 1 failure. A passing `solution/` is not evidence for your fix.

Keep at least:

| Evidence | Question |
|---|---|
| Pre-fix failing command | Is the original issue reproducible? |
| Failing assertion | Does the test cover the bug? |
| Code diff | Does the edit touch only the cause? |
| Post-fix related test | Is the same behavior now correct? |
| Broader tests | Did adjacent behavior regress? |

This exercise has one suite. A real repository also runs lint, types, and full tests from `AGENTS.md`.

## 7. Review

```text
Review this repair without editing. List findings first:
- Does it convert the percentage rather than weaken tests?
- Did it change the signature or unrelated logic?
- Are empty cart, no discount, and 10% covered?
- Which monetary precision risks remain out of scope?
```

Also confirm no dependency, debug log, whole-file format, or Git operation appeared.

## 8. Failure and recovery

| Problem | Response |
|---|---|
| Starter does not fail | Confirm you ran `work/cart.test.js`. Keep any edits and start in another exercise directory copied from an untouched original. |
| Green after test change | Compare the test with the original, restore its assertions in the copy, and fix only `work/cart.js`. |
| Related test still fails | Compare values and placement of `/ 100` |
| Full suite gains failures | Return to root cause, public behavior, and scope |
| Flaky test | Stabilize the environment; one green run is not evidence |

## 9. Transfer to a real repository

```text
Goal: fix [observable wrong behavior].
Reproduction: [exact command]; stable failure: [assertion].
Scope: only [implementation] and required tests; no refactor or upgrade.
Acceptance: original and boundary tests pass; [full command] passes; clean diff.
Permissions: no push, release, or production data; stop before extra access.
Locate root cause and risk read-only; wait for plan approval before editing.
```

## 10. Preserve the process

- Add an `AGENTS.md` rule if this bug class repeats.
- Extract a `regression-guard` Skill requiring red, green, and regression evidence.
- Put frequent boundary tests in CI rather than only in chats.

## 11. Related chapters

- [Diagnose before fixing](/en/cases/workflows/diagnose-before-fixing/)
- [Developer learning path](/en/guide/learning-paths/developer/)
- [Run tests](/en/guide/quality/run-tests/)
- [Review diffs](/en/guide/quality/review-diffs/)
- [Define done](/en/prompts/define-done/)
