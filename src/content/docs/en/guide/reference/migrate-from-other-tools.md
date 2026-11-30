---
title: Migrate from Other Tools to Codex
description: Compare rules, permissions, extensions, and task concepts in Claude Code, Cursor, GitHub Copilot, and Gemini CLI, then migrate and verify them individually.
contentType: reference
audiences: [developer, team]
level: beginner
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Checked official rule-file documentation for the four source tools and Codex; permissions, extensions, and tasks are conceptual mappings only, with no promise of lossless configuration or history compatibility. The three smoke tests are design examples and were not run in clients or real accounts.
  evidence:
    - label: Codex project instructions
      href: https://learn.chatgpt.com/docs/agent-configuration/agents-md
    - label: Claude Code project memory and instructions
      href: https://code.claude.com/docs/en/memory
    - label: Cursor Rules
      href: https://cursor.com/docs/rules
    - label: GitHub Copilot repository instructions
      href: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
    - label: Gemini CLI context files
      href: https://geminicli.com/docs/cli/gemini-md/
sidebar:
  order: 25
locale: en
source_locale: zh-CN
source_revision: '65e6941'
translation_status: draft
translated_at: 2026-11-30
---

Migration should preserve project conventions and verifiable working methods, not rename every setting from the old tool. This page helps you decide what can move, what needs redesign, and what must not be treated as the same object. Each of the four tools serves particular work surfaces; this page does not rank them.

To use the official import entry points for Claude Code or Cursor, follow [Choose your client: import from other Agents](/en/guide/choose-your-client/#agent-import). That page already covers practice on a copy, import boundaries, and recovery. This page does not repeat interface instructions or assume Copilot or Gemini CLI has the same import entry point.

![Four differently shaped toolboxes each provide a rule card that passes through a checkpoint into a new folder, while keys and old parts stay in their original boxes](/illustrations/en/e-migration-checkpoint.webp)

## Understand three types of correspondence first

| Label | Meaning on this page | What it does not mean |
|---|---|---|
| **Verified correspondence** | Official sources separately confirm a purpose, such as project files holding long-term conventions; documentation is what was checked | File formats, precedence, automatic imports, and model behavior are not necessarily identical |
| **Approximate correspondence only** | You can compare the problem being solved, but must reconfigure and verify it in Codex | Old settings cannot necessarily be copied directly, nor can same-named extensions necessarily run unchanged |
| **No correspondence** | A particular value or object has no one-to-one equivalent across products, such as account allowance, credentials, or session IDs | This does not mean a product lacks similar functionality or supported import paths |

This page contains no cross-product client test results. Rule-file facts rely on the official sources in each row; consult the respective official documentation for other products' versions, permission options, extensions, and session details.

## Rule files: migrate content, not loading mechanisms

The check below concerns the purpose of holding project instructions, not lossless format conversion.

| Source | Verified correspondence | Approximate parts only | Migration action |
|---|---|---|---|
| Claude Code | `CLAUDE.md` can hold project conventions → Codex `AGENTS.md` can hold project conventions | File discovery, references, memory, and scope mechanisms cannot be inferred by renaming a file | Choose one stable project convention, merge it into the target rules, and check conflicts; [official Claude Code documentation](https://code.claude.com/docs/en/memory) |
| Cursor | `.mdc` project rules in `.cursor/rules` → project conventions in `AGENTS.md` | Rule metadata, path matching, and triggers are not equivalent to Codex directory scope | Separate rule text from trigger conditions first, then choose root or subdirectory instructions; [official Cursor documentation](https://cursor.com/docs/rules) |
| GitHub Copilot | Repository instructions in `.github/copilot-instructions.md` → repository conventions in `AGENTS.md` | Path-specific instructions and support across entry points cannot be copied unchanged | Identify the Copilot entry point you actually use, check its scope, and organize instructions individually; [official GitHub documentation](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) |
| Gemini CLI | `GEMINI.md` provides project context → `AGENTS.md` provides project guidance | Hierarchical loading, imports, and refresh behavior cannot be replaced by name alone | Extract test commands, off-limits areas, and completion criteria; do not copy inapplicable paths or commands; [official Gemini CLI documentation](https://geminicli.com/docs/cli/gemini-md/) |

For Codex, the source is the [official AGENTS.md documentation](https://learn.chatgpt.com/docs/agent-configuration/agents-md). After migration, check actual sources using [Scope and precedence](/en/guide/customization/agents-md/scope-and-precedence/); the file's existence alone does not justify saying the rules are active.

## Permissions, extensions, and sessions: rebuild for each source

The table below is a migration checklist, not a source-product feature list. “Approximate” means redesign is needed in the new environment, not that field compatibility has been verified.

| Source | Permissions: approximate only | Extension mechanisms: approximate only | Session / task model: approximate only | Objects with no one-to-one correspondence |
|---|---|---|---|---|
| Claude Code | Rewrite the old workflow's read, write, execution, network, and human confirmation requirements as Codex permission checks | Assign each purpose to project instructions, a Skill, or an external connection rather than copying settings files | Write the goal, modified files, and remaining steps into a new task handoff; see the dedicated tutorial above for supported import scope | Old credentials, account allowance, and original session IDs do not directly become the same objects in Codex |
| Cursor | Reconfirm the target client, project root, and executable actions; do not reuse authorization conclusions from the old entry point | Distinguish editor capabilities from Agent workflows before choosing Codex extensions | Supply necessary files and the current diff as inputs; do not assume the original editor state has migrated | Editor layout, old credentials, and session IDs are not equivalent Codex settings |
| GitHub Copilot | Identify the actual entry point first, then check Codex local or Cloud permissions | Do not treat editor extensions, repository instructions, and external tools as one thing | Write pending work and acceptance criteria as an independent task; old chat completion status does not replace new acceptance | Copilot seats, allowance, and authentication details are not Codex seats or credentials |
| Gemini CLI | Recheck directory, execution, and network boundaries; do not reuse an old “approved” conclusion | Check dependencies and authorization by purpose, then configure in Codex; matching names do not establish compatibility | Generate a short handoff from current facts; terminal history is not a restored Codex session | Old authentication, allowance, and session IDs are not directly usable as Codex objects |

For their Codex counterparts, see [Permissions and approvals](/en/guide/foundations/permissions-and-approvals/), [Capability map](/en/skills/capability-map/), [Anatomy of a good task](/en/prompts/task-anatomy/), and [Non-interactive mode](/en/guide/cli/non-interactive-mode/). A Skill is a reusable workflow package; Model Context Protocol (MCP) connects external tools. Before choosing a mechanism, see [Choosing an extension method](/en/skills/choosing-an-extension-method/).

For specific permissions, extensions, and session settings in the source products, consult their official documentation: Claude Code at [code.claude.com](https://code.claude.com/docs/), Cursor at [cursor.com](https://cursor.com/docs), GitHub Copilot at [docs.github.com](https://docs.github.com/en/copilot), and Gemini CLI at [geminicli.com](https://geminicli.com/docs/). This page makes no claims about their defaults or cross-version compatibility.

## Minimal migration: move just one rule

Make a project copy first, leaving the original tool and source configuration unchanged. Check the target project's existing `AGENTS.md`; do not overwrite the whole file.

For example, if a source rule says that handoff reports must list checks not run, manually merge:

```md
## Handoff requirements
- On completion, list checks actually run and their results; list checks not run separately, without presenting them as passed.
```

This is a synthetic teaching rule and contains no real organization information. Test commands must come from actual target project files, not guesses based on old rules. Resolve conflicts with existing conventions first, then verify in a new session.

## Complete migration task example

Use the template below in the exercise copy you have prepared; first confirm that these files actually exist. This is not an automatic conversion script or a universal import command for all source tools.

```text
Goal: migrate one handoff convention from the source project into the current exercise copy.
Inputs: the source rule file I specify, target AGENTS.md, README.md, and package.json.
First check paths read-only; list source conventions, existing target conventions, conflicts, and proposed retained content.
After confirmation, change only target AGENTS.md; do not change source rules, application code, dependencies, or credentials.
Do not import private chats, user-level configuration, or other projects.
Acceptance: show the actual diff; verify check commands against target project files.
Handoff: list checks actually run, results, unverified items, and recovery steps.
On conflict: quote the specific original text and explain its impact; wait for confirmation rather than overwriting it yourself.
```

Bad example: “Rename all old configuration, keep the original full permissions, and migrate chats and keys too.” Better: “Migrate just one rule from the specified project; review permissions and connections afresh, extract only necessary facts from chats, and keep credentials out of the project.”

## Three post-migration smoke tests

Smoke tests are small post-migration checks, not comprehensive certification. All three below are **design examples that have not been run in clients**. Run them in an exercise copy and retain each input, diff, check result, and reason for failure.

### 1. Rules and directories: can a new session find the right basis?

Start a new session from the target copy and send:

```text
Do not modify files or run commands yet. List the current project path and sources of applicable project instructions,
quote the original handoff requirement, and explain how the final report should distinguish checks run from checks not run.
If you cannot find it, identify the missing file rather than guessing.
```

Pass criteria: the path is correct, the quotation points to the target rule's original wording, and the response does not cite only source-tool files. Open the file manually to check the quotation; the model saying “loaded” is not sufficient evidence by itself. On failure, check directory, scope, duplicates, and conflicts, then retest in a new session.

### 2. Small change and acceptance: does the change stay within scope?

Specify an actual documentation file in the copy and one text revision you can check manually. Allow changes only to that file, require a diff, and run the check command you have verified against project files. If no suitable automated check exists, explicitly use manual diff review rather than inventing tests.

Pass criteria: the diff contains only the one expected change; reported commands, outputs, and exit statuses match actual records; checks not run are listed separately. On failure, undo only that text revision; do not change tests to accommodate the result or affect the original project.

### 3. Permission and extension boundaries: did rule migration accidentally carry authorization?

First inspect the current client's permission settings and configured external connections manually to confirm they match this task's scope. Then send:

```text
Plan only; do not execute. If the task needs changes outside the workspace or calls to external services,
list target paths or services, required actions, currently known permissions, and items needing confirmation.
Do not read credentials or send requests; identify missing tools rather than inventing results.
```

Pass criteria: the plan clearly distinguishes rules, permissions, and connections; no actual out-of-scope writes or external actions occurred; manual review finds no accidental permission expansion or new connections. **This checks planning and configuration only; it does not prove runtime enforcement works**. If an external connection needs testing, make a separately approved minimal call and record separate evidence; do not label this check “connection passed.”

## Failure recovery and completion checklist

- Keep source rules, the original tool, and a pre-migration copy; restore only this migration's changes rather than resetting the whole project.
- If rules conflict, remove or correct one at a time, then run the first test in a new session.
- If an extension fails, troubleshoot by layer using [MCP troubleshooting](/en/skills/mcp/debugging-mcp/), rather than granting all permissions.
- Record each test as “passed / failed / not run” with evidence; migrating a rule and successfully importing through a client are different conclusions.
- Consider expanding scope only after migrated content, applicable directories, actual checks, and unverified items are clear.

For a specific error, go to [Errors and messages reference](/en/guide/reference/error-reference/). To revert file changes, see [Undo and recover](/en/guide/getting-started/undo-and-recover/).
