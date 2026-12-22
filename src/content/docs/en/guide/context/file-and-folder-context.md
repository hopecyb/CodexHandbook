---
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; bundled local sample."
  summary: "Preview writes nothing; a temporary copy rehearses the moves, item-by-item rollback, and refusal on conflicts."
  evidence:
    - label: "Sample, acceptance rules, and how to rerun"
      href: /downloads/file-organizer/README.md
assets:
  - path: /downloads/file-organizer/file-organizer-1.0.0.zip
    purpose: "Preview of 6 files, 3 approved moves, and rollback on a copy"
    license: CC0-1.0
    version: 1.0.0
title: File and folder context
description: Identify relevant files and avoid unrelated noise.
locale: en
source_locale: zh-CN
source_revision: '102caf2'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 20
---

Do not just say “please change this.” Tell Codex which files to inspect and which to leave alone.

You may know the problem is in a particular directory. If you do not set a clear scope, Codex may bring unrelated files into the task.

<span id="organize-files"></span>

## Tidying messy files: hand over a preview list first

Your desktop holds two receipts with the same name, one for 36 yuan and one for 30. You want the material sorted, not Codex guessing which one to keep. [Download the file-organizing exercise (ZIP)](/downloads/file-organizer/file-organizer-1.0.0.zip), unzip it, and open the folder inside. Practise on its 6 files, not on your own Downloads folder. File names and contents are in Simplified Chinese.

<figure class="workshop-illustration">
  <img src="/illustrations/en/organize-files.webp" srcset="/illustrations/en/organize-files-560.webp 560w, /illustrations/en/organize-files.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Two receipts stamped with the same round mark lie in different places, on the desk and in a filing slot, next to an adjustable sorting list." loading="lazy" decoding="async">
  <figcaption>The same name is no reason to overwrite. Put where each of the two currently is into the preview, then decide what to move.</figcaption>
</figure>

The package has two naming rules: `纪要-*.md` (minutes) goes into `会议`, and `票据-*.csv` (receipts) goes into `账单`. Match the original file names without converting characters.

**Read-only first; send this to Codex:**

```text
First read the sorting rules in README.md, then only read starter/inbox and list each file's current location, proposed destination, and reason. The two prefix rules apply only to the root directory; keep the target directory names exactly as in the package; leave files already in subdirectories alone. For duplicate names or unclear purpose, keep the file in place and state what you need to ask me. Put the preview in the chat and stop there: no moving, creating, or deleting.
```

**You approve:** compare with `solution/preview.csv` in the package: 3 can move; the same-named receipts, the already filed receipt, and the note of unclear purpose all stay where they are. If either same-named receipt is marked “overwrite” or “deduplicate”, send the list back and do not run it.

Once checked, send: **“I approve these 3. Run `python3 scripts/organize.py rehearse --approve` from the package root and show me the actual moves and the rollback result.”** The script only organizes a newly created temporary copy. Check two things: what moved is exactly the 3 items on the list; and after rollback every path, directory, and file content matches the starting point.

## Why scope matters

When scope is too broad, several problems tend to appear:

- It reads many irrelevant files
- Unrelated information occupies the context
- It mistakes a similar file for the target
- Changes extend beyond what you expected

File and folder context gives Codex a boundary.

## Why set file boundaries

Think of guiding someone to find a document in an office:

- “Go look for it” may send them searching half the floor
- “Look only in the blue folder in the third cabinet” is much more efficient

The same applies to Codex. The clearer the scope, the less it needs to guess.

## A simple example

Name the relevant paths:

```text
Read only src/components/Button.tsx and its test file. Do not scan the entire repository.
```

This says:

- Where to look
- Where not to look
- Not to expand the scope on its own

## Common misconceptions

### 1. Should I name as many related files as possible?

Too few files leave it guessing; too many dilute the focus.
A better approach is to provide **only what the current task truly needs**.

### 2. What if I do not know where the relevant files are?

Ask Codex to narrow the scope first, and make the purpose explicit:

```text
First find the files related to the login button's styling. Do not modify anything yet.
```

Locating the files before making changes is usually more reliable than searching the whole repository and editing along the way.

### 3. Can I skip defining scope and let Codex find everything?

It can search, but the likely costs are:

- More files read
- More time
- More chance of pulling in similar files
- More risk of unexpected edits

### 4. Must I name both directories and files?

Not necessarily, but be as specific as you can.

- Know the file: name it directly
- Know only the general area: name the directory
- Completely unsure: first ask only for locating and explaining

## Three useful additions to a prompt

If you are concerned that Codex might change too much, state:

1. Which files or directories to inspect
2. Which areas not to scan
3. Which files the change will affect, before editing

In an IDE, also check that the current workspace root is correct.

## A prompt you can use

For example:

```text
First look only at `src/pages/home/` and `src/components/Hero.tsx`.
Do not scan `backend/` or `scripts/`.
If you need other files, explain why before continuing.
```

Giving Codex a file scope reduces guessing, noise, and unintended changes.
