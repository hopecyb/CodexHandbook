---
legacyVerification:
  status: verified
  products: App / CLI / IDE / Cloud
  basis: "Checked the CLI's local help for resuming sessions and the official Cloud documentation; local files, commits, and remote results are accepted separately."
  checkedAt: '2026-11-30'
title: Threads, tasks, and projects
description: Understand how conversations, tasks, and project workspaces relate.
locale: en
source_locale: zh-CN
source_revision: '46569b4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
---

Different products may use slightly different terms. This handbook uses:

- **Project / workspace**: the folder or repository root linked to Codex
- **Thread / conversation**: a continuous exchange in which context accumulates
- **Task**: work with a specific goal, possibly involving several tool calls

People often blur these terms together, then wonder:

- Why does Codex still remember something I said earlier?
- Why does it keep following the old direction after I change the question?
- Why start a new thread in the same project?

The project determines where Codex works, the thread determines which conversation it continues, and the task defines what you want done now. Keeping the three separate makes many habits easier to understand.

![Illustration: a cutaway view of a large project box holding several task folders, each containing a few conversation threads](/illustrations/en/threads-tasks-projects.webp)

## Separate the three levels

- **Project / workspace**: the repository or folder you bring Codex into
- **Thread / conversation**: the current continuous chat between you and Codex
- **Task**: a specific goal within that chat

One project can have many threads.
One thread can contain more than one task.
Problems often start when the task changes but the thread still carries the old context.

<span id="state-after-close"></span>

## What is left after you close the chat?

Suppose you and Codex edited an event notice, you closed the window, and the next day a colleague says “I never got it”. Do not ask Codex to do it all again yet. **Closing a window does not undo what was written to disk, and saving on your machine does not send anything to a colleague.** Follow what you actually did yesterday:

<figure class="state-map">
  <figcaption><strong>One notice, four places to look for a record</strong> · Every arrow needs a matching action; these are not four copies that sync automatically.</figcaption>
  <img src="/illustrations/en/state-after-close.webp" srcset="/illustrations/en/state-after-close-560.webp 560w, /illustrations/en/state-after-close.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="A speech bubble, a folder, and a bound stack of cards on a desk, with a separate cloud-shaped tray hanging apart." loading="lazy" decoding="async">
  <ol>
    <li><strong>Discussed in a session</strong><span aria-hidden="true"> → </span>Chat history: you can recover what was asked; text saying “done” is not a file.</li>
    <li><strong>Written to a file</strong><span aria-hidden="true"> → </span>The actual working directory: open the notice to check what reached the disk.</li>
    <li><strong>Selected changes and committed</strong><span aria-hidden="true"> → </span>Local Git history: a commit records the selected changes, which may not include this notice.</li>
    <li><strong>Delegated separately to Cloud</strong><span aria-hidden="true"> → </span>The cloud task page: check the remote diff; viewing it does not update your local directory.</li>
  </ol>
</figure>

| After reopening, what are you looking for? | Look here first | What counts as found? |
|---|---|---|
| The deadline agreed yesterday | The original session in the original client; in the CLI, `codex resume` lets you pick from saved sessions | You find that sentence. Starting a blank chat is not the same as restoring the old one. |
| The notice edited yesterday | The folder you ran the task in; if you used a separate worktree, look in that worktree, not only the main directory | Open the actual file and check the date. In a Git repository, `git status --short` shows uncommitted state; no output does not mean the file does not exist. |
| A version you can hand to someone else | For a `notice.md` at the repository root: run `git show HEAD:notice.md` on the target branch to read that version; for other files use the path relative to the repository root | Body and date are as expected. Note the version with `git rev-parse --short HEAD`; if a colleague will fetch it from the remote, also check the commit of the remote branch or PR. |
| Background work started on the web | The corresponding Cloud task: status first, then logs and diff | “Waiting for input”, “completed”, and “merged” are different states. To use the result locally you still have to fetch or apply the changes through the flow you chose. |

**One-minute self-test:** in a practice directory you just created, ask Codex to write a single line of a made-up notice without committing. Note the path, close the chat view, and reopen the file with your file manager. Reading that line proves only that the file was saved; it does not prove it was committed or pushed, or that some background task is still running. An unsaved editor buffer is not on disk either.

To resume in the CLI, check `codex resume --help` first; for where cloud tasks run, see [OpenAI's Cloud documentation](https://learn.chatgpt.com/docs/cloud). For someone else to take over tomorrow, give them **the file location, the version, and the next unverified item**, not “see yesterday's chat”.

## Practical advice

- **Start a new thread** when the topic changes to avoid interference from old context.
- For a long task, define phases and checkpoints; see [Prompts for long-running tasks](/en/prompts/long-running-tasks/).
- To continue across conversations, prepare a handoff summary; see [Handoff and resume](/en/guide/agent-work/handoff-and-resume/).

## Common misunderstandings

### 1. Should I always use the same thread in the same repository?

Not necessarily. The repository can stay the same while the task changes. Once the topic changes, old context may become noise.

### 2. Does a new thread mean losing all context?

That is not always a bad thing. Often you need to drop irrelevant context and carry forward only what matters for this task.

### 3. Are task and thread the same thing?

No. A thread is like a container; a task is one piece of specific work within it.

The project defines where Codex works, the thread defines which history it carries, and the task defines what it must accomplish now.
