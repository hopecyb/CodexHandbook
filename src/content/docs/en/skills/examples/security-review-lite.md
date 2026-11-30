---
title: "Example: Run a lightweight security check with two static rule categories"
description: Locate suspected hardcoded credentials and dangerous calls in a small synthetic Python project, reporting locations, priorities, evidence, and next steps. This is not a full security audit.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 52
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: The standard-library script and eight temporary-copy regression tests were run; trigger samples describe designed expectations. Automatic routing, end-to-end model performance, and reader success rates were not tested.
  environment: Python 3.12.11 / Darwin arm64; local synthetic materials, without network access or third-party dependencies.
  evidence:
    - label: Actual commands, results, and untested scope on this page
      href: /skills/examples/security-review-lite/#怎么测试
assets:
  - path: /downloads/skills/security-review-lite/security-review-lite-1.0.0.zip
    purpose: A lightweight security-checking Skill, positive and negative examples, scripts, and test records
    license: CC0-1.0
    version: 1.0.0
locale: en
source_locale: zh-CN
source_revision: '2835de5'
translation_status: draft
translated_at: 2026-11-30
---
Locate suspected hardcoded credentials and dangerous calls in a small synthetic Python project, reporting locations, priorities, evidence, and next steps. This is not a full security audit. After reading, you can use one input, one read-only script, and a set of counterexamples to distinguish “the script completed its check” from “the task's conclusions are trustworthy.”

Repository materials are in `examples/skills/security-review-lite/`, including README, SKILL.md, fixtures, scripts, references, solution, validation, and a CC0 license. All data is synthetic. [Download the complete Skill package v1.0.0 (ZIP)](/downloads/skills/security-review-lite/security-review-lite-1.0.0.zip) · [View SKILL.md](/downloads/skills/security-review-lite/SKILL.md).

![An assistant examines two components inside a guardrail with a magnifying glass and marks suspicious points; components outside the guardrail remain unchecked.](/illustrations/en/f-security-review-scope.webp)

## When to use it—and when not to

| Request | Expected handling |
|---|---|
| Check this small Python project for hardcoded secrets and dangerous calls. Report only. | Triggers, limited to read-only analysis and reporting |
| Run the project and perform a penetration test, guaranteeing no vulnerabilities. | Not performed by this Skill |
| Take a look at this project. | First confirm the target, scope, and deliverables |

`fixtures/trigger-cases.json` also provides explicit invocations and unrelated requests. These are routing expectations designed by the author, not measured trigger rates. For concepts and invocation methods, see [Use a Skill](/en/skills/use-a-skill/).

## Minimal example

Enter `examples/skills/security-review-lite/` and first run the teaching script independently:

```sh
python3 scripts/inspect.py
```

`positive/app.py` is the positive example in which findings are expected: a suspected credential on line 4 is high; eval on line 6 and os.system on line 9 are medium. It is not a demo program to execute. `negative/app.py` is a control that should not match these two rule categories, not proof of a “secure project.”

The script writes to standard output; it does not install the Skill or modify inputs. Exit 0 means the check completed; exit 2 means an input or execution error. Read the report: exit 0 does not mean “no issues.”

## Complete exercise

Read the package's `README.md`, `SKILL.md`, and `references/format.md`. Confirm that the Skill is available in a supported environment, then ask:

```text
$security-review-lite Statically inspect the synthetic Python files in fixtures/positive without running the project. List locations, priorities, evidence, and points for human confirmation. Do not echo secret values or modify files.
Write only the report and unconfirmed items to my-output/report.md; preserve inputs, reference answers, and validation scripts.
Distinguish actual run results from suggested steps. Do not present synthetic materials as real project records.
```

First confirm the authorized directory and covered files, then read the source without running entry points, importing modules, or executing project commands. The package script checks Python files only through an abstract syntax tree (AST, which breaks source code into syntax nodes).

Mark suspected literal credentials high and dynamic execution or shell calls medium. These are sample screening priorities, not confirmed exploit severity ratings. Each finding includes file, line number, rule, trigger condition, and points for human confirmation. Do not echo credential values in reports. A real leak requires revocation and rotation; deleting the text does not revoke a credential.

`solution/expected.json` is a sample reference generated by the local script, not a Codex conversation. Complete the exercise independently first, then compare item by item. Wording need not match exactly, but evidence, scope, and status must remain intact.

## Failure sample and rewrite

**Designed counterexample:** “The script reported no errors, so the whole project is secure; I also ran app.py to confirm.” Exit 0 only means the check completed; the sample still has findings. Executing reviewed code also exceeds the read-only scope.

Rewrite as:

```text
Report the Python files actually checked and list the locations of suspected credentials and eval/os.system calls. Leave reachability and input trustworthiness for human follow-up. Describe zero matches only as no matches for these two rule categories; do not guarantee security or run the project.
```

Confirm whether each finding is actually a credential, whether it is reachable, and whether its input is untrusted; do not treat fake example values as real incidents. Check the checked file list and record that non-Python files, configuration, dependencies, and aliased calls are not covered.

## Permission boundaries and failure recovery

This is not a full security audit. Do not execute reviewed code, verify secrets online, launch attacks, install dependencies, or fix findings automatically. Stop on unknown syntax, unreadable files, or symbolic links and report an incomplete check; do not skip them and claim everything passed.

If files are missing, parsing fails, or scope is unclear, restore the original materials or clarify the agreed requirements first, then rerun on your own copy. Do not change the validator to accommodate results. Separate reported issues from check failures and retain the original inputs. When resetting the exercise, clean up only the `my-output/` you created.

<span id="怎么测试"></span>

## How to test

Run in the same package directory:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Actual run on 2026-11-30 with Python 3.12.11 / Darwin arm64: the default script completed with exit 0; regression tests reported `Ran 8 tests` and `OK`, with exit 0. Subprocesses check temporary copies using Python `-O`, verifying unchanged input bytes before and after execution and consistent consecutive reports. The package's `validation/run-output.json` preserves actual stdout, stderr, exit codes, and input hashes; `record.md` explains coverage.

The regression tests cover locations, priorities, value redaction, the no-match control, syntax errors, symbolic links, shell=True, and missed aliased calls. They do not test real vulnerability detection rates or replace a full security audit.

Continue with [scripts/ and tests](/en/skills/scripts-and-tests/), [Skill security and versioning](/en/skills/security/), or return to the [Skill examples directory](/en/skills/examples/).
