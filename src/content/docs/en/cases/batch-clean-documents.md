---
caseCategory: office
directoryOrder: 80
title: Preview First, Then Batch-Clean Messy Documents
description: Learn how to organize a batch of documents with inconsistent names, formats, and fields without losing the originals.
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
  summary: The standard-library reference implementation, independent validation, and designed failure samples were run; reader testing, a second human review, and browser visual acceptance were not performed.
  environment: Darwin arm64 / Python 3.12.11; offline standard library, independent of a particular Codex client.
  evidence:
    - label: This page's execution summary and records in the materials
      href: /cases/batch-clean-documents/#verification
assets:
  - path: /downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip
    purpose: Synthetic messy documents, preview and undo scripts, reference results, and failure samples
    license: CC0-1.0
    version: 1.0.0
locale: en
source_locale: zh-CN
source_revision: '03b75ef'
translation_status: draft
translated_at: 2026-11-30
---

This page answers: “How do I organize a batch of documents with inconsistent names, formats, and fields without losing the originals?” Afterward, you will be able to review a preview first, turn three synthetic plain-text documents into standardized copies and a field table, and undo the generated output from this run.

You need to be able to provide local materials to Codex. Reading and manual checking do not require programming; running the bundled reference script requires Python 3.10+. The time estimate is editorial and has not been timed with readers.

![Messy documents pass through a preview gate before becoming tidy copies, while originals remain in a separate tray](/illustrations/en/b-document-preview-gate.webp)

## How this differs from the “organize files” exercise

[Organize files: what about duplicate names?](/en/guide/context/file-and-folder-context/#organize-files) practices directory context and name collisions. This page does not move a pile of files around. Instead, it handles field aliases, date formats, and structure **inside files**, while producing a field table with traceable sources.

The scope is three UTF-8 plain-text files, not Word styles, PDF layout, or scan recognition. Filename normalization is only part of the deliverable; the original txt files always remain.

## Minimal example and materials

In `零散记录 甲.txt`, `日期：2026/06/03` and `主题：选题会` become `documents/2026-06-03_DOC-01.md`, while the field table records `DOC-01,2026-06-03,选题会,角色甲`. Only outer whitespace is trimmed from the body; “确认两篇草稿” is not polished or rewritten.

Repository materials directory: `examples/complete-workflows/creator/batch-clean-documents/`. All personal-name slots use synthetic roles, and the materials are CC0 1.0. [Download the complete exercise pack v1.0.0 (ZIP)](/downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip), or just read the [README](/downloads/batch-clean-documents/README.md).

| Material | Contents |
|---|---|
| `brief.md`, `input/rules.md` | Change scope, field aliases, date and naming rules |
| `input/*.txt` | Three synthetic documents with inconsistent naming and colons |
| `prompts/` | Read first, preview and execute next, then verify |
| `solution/clean.py`, `solution/preview.json`, `solution/reference/` | Standard-library reference tool, preview, and deliverable copies |
| `validation/` | Independent expected values, input hashes, failure/rollback tests, and records |

## 1. Preview must come before execution

```text
Read brief.md, input/rules.md, and the three txt files without looking at solution.
List source names, target names, IDs, dates, titles, owners, and decisions about body handling.
Normalize dates to YYYY-MM-DD; map ID/编号, 主题/标题, and 内容/正文 according to the rules.
Output preview.json first without writing final documents, and wait for me to check the three mappings.
Stop on missing fields, duplicate IDs, unknown fields, or invalid dates; do not guess.
Leave originals untouched; write results only to a newly created my-output/.
```

Check every target name and date manually, and look for accidental body edits or deletions. A preview is more than a count saying “3 files will be processed.” The pack's `prompts/02-produce.md` requires stopping here for confirmation, rather than automatically chaining preview and execution in one instruction.

The reference tool's preview command follows. Run it in the materials directory with Python 3.10+:

```sh
python3 solution/clean.py preview --plan preview.json
```

It does not generate final documents. The preview includes each source file's SHA-256—a fingerprint for detecting byte changes—and complete fields. It rejects an existing same-named preview rather than overwriting it; review it and choose a new name.

## 2. Generate copies and a field table after confirmation

After confirming the preview, run these separately:

```sh
python3 solution/clean.py apply --plan preview.json --output my-output
python3 validation/check.py --output my-output
```

The deliverables are three `documents/*.md` files, `fields.csv`, and `execution.json`. The tool rereads originals and compares the complete preview with current contents; it stops if inputs changed or the preview was hand-edited. The output directory must not exist: an existing directory is neither overwritten nor automatically given a suffix.

The independent validator does not call the cleaning function. It uses three fixed sets of expected values to check naming, bodies, fields, and original hashes. Open all three documents manually as well: IDs, dates, and owners must match their originals one to one. A correct file count does not mean correct contents.

## 3. Incorrect example and rewrite

**Designed counterexample:** “Put every document in one format, overwrite duplicate names, and fill in any missing owner.” This confuses identical names with identical content and invents records.

Rewrite: “List missing fields as issues; do not invent names. Review the three mappings first; stop if the new directory already exists. Keep originals and standardize structure in copies.” Negative tests actually cover stale previews, modified previews, repeat execution, and rollback after edits; they are not a model conversation transcript.

## 4. Undo without losing later edits

Undo only this run's unchanged generated output:

```sh
python3 solution/clean.py rollback --output my-output
```

Rollback deletes **the entire output directory from this run**, leaving originals unchanged. Before running it, confirm whether the deliverables are still needed and save a separate copy if necessary. The tool checks the execution manifest, file hashes, and extra files/directories. It rejects deletion if output was edited, originals changed, or files were added, preserving the state for human inspection rather than forcing cleanup.

| Symptom | Next step |
|---|---|
| Inputs changed; preview is stale | Read the diff, regenerate with a new preview name, and confirm |
| Output already exists | Keep the old directory and use a new, unused target path |
| Missing fields or duplicate IDs | Check the original materials; do not modify the validator to bypass checks |
| Rollback rejected | Inspect the execution manifest and later changes, save content to retain separately, then decide manually |

- [ ] A human confirmed all three previews, not merely the count.
- [ ] All three documents and the field table correspond item by item, with no body rewriting.
- [ ] Input hashes are unchanged, and the execution manifest traces sources.
- [ ] Rejection and rollback were tested in a temporary copy; the final delivery directory remains.

Continue with [verifying results](/en/guide/quality/). This example's rollback depends on leaving originals untouched; it does not promise to recover arbitrary overwritten files.

<a id="verification"></a>

## Execution record and scope

On 2026-11-30, the author ran the reference implementation, `python3 validation/check.py`, and `python3 validation/test_failures.py` on Darwin arm64 / Python 3.12.11; all exited 0. Independent checking printed:

```text
CHECK PASS: 3 names, bodies, fields; input hashes unchanged
```

Validation or execution subcommands for failure samples exited 1 as expected; after confirming rejection, the test script exited 0. Full commands, literal output, and exit codes are in the materials' `validation/record.md`. Input SHA-256 values are in `validation/input-manifest.json`.

No site build, real client task, or reader timing was performed; chart visuals, natural-language judgments, and illustrations await human acceptance. Passing scripts cover only this exercise's fixed materials and agreed structure.
