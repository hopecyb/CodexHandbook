---
caseCategory: team
directoryOrder: 110
contentType: case
title: 'Automate a Daily Report: From Offline Snapshots to Verifiable Reports'
description: Practice daily-report automation with synthetic commit, CI, and PR snapshots, including a reference implementation, empty data and garbled timestamps, independent validation, and recovery.
audiences: [team, developer]
task: daily-report
casePreparation: repository
level: beginner
estimatedMinutes: 75
outputs: [markdown, python]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: The Python reference implementation and independent validator were run, covering 19 CLI cases and input hashes; only offline synthetic materials were verified, not real platform integrations, scheduled execution, or ordinary reader operation.
  environment: Darwin / arm64, Python 3.12.11; standard library only, with no network or third-party dependencies.
  evidence:
    - label: View this page's actual execution record
      href: "#实际运行记录"
prev:
  link: /en/cases/
  label: Choose a hands-on task
next:
  link: /en/skills/examples/automation-skill/
  label: Create a reusable automation Skill
assets:
  - path: /downloads/daily-report/daily-report-1.0.0.zip
    purpose: Offline snapshots, a reference daily-report script, validation scripts, and failure samples
    license: CC0-1.0
    version: 1.0.0
locale: en
source_locale: zh-CN
source_revision: '93c71a3'
translation_status: draft
translated_at: 2026-11-30
---

This page tackles a repetitive task: compiling daily reports from commits, continuous integration (CI, the process that runs checks automatically), and pull requests (PRs), without turning “no records” into “everything is fine.” Afterward, you will be able to deliver a Markdown daily report with explicit sources and reporting definitions, and make the same script stop clearly on invalid input.

The exercise uses a fictional repository, `sample-lantern`; it does not read the current handbook repository or require a real platform account. The 60–90 minute estimate is editorial and has not been timed with readers. You can begin if you can run terminal commands; the reference implementation requires Python 3.10+ with no third-party packages.

![Three groups of records pass through a gated funnel into a report, while anomalous records stay outside the gate for checking](/illustrations/en/a1-daily-report-gate.webp)

## Minimal example

First inspect the relationship between complete inputs and outputs rather than rushing to schedule daily runs. Open `examples/complete-workflows/team/daily-report/` in the repository; run all commands below from that directory:

```sh
python3 scripts/generate-daily.py starter/snapshot.json
```

The command prints Markdown to standard output—the place where terminal results appear—and does not save a file automatically. Key lines in normal output are:

```text
提交数：2
运行数：2；成功：1；失败：1；待定：0
开放数：2
```

There is one CI failure here, but the generator still exits `0`: it successfully reported a failure, not that all tests passed. Input validity, report generation, and project checks are three separate layers; do not use one “success” label for all three.

The exercise does not yet include a live collector. A “repository snapshot” is a JSON file containing commits, CI runs, and PR states visible at a fixed point in time. A script synthesizes it; it is not the result of `git log`. This lets anyone using the same materials version check the same boundary data repeatedly.

## Materials and delivery contract

[View the materials README](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/team/daily-report/README.md). You can also [Download the complete exercise pack v1.0.0 (ZIP)](/downloads/daily-report/daily-report-1.0.0.zip). Do not mistake the repository paths below for browser-accessible site pages.

```text
daily-report/
├── README.md、LICENSE.md、brief.md
├── starter/
│   ├── snapshot.json、data-dictionary.md
│   └── failures/empty.json、bad-timestamp.json
├── prompts/01-explore.md、02-implement.md、03-accept.md
├── scripts/make-fixtures.py、generate-daily.py
├── solution/daily.md、empty.md
└── validation/check.py、input-manifest.json、record.md
```

`brief.md` is the task brief; `starter/` contains original inputs; `prompts/` separates exploration, implementation, and acceptance; `solution/` holds static reference outputs; `validation/` holds independent checks and execution evidence. The directory also keeps before-and-after diffs and rollback self-check materials, as described in the README; they are not dependencies for running the daily report.

Write your own implementation and reports only to `my-output/`, leaving reference materials unchanged. All demonstration inputs are synthetic; see `LICENSE.md` for licensing. There is no need to copy in real repository history, work logs, or platform credentials.

## Full exercise

### 1. Explore the inputs and define what the “daily report” counts

Give Codex this prompt so it reads the materials before writing code:

```text
Read brief.md, starter/data-dictionary.md, and starter/snapshot.json.
Do not look at scripts or solution yet. List input paths, fields, the window, and included/excluded IDs.
Distinguish time filtering for commits and CI from the PR snapshot definition.
Explain how to handle empty arrays, missing files, and invalid timestamps separately.
Provide output sections and an exit-code table; do not guess CI failure causes absent from the snapshot.
```

The snapshot window runs from `2026-11-29T09:00:00+08:00` to `2026-11-30T09:00:00+08:00` in Beijing time, including the start and excluding the end. This prevents a commit at the upper boundary from being counted twice in consecutive periods.

| Data | Inclusion rule | Fixed-sample result |
|---|---|---|
| Commits | Commit time is inside the window | `a100001`, `a100002`: 2 total |
| CI | Run time is inside the window; count each run separately | `ci-101` succeeds, `ci-102` fails |
| PRs | `state=open` at snapshot time, including drafts | 21 awaiting review, 22 draft: 2 total |

`a100003` is one second before the start; `a100004` is exactly at the end; both are excluded. `ci-100` predates the window: its success must not override a failure inside the window. PR 20 is closed and does not enter the open list.

PRs have no creation-time field, so the report may say only “currently open,” not “two new PRs today.” Similarly, the CI snapshot has no logs, durations, or commit associations, so it cannot support “code quality issues caused the check failure” or “this commit passed tests.” Preserve data gaps rather than filling them with fluent narrative.

### 2. Turn reporting definitions into a repeatable program

After confirming the definitions, use `prompts/02-implement.md`. You can copy the core requirements as:

```text
Implement a daily-report generator in my-output/generate-daily.py using only the Python standard library.
Interface: python3 my-output/generate-daily.py starter/snapshot.json.
Validate all fields, types, unique IDs, and timezone-aware timestamps before filtering by the start-inclusive, end-exclusive window.
Write fixed-section Markdown to stdout and diagnostics to stderr; output no partial report on format errors.
Exit 0: success, including empty arrays; 1: missing or unreadable input; 2: encoding/JSON/structure/time error.
Sort deterministically and retain CI failure, draft PRs, and source explanations.
Do not change inputs, reference answers, or the validator; do not run git, access the network, or send messages.
```

The reference implementation is `scripts/generate-daily.py`. Instead of asking a model to reinterpret data each day, it gives confirmed rules to deterministic code. Identical input should produce identical output bytes, making comparisons and unexpected changes easier to inspect.

Validation happens before filtering. Even garbled text in a record outside the window causes a format error; do not discard it first and pretend the data is complete. Timestamps must include a timezone and second-level precision, and the date itself must be valid. Equivalent UTC notation is accepted; a timezone-free “nine yesterday” is not guessed.

Text fields must be nonempty single lines. Markdown special characters are escaped so titles do not accidentally become links or tables. Top-level and row fields must match the dictionary strictly; field evolution requires version and test updates first, rather than silently discarding new fields.

### 3. Compare with the reference report, not just one total

The reference answer `solution/daily.md` has five parts: sources and window, changes, CI, open PRs, and follow-ups. The follow-ups only ask a human to inspect `ci-102` logs and state that the snapshot lacks the failure cause; they do not claim diagnosis or repair.

Save your output in a separate directory:

```sh
mkdir -p my-output
python3 my-output/generate-daily.py starter/snapshot.json > my-output/daily.md
```

To practice reproducing the reference implementation first, replace the program in the second command with `scripts/generate-daily.py`. Do not overwrite `solution/daily.md`: doing so mixes “my result” with “the reference answer” and removes the comparison baseline.

Note: terminal redirection with `>` creates or truncates the output file first. Even though the generator never writes a partial report, a failed command may leave an empty file. This redirection command therefore belongs in the exercise directory; do not use it to overwrite a published report directly. A production workflow must first check temporary results and the exit code, then have a human confirm whether to replace the published version.

## Incorrect examples and rewrites

### Counterexample 1: empty data becomes “all tests passed today”

`starter/failures/empty.json` retains the repository name and a valid window, but all three arrays are empty. This is a teaching failure scenario, not a real model conversation. The input is valid: the generator should exit `0`, report zero for all three counts, and say “No CI records; do not infer that tests passed.”

```sh
python3 scripts/generate-daily.py starter/failures/empty.json
```

Incorrect approaches include exiting `1`, or copying yesterday's commits and test conclusions to make the report look substantial. The former confuses “no activity” with “missing input”; the latter invents work records.

Correction prompt:

```text
Empty arrays only mean that the current snapshot has no records; they do not prove tests passed or the service is healthy.
Keep the original window, output zero counts and a no-records explanation; do not reuse the previous period's records.
Leave input completeness as a human confirmation item, and add no unverified progress.
```

For recovery, first check whether the export really contained no activity. If source data is missing, the collection stage must supply a new file; the generator must not invent it. Do not replace `empty.json` with a snapshot from another date merely to give the report content.

### Counterexample 2: a garbled timestamp is guessed to mean this morning

`starter/failures/bad-timestamp.json` changes one timestamp to `昨日九点�`. The expected exit code is `2`, with empty standard output and `ERROR format: invalid snapshot` on standard error.

```sh
python3 scripts/generate-daily.py starter/failures/bad-timestamp.json
```

It is incorrect to delete the garbled record and continue reporting, or to guess a time using the computer's current timezone. This may move a commit across a window boundary, while readers cannot tell that data was silently repaired.

Correction prompt:

```text
Do not guess or delete invalid timestamps; list the offending fields and stop generation.
Return to the data source to check encoding, original time, and timezone, then supply a new snapshot file.
Keep failure samples and original materials in the exercise directory; do not present modified samples as original input.
```

To resume the exercise, select the valid `starter/snapshot.json` again. To reproduce material generation, run `python3 scripts/make-fixtures.py --output my-output/regenerated` in a temporary directory. It generates three files without calling Git; do not use regenerated failure samples to hide real collection errors.

## Verification

Give Codex `prompts/03-accept.md` and actually run the independent validator:

```sh
python3 validation/check.py
python3 validation/check.py --program my-output/generate-daily.py --report my-output/daily.md
```

The first command checks the bundled reference implementation and results; the second checks your implementation. Success prints `result: PASS (19 CLI cases; fixture regeneration; input hashes unchanged)` and exits `0`. On failure, read the diagnostics and fix only your implementation; do not change original inputs or reference answers to satisfy the checks.

The validator does not import the generator's counting functions. It independently checks inclusion against the fixed fixture's ID lists, then compares complete Markdown, exit codes, standard error, and input hashes. The 19 CLI cases include normal and empty data, missing files, garbled text, invalid JSON, invalid encoding, duplicate IDs, incorrect CI states, incorrect draft types, invalid windows, equivalent UTC lower boundaries, and text escaping.

Still check three facts manually: lower-bound `a100001` is included; upper-bound `a100004` is excluded; and PR 22 is an open draft, not merged. Then read the report sentence by sentence for invented workload assessments, failure causes, or responsible people. Passing the fixed-sample checks does not mean the generator supports arbitrary enterprise export formats.

## Failure recovery

| Symptom | Check first | Recovery action |
|---|---|---|
| Exit `1` | Are you at the exercise root, and is the input readable? | Find the original file and correct the path; do not ask the model to recreate “similar” data |
| Exit `2` | JSON, encoding, field types, time format | Preserve the error file, investigate in a copy, and re-export from the source |
| Empty arrays exit `0` | Are there truly no records, and is collection complete? | Keep zero counts and completeness pending confirmation; do not claim all checks passed |
| Count is one too high | Was the upper boundary treated as inclusive? | Fix filtering per the dictionary and rerun boundary cases |
| PRs labeled new today | Was the snapshot definition ignored? | Say “open at snapshot time”; do not invent time fields |
| Validation report missing or inconsistent | Did a failed command leave an empty file? | Check the exit code first, then regenerate your output |

When rolling back a report, keep the previous verified report rather than replacing it with an empty file or unfinished output. The reference generator has no publishing, sending, or deletion steps; recovery in this exercise mainly concerns your own output, not a business system.

<span id="实际运行记录"></span>

## Actual execution record

Actually executed on 2026-11-30 with Darwin / arm64 and Python 3.12.11:

| Command (exercise directory) | Result |
|---|---|
| `python3 scripts/make-fixtures.py` | `fixtures: 3 written`, exit `0` |
| `python3 scripts/generate-daily.py starter/snapshot.json` | Matches `solution/daily.md`, 2 / 2 / 2, exit `0` |
| `python3 scripts/generate-daily.py starter/failures/empty.json` | Matches `solution/empty.md`, zero counts, exit `0` |
| `python3 validation/check.py` | 19 cases pass, input hashes unchanged, exit `0` |

Complete commands, standard output, and errors are in the materials' `validation/record.md` and `validation/run-output.json`. These are the author's local script self-checks, not an evaluation of Codex answer accuracy. Real platforms, message sending, schedulers, and reader completion times were not tested.

## Completion criteria and next step

- Original snapshot hashes are unchanged; output includes the window, sources, and definitions for all three data types.
- Normal, empty, and garbled samples exit as specified, without guessing missing data.
- The complete report matches independent validation, with three boundary facts spot-checked manually.
- Actual execution and unverified portions are recorded separately; successful report generation is not described as all project checks passing.

Once the process is stable, use the [automation Skill example](/en/skills/examples/automation-skill/) to capture the input contract, script entry point, validation commands, and failure recovery. A Skill here is a reusable set of operating instructions; it does not make missing data correct by itself.

When preparing scheduled runs, continue with [scheduled tasks](/en/skills/automations/scheduled-tasks/) and reconfirm the actual runtime environment, data source, timezone, failure handling, and human review. This case configures no scheduled task. Prove that manual runs are reliable before deciding how to collect, save, and publish results, rather than automatically repeating the same error every day.
