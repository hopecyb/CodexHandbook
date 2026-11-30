---
caseCategory: team
directoryOrder: 115
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 40
outputs: [code, tests, markdown]
title: 'Coordinate Multiple Agents: Practice Splitting and Integrating Three Files'
description: Use a synthetic tag project to practice independent file boundaries, individual acceptance checks, integration checks, and conflict recovery.
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 'The author ran the fixed sample: 4 failures at baseline, 4 passes with the reference changes, and 4 failures after reverse-patch restoration; a same-file patch conflict was rejected, followed by 4 passes after recovery. Parallel model delegation was not tested.'
  environment: macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0; no third-party dependencies.
  evidence:
    - label: View the exercise code and execution record
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split
assets:
  - path: /downloads/multi-agent-split/multi-agent-split-1.0.0.zip
    purpose: A synthetic project with three file boundaries, task-split templates, conflict samples, and rollback scripts
    license: CC0-1.0
    version: 1.0.0
locale: en
source_locale: zh-CN
source_revision: '65444d2'
translation_status: draft
translated_at: 2026-11-30
---

Three contributors saying “done” does not mean their work will function together. Use a synthetic tag project with three files to practice splitting a task into non-overlapping changes, then integrating them against one shared acceptance contract.

After this exercise, you will be able to write a task-split table with file boundaries and acceptance commands, and handle a conflict when two Agents change the same line. The 30–45 minute estimate is editorial; you need to be able to copy files and run Node.js and Python. One person can simulate the roles sequentially first, without relying on any client's automatic delegation features.

![Parts in three independent work lanes pass their own checks before reaching a shared assembly bench](/illustrations/en/a2-parallel-lanes.webp)

## Complete one minimal task first

[Download the complete exercise pack v1.0.0 (ZIP)](/downloads/multi-agent-split/multi-agent-split-1.0.0.zip), or get the complete materials from the [exercise directory](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split) and run these Bash commands there. If `work/` already exists, preserve its records and start with another copy of the exercise rather than overwriting existing work.

```sh
test ! -e work && cp -R starter work
cp validation/*.test.mjs work/
node --test work/normalize.test.mjs
```

The last command is **expected to fail** at baseline. Have one contributor fix only `work/normalize.mjs` first. Once that same test passes, practice the three-person split. Do not treat the reference answer's passing result as evidence that your own work is complete.

## Full task: freeze the interfaces before working in parallel

The project cleans `[' B ', 'a', 'b', ' ']` into `['b', 'a', 'b']`, then counts and sorts the tags to output two lines: `a: 1` and `b: 2`. Duplicates must remain, or the count will be one short. Inputs are limited to ASCII letters and spaces; this does not process production data.

The materials contain `brief.md`, `starter/`, `prompts/`, `solution/`, `failures/`, and `validation/`, all CC0. Read the brief together and freeze the “array → count object → string” interfaces before making changes.

| Owner | Only writable file | Independent acceptance command (exercise root) | Expected result |
|---|---|---|---|
| A | `work/normalize.mjs` | `node --test work/normalize.test.mjs` | Remove empty items, lowercase, keep duplicates; 1 pass |
| B | `work/summarize.mjs` | `node --test work/summarize.test.mjs` | Accumulate counts; 1 pass |
| C | `work/format.mjs` | `node --test work/format.test.mjs` | Sort and output; 1 pass |
| Integrator | Receive the above deliverables file by file | `node --test work/*.test.mjs` | All 3 module tests and 1 integration test pass |

The template is in `prompts/split-template.md`. For real tasks, specify a shared baseline, read-only dependencies, blocking conditions, and acceptance criteria instead of broad boundaries such as “handle the backend.” The integrator copies the tests in advance; none of the three contributors edits them.

### Subtask A: normalize

```text
Read brief.md and validation/normalize.test.mjs without looking at solution.
Modify only work/normalize.mjs: trim outer spaces, lowercase, remove empty items, and keep duplicates.
Keep the interface unchanged. All other files are read-only; do not edit tests, add dependencies, commit, or push.
Run node --test work/normalize.test.mjs.
Deliver this file's diff, actual output and exit code, and unverified items; pause and report boundary conflicts.
```

### Subtask B: count

```text
Read brief.md and validation/summarize.test.mjs without looking at solution.
Modify only work/summarize.mjs: accumulate repeated tags and return an empty object for an empty array.
Keep the interface unchanged. All other files are read-only; do not edit tests, add dependencies, commit, or push.
Run node --test work/summarize.test.mjs.
Deliver this file's diff, actual output and exit code, and unverified items; pause and report interface conflicts.
```

### Subtask C: format

```text
Read brief.md and validation/format.test.mjs without looking at solution.
Modify only work/format.mjs: output tag: count in ascending ASCII tag order, joined by newlines.
Return an empty string for an empty object; keep the interface unchanged. All other files are read-only; do not edit tests, add dependencies, commit, or push.
Run node --test work/format.test.mjs.
Deliver this file's diff, actual output and exit code, and unverified items; pause and report boundary conflicts.
```

The three prompts in the pack can be copied separately. If an interface needs to change, the integrator stops the affected tasks, updates the shared contract, and reassigns them; contributors should not each invent their own compatibility layer.

## Pre-integration checklist

- [ ] Every deliverable uses the same original hashes and includes only its assigned file.
- [ ] The three module interfaces and duplicate-handling semantics are unchanged.
- [ ] Each contributor supplies commands, actual output, and unverified items.
- [ ] The integration copy receives files individually, without replacing whole directories and overwriting others' work.
- [ ] All 4 tests run in the integration copy; three independent passing results are not combined into one conclusion.
- [ ] A human reads the diff and checks for test changes, extra dependencies, and unrelated formatting.

## Failure sample: two Agents edit the same file

**A designed counterexample, not a real model conversation.** `failures/agent-a.patch` keeps duplicates; `agent-b.patch` adds deduplication on the same line. Both contributors think they have finished “normalization,” but B breaks the counting contract.

The author's script applied A in a temporary copy, then checked B using `git apply --check`, which exited 1. B applies on the original baseline, demonstrating that the failure comes from a changed delivery baseline. Even a clean text merge does not prove the business semantics are correct.

Recovery steps:

1. Pause writes to the shared file and save both patches and the failure output.
2. Confirm from the brief that duplicates must remain, and assign A exclusive ownership of the file.
3. In a fresh baseline copy, receive A's work and the counting and formatting deliverables originally assigned to B/C; reject the deduplication patch.
4. Run the integration test and confirm that `b` still has a count of 2; record the decision before continuing integration.

Replace the faulty prompt “Optimize this directory together; whoever finishes first overwrites it” with: “Each person has only one writable file; send shared-interface conflicts to the integrator rather than overwriting them yourself.”

## Verification and failure recovery

Run from the exercise root:

```sh
python3 validation/check.py
```

Actual results: 4 baseline failures → 4 passes after changes → 4 failures after rollback in another copy; conflict check exits 1 → 4 passes after recovery with the chosen semantics. The script itself exits 0, ending with `result: PASS; starter hashes unchanged; rollback restored baseline`.

Records are in `VERIFICATION.txt` and `validation/run-output.json`; original hashes are in `validation/input-manifest.json`. This is a fixed-sample self-check: it does not prove that three models actually worked in parallel, and it does not check your `work/`. You must still run the module and integration tests above for your deliverables.

If unit tests pass but integration fails, check interfaces and duplicate-handling semantics. If a patch check fails, check the shared baseline rather than forcing application. If tests are not found, check the current directory and copy paths. Preserve existing work and recover in a new copy; do not change tests to remove failures.

For delegation entry points and concepts, read the [Subagent guide](/en/guide/agent-work/subagents/); for turning this division of work into an ongoing process, read the [multi-Agent coordination workflow](/en/cases/workflows/multi-agent-coordination/). This page covers delivery and acceptance for this single exercise only.
