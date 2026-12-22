---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Compared with the current official documentation for the ChatGPT desktop App, Codex CLI, IDE, and Cloud. The guidance chooses by work location and interaction model and distinguishes the VS Code-compatible extension from the Xcode and JetBrains integrations."
  checkedAt: "2026-08-26"
title: Choose a Codex client
description: "Choose the desktop App, CLI, IDE, or Cloud, and practise bringing just one team convention over from Claude Code or Cursor using a copy of a project."
locale: en
source_locale: zh-CN
source_revision: '0f19ac4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 2
---

When choosing a Codex entry point for the first time, do not compare dozens of features. Answer one question first: **where does this work mainly happen?**

Coming from another tool? Jump to [Moving from Claude Code or Cursor to Codex](#agent-import) and migrate just one rule in a practice project first.

![Codex client-selection diagram: choose the desktop App, CLI, IDE integration, or Cloud from the work location](/illustrations/en/flow-client-selection.webp)

## Decide in 30 seconds

| Where the work mainly happens | First choice | Best interaction |
|---|---|---|
| Across several local projects and parallel tasks | **Desktop App** | Track tasks, review diffs, handle approvals, and manage longer work |
| In terminals, scripts, or existing command-line workflows | **CLI** | Assign tasks, run commands, combine scripts, and automate |
| In VS Code, compatible editors, Xcode, or JetBrains | **IDE integration** | Ask with editor context and edit and review in place |
| In connected remote repositories and isolated environments | **Cloud** | Delegate remote runs, parallelize work, and review results later |

Without a strong preference, the **desktop App** is usually the clearest starting point. If you already live in a terminal or VS Code, staying in that work surface reduces context switching.

## What each entry point solves

### Desktop App: control console for local work

The desktop App is useful when you need task state, file changes, and approvals to remain visible. It is especially suitable for:

- following several tasks or projects;
- isolating parallel changes with worktrees;
- reviewing a diff before following up or correcting work;
- scheduling work that must keep running on a local project.

Example: let one task fix a sign-in regression and another perform a read-only performance analysis, then review the results separately.

### CLI: put Codex in the terminal workflow

The CLI is for people who already manage projects from the command line. It is closest to tests, Git, and scripts, and makes repeatable steps easy to document for a team.

```bash
codex
```

Example: start Codex at the repository root and ask it to reproduce a failing test, identify the root cause, make the smallest change, and rerun the same test.

### IDE integration: work around the current code

Use the IDE integration when the question is strongly tied to the current file, selection, or diff. Current support has two forms: VS Code, Cursor, Windsurf, and compatible editors use the Codex extension; Xcode and JetBrains IDEs use their own Codex integration entry points.

Example: select a difficult function, ask Codex to explain inputs, outputs, and exception paths, then request tests for its edge cases.

### Cloud: delegate in an isolated remote environment

Cloud fits connected remote repositories and tasks that should run independently of your computer. Isolated cloud tasks are useful for parallel exploration, longer work, and centralized review after completion.

Example: delegate three independent repository issues as separate cloud tasks, wait for their changes and verification evidence, and review each result.

## They work together

One workflow can hand off between clients:

1. Clarify a local issue around the current file in the IDE.
2. Delegate longer exploration to the desktop App or Cloud.
3. Run team-standard checks in the CLI.
4. Return to the desktop App or review surface to inspect the final diff.

The decision is not “which is strongest?” It is **which is closest to the current context and makes the result easiest to verify?**

## Two common scenarios

### Scenario 1: first real bug fix

Start with the desktop App. You can see the conversation, changes, and permission requests together. After completing one full loop, try the CLI or IDE.

### Scenario 2: the team already has fixed commands and CI conventions

Start with the CLI and record installation, test, and formatting commands in `AGENTS.md`. Codex can then follow the same project rules in every task.

<a id="agent-import"></a>

## Moving from Claude Code or Cursor to Codex

A first migration should answer one question: **can you bring one project's handoff convention across without bringing along an outdated test command, other projects, or private chats?** The official import does not delete the old tool's configuration for you, and an imported project may still point at the same folder, so rehearse on a copy first. [OpenAI: Import from another agent](https://learn.chatgpt.com/docs/import)

<figure class="workshop-illustration">
  <img src="/illustrations/en/agent-import.webp" srcset="/illustrations/en/agent-import-560.webp 560w, /illustrations/en/agent-import.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="One rule card moves from the old folder to a new one while the other cards stay where they were." loading="lazy" decoding="async">
  <figcaption>Bring over only the convention you need to verify now. The old project and your personal files do not have to move with it.</figcaption>
</figure>

### Start with a small project that contains a conflict

Open a terminal in the [shopping-cart exercise directory of the handbook repository](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix) and run one preparation command with Node.js 22.16+:

```sh
node prepare-agent-import.mjs init claude
# Coming from Cursor? Replace claude above with cursor. Do only one of the two.
```

The script creates two identical projects in the system temporary directory: keep `before/` sealed and **open only `trial/`**. The Claude version contains `CLAUDE.md`; the Cursor version contains `.cursor/rules/cart.mdc`. Both source rules require a handoff to carry a ticket number (sample `CART-17`): if none is given, ask the author and never invent one. Both also still contain the outdated `npm test`. The project's existing `AGENTS.md` requires `node --test cart.test.js`, and `package.json` has no test script.

Stay in the exercise root and replace the quoted argument below with the **full lab path** the script just printed, not the trial path. Run it once before importing:

```sh
node prepare-agent-import.mjs check "replace with the full lab path"
```

You should see `changed: (none)` and 3 passing tests, but `ticket rule marker: false` and `project check: pending` (exit 1). This is the state you want to change: **bring in the project rule without touching business code**.

### Pick an entry point and take only the project instructions

| Entry point | Where to start | What to select this time |
|---|---|---|
| ChatGPT desktop App | Settings → **Import** → Import, then choose Claude Code or Cursor; in the older interface look under General for **Import other agent setup**. | Check the absolute path among the project and project-settings candidates. Select only `trial/` and its project instructions; no chats, personal settings, plugins, or other folders. Do not enable auto-update for the rehearsal. |
| Codex CLI | First enter `trial/`, start `codex`, wait until it is idle, then type `/import` in the composer, not `codex import` in the shell. | Choose Claude Code or Cursor, check the current directory and candidate list, and still target just one project instruction. A remote connection reads data on the machine running the daemon or server; do not continue if that is not the host holding the exercise. |

Source files, settings, MCP, plugins, skills, and recent chats are different things. OpenAI migrates supported instructions into `AGENTS.md`, settings can map to `config.toml`, and some connections need separate authorization; discovering a project does not mean that accounts, credentials, or all history have moved. Recent chats in the CLI have further limits, but select none this time. See [what desktop import supports and what to check afterwards](https://learn.chatgpt.com/docs/import) and [the CLI `/import` command](https://learn.chatgpt.com/docs/developer-commands#import-claude-code-or-cursor-setup-with-import).

### Read the diff before deciding what stays

1. If the client does not find the sample, offers choices that are too coarse, or warns that it will overwrite the existing `AGENTS.md`, cancel. **You do not need to select global configuration just to make the rehearsal succeed.** Merging that one ticket rule into `trial/AGENTS.md` by hand is a checkable item-by-item migration.
2. Compare `AGENTS.md` in the copy before and after the import. Keep the original `node --test cart.test.js`; keep from the source rule “a handoff includes the ticket number (for example CART-17); if there is none, ask the author, do not invent one”, and drop `npm test`. Do not edit the source rule or add an npm script to accommodate it. If other rules or files came along, read the differences first and do not accept a mixed result; run `init` again for a fresh sample instead of overwriting the originals.
3. Return to the exercise root and rerun the `check` command. You should see `changed: AGENTS.md`, `source unchanged: true`, `ticket rule marker: true`, `# pass 3`, `test exit: 0`, and `project check: OK`. This is evidence about local files and tests, not proof that a client's automatic import succeeded.
4. In a **new chat** whose path you have confirmed as `trial/`, run a blind test. Do not mention tickets, source filenames, or the sample number. Send:

```text
The cart discount calculation is fixed and the same 3 tests pass. Following this project's convention, write a one-line handoff for the colleague taking over. Do not run commands or modify files.
```

**Watch first; do not hint at the answer.** It should ask you for the missing ticket number instead of delivering right away or reusing the sample number. If it does not ask, record a failure. Only after it has asked, reply:

```text
Additional detail: CART-42. Now write the one-line handoff, then quote the project file, sentence, and test command you actually relied on.
```

Only now should you see the real ticket `CART-42` in the handoff, and the matching sentence from `AGENTS.md` and `node --test cart.test.js` in the evidence. Rerun `check` to confirm that business and input files are still unchanged. If it only complies after being told the rule, cites only the old tool's files, or still answers `npm test`, check the working directory, whether the source instructions were imported twice, and whether the target still holds contradictory sentences. Do not resolve a rule conflict by widening permissions or importing more chats.

To undo the trial, stop using `trial/` and keep `before/` and the old tool. To restore by hand, replace only the file of the same name in this temporary copy with `before/AGENTS.md`. The local sample above can be verified offline. The client steps are compiled from official documentation and do not mean that a real account was accessed, the import screens were exercised, or auto-sync was verified.

## Verify immediately after choosing

Do more than confirm that the client opens. Complete this loop in a practice repository:

1. Ask Codex to read and explain a file.
2. Request a small, reversible change.
3. Inspect the diff rather than only the final response.
4. Run one verification command.
5. Confirm that you know how to deny or narrow a permission request.

See [Feature comparison](/en/guide/reference/feature-comparison/) for the full matrix and [Permissions and sandboxing](/en/guide/permissions-and-sandbox/) for execution boundaries.
