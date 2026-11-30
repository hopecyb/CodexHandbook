---
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: "Checked that codex queue delivers text to an existing session, including against the local CLI 0.162.1 subcommand help. No message was sent."
  evidence:
    - label: "OpenAI CLI command reference"
      href: https://learn.chatgpt.com/docs/developer-commands?surface=cli
reviewed_at: "2026-11-30"
title: CLI Command Reference
description: Common Codex CLI subcommands and flags—learning index, not a substitute for official docs.
locale: en
source_locale: zh-CN
source_revision: 'ca94ce1'
translation_status: reviewed
translated_at: 2026-08-26
legacyVerification:
  status: verified
  products: CLI
  basis: Compared with the maturity table in the official Developer commands documentation. Only Stable entry points are listed; --cd / -C, sandbox, and approval flags were checked. Experimental and deprecated commands are excluded from this basic reference.
  checkedAt: "2026-11-19"
sidebar:
  order: 50
---

Command reference helps you pick an entry point—not memorize every flag:

> **Should I start an interactive session or run a one-shot command?**

This page indexes the current Stable **Codex CLI** entry points for search and comparison. Continue to run `codex --help` and each subcommand's `--help`; use [Developer commands](https://learn.chatgpt.com/docs/developer-commands) for complete maturity and parameter details.

## When to use this page

- Interactive vs one-shot command
- Chat-style vs script-style task
- You know CLI is right but not which entry

## Entry choice

- Chat while you work: `codex`
- One task, result when done: `codex exec`

For new CLI users, that split solves most entry questions.

## Stable command overview

| Entry | Purpose | Detail |
|---|---|---|
| `codex` | Interactive TUI session | [Interactive mode](/en/guide/cli/interactive-mode/) |
| `codex exec` / `codex e` | Non-interactive single/pipeline task | [Non-interactive mode](/en/guide/cli/non-interactive-mode/) |
| `codex doctor` | Generate an installation, configuration, authentication, runtime, Git, and terminal diagnostic report | [CLI troubleshooting](/en/guide/cli/troubleshooting/) |
| `codex login` / `codex logout` | Manage authentication | [Sign-in and authentication](/en/guide/getting-started/sign-in-and-authentication/) |
| `codex resume` / `codex fork` | Continue or fork a saved session | [Handoff and resume](/en/guide/agent-work/handoff-and-resume/) |
| `codex mcp` | Manage MCP servers | [Connect an MCP server](/en/skills/mcp/connect-an-mcp-server/) |
| `codex plugin` | Install, list, and remove Plugins | [Plugins](/en/skills/plugins/) |
| `codex agents` | Inspect and manage Agents | `codex agents --help` |
| `codex app` | Open the desktop app | `codex app --help` |
| `codex apply` | Apply a Codex-generated diff | `codex apply --help` |
| `codex archive` / `codex unarchive` | Archive or restore a session | `codex archive --help` / `codex unarchive --help` |
| `codex completion` | Generate shell completion scripts | `codex completion --help` |
| `codex delete` | Delete a saved session | Read `codex delete --help` first and check which session you are targeting. |
| `codex features` | Inspect feature flags | `codex features --help` |
| `codex plugin marketplace` | Manage plugin marketplaces | `codex plugin marketplace --help` |
| `codex queue` | Queue a text message for an existing session by UUID or exact name; this does not display the queue | `codex queue --help` · [OpenAI CLI command reference](https://learn.chatgpt.com/docs/developer-commands?surface=cli#codex-queue) |
| `codex review` | Start a code review | `codex review --help` |
| `codex sandbox` | Run a command under the specified sandbox policy | `codex sandbox --help` |
| `codex update` | Check for or install a client update | `codex update --help` |

:::caution[Different maturity levels]
The official reference also contains Experimental, Beta, and Deprecated commands. This beginner reference does not mix them into the Stable list; confirm maturity and risk before using one.
:::

## Common misconceptions

### 1. You do not need to memorize everything

Know which entry class fits the task; look up flags when needed.

### 2. `codex exec` is not just “advanced `codex`”

It targets unattended scripts and CI—not a stronger chat mode.

### 3. Seeing a flag ≠ you should use it now

Many flags depend on version, environment, and security policy—understand intent first.

### 4. Command reference ≠ tutorial

It is:

- An entry map
- A parameter index
- A pointer to deeper pages

## Interactive mode (conceptual)

```bash
# Start interactive session at repo root (illustrative)
codex

# Common in-session actions (per TUI)
# - Enter task description
# - / slash commands → see slash-commands page
# - Approve shell / file write requests
```

Slash commands: [Slash command reference](/en/guide/reference/slash-commands/)

## Entry decision flow

1. Run `codex --help`
2. Choose interactive or `exec`
3. For a subcommand, read its `--help`

Avoid drowning in the full flag table on day one.

## Quick start

1. `codex --help`
2. Chat while working → `codex`
3. CI or scripts → study `codex exec`

## Non-interactive exec (conceptual)

```bash
# Working directory and one-shot prompt
codex exec --cd /path/to/repo "Your complete task description"

# Current common flags
# --cd, -C       working directory
# --model        pin model
# --sandbox      sandbox policy
# --ask-for-approval, -a  approval policy
# stdin pipe     read prompt from file or upstream command
```

Security: [Human approval patterns](/en/cases/workflows/human-approval-patterns/)

## Configuration and auth (conceptual)

| Action | Notes |
|---|---|
| Sign in | Same as [Sign-in and authentication](/en/guide/getting-started/sign-in-and-authentication/) |
| Config files | User/project level—see [Configuration reference](/en/guide/reference/configuration-reference/) |
| MCP | [Connect MCP](/en/skills/mcp/connect-an-mcp-server/) |

## Exit codes and automation

Non-interactive mode usually uses **exit codes** for CI:

- `0`: completed per agreement
- Non-`0`: failure or needs human—check stderr/logs

Use this reference to choose an entry point and understand its purpose; you do not need to memorize the parameters.

Do not ignore stderr in CI; keep logs for [Diagnose before fixing](/en/cases/workflows/diagnose-before-fixing/).

## vs in-chat slash commands

| | `codex` terminal | In-session `/` |
|---|---|---|
| Docs | This page + product guide | [slash-commands](/en/guide/reference/slash-commands/) |
| Best for | Scripts, CI | Interactive exploration |

## Troubleshooting

| Symptom | See |
|---|---|
| Command not found | [Install CLI](/en/guide/getting-started/install-cli/) |
| Config not applied | [CLI configuration](/en/guide/cli/configuration/) |
| Approval blocks CI | Tighten prompt + read-only sandbox |

[CLI troubleshooting](/en/guide/cli/troubleshooting/)
