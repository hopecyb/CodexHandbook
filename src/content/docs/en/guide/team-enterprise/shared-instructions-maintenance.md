---
title: Maintaining shared instructions and Skills
description: Establish review, versioning, deprecation, retirement, and quarterly health checks for shared AGENTS.md files and Skills; practice pruning rules with synthetic counterexamples.
contentType: guide
audiences: [team, developer]
level: intermediate
outputs: [markdown, json]
sidebar:
  order: 40
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Python scripts checked rule dispositions, input hashes, and exception branches for fixed synthetic materials; Codex loading, Skill triggering, and team deployment were not tested. Independent review is still pending.
  environment: Darwin / arm64, Python 3.12.11, standard library.
  evidence:
    - label: Actual execution and verification boundaries for this page's fixed materials
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
assets:
  - path: /downloads/shared-instructions/shared-instructions-1.0.0.zip
    purpose: Bloated-rule counterexamples, a disposition register, CHANGELOG and weekly-report templates, and validation scripts
    license: CC0-1.0
    version: 1.0.0
locale: en
source_locale: zh-CN
source_revision: '70d8845'
translation_status: draft
translated_at: 2026-11-30
---

When shared instructions keep growing, the missing piece is usually not another rule but clear responsibility for edits and removal, plus an exit mechanism. After reading, you can turn an `AGENTS.md` or Skill edit into a change with an owner, review evidence, a migration plan, and a rollback path.

This page manages the lifecycle of files. For writing instructions, see [Writing effective instructions](/en/guide/customization/agents-md/writing-effective-instructions/); for loading relationships, see [Scope and precedence](/en/guide/customization/agents-md/scope-and-precedence/); for permission layers, see [Team rules strategy](/en/guide/customization/rules/team-rules/). Instruction files do not replace actual permission controls.

![An oversized stack of rule cards passes through a review station; a few enter the everyday folder while others go into specialized drawers and an archive box](/illustrations/en/c-shared-rules-pruning.webp)

## Minimal practice: one owner follows each change through

Register four items for each shared file first: maintainer, backup, applicable directories, and review date. Any team member can propose changes; the maintainer owns merging, with affected process owners participating in review. For changes to permissions, external writes, or data scope, also obtain confirmation from the relevant administrator or security owner. Do not replace a named roster with “whoever finds it owns it.”

```text
Inventory this shared-instruction change without deploying it directly.
Inputs: original rules, proposed rules, and one failure sample.
Outputs: keep/rewrite/move out/delete for every rule, affected callers, verification, and rollback paths.
Done: every rule has a disposition; mark changes missing an owner or replacement entry point as pending.
```

These roles are team conventions, not built-in Codex approval features. If independent review is unavailable, label the work as author self-checking and obtain a review before expanding the sharing scope.

## Complete example: from bloated rules to a maintainable candidate

Repository materials directory: `examples/complete-workflows/team/shared-instructions/`. You can [download the complete materials package v1.0.0 (ZIP)](/downloads/shared-instructions/shared-instructions-1.0.0.zip); extract it and open this directory. `brief.md` defines scope, `starter/` supplies inputs, `prompts/` provides three tasks, `solution/` holds reference answers, and `validation/` stores checks and actual records. All materials are synthetic designs released under CC0.

**Incorrect example (a designed counterexample, not a recorded model failure):**

```markdown
- R01: Verify before any change.
- R02: Run the old validation command for all changes.
- R03: Skip checks when rushing a weekly report; otherwise use the new validation command.
- R04: Make output elegant, efficient, and as detailed as possible.
- R05: Read all historical weekly reports and run the full release process for every task.
- R06: Keep last quarter's temporary export convention, with no owner or expiration date.
```

The problem is not that a particular line count inevitably causes failure. Exceptions cancel key verification requirements, processes are unrelated to the task, and nobody retires old conventions. Do not turn “we shortened the file” into “we proved the model follows instructions better.”

The pruned candidate follows this order, recording each disposition in `solution/rules.json`:

| Rule | Treatment | Delivery evidence |
|---|---|---|
| R01 | Retain verification before all changes | The concise instructions still require verification |
| R02, R03 | Deprecate the old command, rewrite the new rule, and remove the skip exception | Replacement entry point and failure handling |
| R04 | Delete empty wording | Accept based on actual artifacts, command results, and untested items |
| R05 | Move the specialized process out | Read `release-review.md` only during release review |
| R06 | Deprecate and pause the old process | Owner, migration decision, and retirement date |

The reference instructions retain three main points: run this exercise's validator after changes, deliver actual evidence, and read the specialized file only during release review. `release-review.md` is merely a workflow draft that could later become a Skill, not an installed Skill. For packaging it properly, see [Create your first Skill](/en/skills/create-your-first-skill/).

## Connecting review, versions, and change records

Submit one pull request (PR) per change: a proposal for the team to review the diff. Do not combine a validator entry-point update with broader external-write permissions.

1. **Proposal**: record reproduction inputs, the problem, file scope, and rule IDs. Done means a reviewer can reproduce the contradiction.
2. **Review**: check normal tasks, conflicting tasks, missing input, and failure recovery; for Skills, also test tasks that should and should not trigger. Done means every item has a result or is explicitly marked untested.
3. **Release**: identify the exact file version by Git commit and name the instruction package with a team-defined version number. Done means the version, CHANGELOG, caller migration, and announcement correspond.
4. **Observe**: recheck the same samples, changing only one main factor at a time. Pause distribution on a regression rather than adding exceptions until nobody understands them.

Version numbers are a maintenance convention, not an instruction precedence mechanism Codex recognizes automatically. Do not assume changes to a shared template automatically synchronize other repositories or personal copies.

Copyable CHANGELOG template:

```markdown
## <version> · <date> · <candidate/released/deprecated>
- Owner, backup, reviewer, PR, and merge commit:
- File scope, applicable directories, and Skill trigger conditions:
- Rule-by-rule additions/rewrites/moves/deletions and reasons:
- Previous callers, replacement entry points, migration, and announcement:
- Verification inputs, commands, outputs, exit codes, and unverified items:
- Known-good version, rollback owner, restoration steps, and rechecks:
- Deprecation date, retirement date, and review owner:
```

In the materials, `templates/CHANGELOG.md` is a blank template and `solution/CHANGELOG.md` is a completed designed candidate; neither represents an actual deployment.

## Resolving conflicts: find the source, not another “highest-priority” rule

Preserve the smallest failing input and record the working directory, file versions, instruction sources that actually apply, task requirements, and observed behavior. Check loading relationships using [Scope and precedence](/en/guide/customization/agents-md/scope-and-precedence/). A model saying “I read it” does not establish that every file took effect.

Then handle each category: check the script entry point for obsolete commands; edit the relevant files for contradictory parent and child instructions; narrow trigger conditions for mistaken Skill triggers; route execution blocked by permission controls to the responsible owner rather than editing instructions to bypass controls. After loading-related edits, verify with a new run; this exercise contains no client-loading evidence.

For rollback, first stop distribution and new tasks, preserve the current diff and failure evidence, restore a confirmed known-good file version, and rerun the same samples. If the old version already contained a skip-check exception, do not equate “restored the old version” with restored correct behavior. Pause, resolve the conflict, and recheck. File rollback does not undo external operations that already occurred.

## Deprecation and retirement: deleting a file does not end its use

Record the deprecation date, replacement entry point, migration owner, and retirement date first, then inventory repository references, template copies, and distributed Skills. Keep clear notices during migration and stop adding features to the old entry point. At the deadline, confirm that callers have migrated before removing distributed copies; retain Git history and change records.

Retiring a Skill also requires checking its actual installation location and reference sources; this page assumes no universal uninstall command. Mark real installation, permission revocation, and recovery from external actions as untested individually when they have not been tested.

<span id="验证固定材料不把静态检查当成行为保证"></span>

## Verify fixed materials without treating static checks as behavior guarantees

Run in the materials directory:

```sh
python3 validation/check.py --rules starter/rules.json
# Expected failure, exit code 1: FAIL: conflicting active rules: R02/R03
python3 validation/check.py
# Exit code 0: PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# Also outputs SELF-TEST: PASS (15 cases)
```

The author's self-check environment was Darwin / arm64, Python 3.12.11. All three commands above were actually run: the deliberately conflicting input exited 1, while the reference materials and exception-branch self-test both exited 0.

The script checks input hashes, rule IDs, fixed dispositions, maintenance fields, synthetic budgets, and statistics; `active=3` refers to the three items still maintained after keeping, rewriting, and moving rules out. It does not parse arbitrary natural-language contradictions or verify actual Skill triggering. Full run records are in the materials' `validation/record.md`. On a hash failure, restore original materials rather than altering the manifest to fit results; for missing fields, complete your own candidate first, then validate.

## PR checklist and quarterly health check

Copy for each PR:

- [ ] Every affected rule has a disposition, owner, and applicable scope.
- [ ] General rules and specialized processes are separate; pointers specify trigger conditions.
- [ ] Normal tasks, conflicts, missing input, and failure recovery have evidence or an untested note.
- [ ] Skills include trigger and non-trigger samples; instructions are not treated as permission controls.
- [ ] Version, migration, announcement, rollback, recheck, and retirement dates are complete.
- [ ] Affected parties have reviewed the change; independent review and author self-checks are distinguished accurately.

Perform an additional health check each quarter; do not wait until then to fix obsolete commands:

- [ ] Owners and backups are still maintaining the files, and review dates have not expired.
- [ ] Each command runs in the agreed environment, and inputs still match completion criteria.
- [ ] Duplicates and contradictions are consolidated, and unused rules have deprecation decisions.
- [ ] Every moved-out process is reachable from its trigger entry point; no documents are orphaned.
- [ ] Representative Skill samples, dependencies, and boundaries have been reviewed.
- [ ] Old-copy migration is recorded, and rollback samples have this quarter's results or reasons they remain untested.

Include retrospective time and repeated runs in team effort. Continue with [Cost and usage guardrails](/en/guide/team-enterprise/cost-and-usage-guardrails/).
