---
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: "Checked the distinction between /title (terminal title) and /rename (saved chat name) in the CLI."
  evidence:
    - label: "OpenAI CLI command reference"
      href: https://learn.chatgpt.com/docs/developer-commands?surface=cli
title: Slash commands and shortcuts
description: A learning-oriented reference for slash commands and $ Skill invocation, not a complete parameter manual.
locale: en
source_locale: zh-CN
source_revision: '98131db'
translation_status: reviewed
translated_at: 2026-08-26
reviewed_at: "2026-11-30"
sidebar:
  order: 40
legacyVerification:
  status: verified
  products: App / CLI / IDE
  basis: Compared with current official desktop App Slash commands and Developer commands. Command sets differ by work surface; availability still follows composer completion.
  checkedAt: "2026-11-19"
---

A first list of slash commands can look like jargon to memorize. It is easier to treat them as shortcuts that explicitly enter a known flow.

They usually start a fixed mode or built-in workflow. Slash commands (`/command`) relate to `$name` invocation of a [Skill](/en/skills/overview/), but they are not the same. Exact lists **vary by product and access**, and differ across the desktop App, CLI, IDE, and ChatGPT Web. Use the current composer's `/` completion and official documentation.

## Distinguish the entry points

| Entry | Who invokes it | Typical use |
|---|---|---|
| Slash command such as `/review` | You type `/` | Built-in or configured fixed flow |
| `$skill-name` | You or the model | Project or user Skill |
| Natural language | You | General task |

## The direct distinction

- `/command`: explicitly choose a shortcut in the chat.
- `$skill`: you or the model names a Skill.
- Natural language: describe the need and let the model choose how to work.

Use `/command` when you already know the flow and want to enter it quickly.

## What it is

- Not a terminal command.
- Not hidden jargon.
- A text entry point comparable to a shortcut button in the composer.

It fits when:

- you know which flow you want;
- you do not want to restate the same intent each time.

## Common misconceptions

### 1. Slash commands are terminal commands

They are composer shortcuts, not `codex ...` shell commands.

### 2. The slash-command list never changes

Commands vary by product, version, and environment. The current completion list is more reliable.

### 3. A slash command bypasses approval and sandboxing

Any underlying file write, command, or network action remains subject to current policy.

### 4. You must know slash commands to use Codex well

Natural language handles most tasks. Slash commands accelerate a known workflow after you become familiar with it.

## Selected commands by interface

These are common examples, not an exhaustive list. Type `/` to see the commands available for your client, account, and workspace.

### Desktop App / IDE

- `/plan`: enter multistep planning mode.
- `/review`: review uncommitted changes or compare with a base branch.
- `/status`: show chat ID, context usage, and rate limits.
- `/mcp`: inspect MCP connection state.
- `/init`: scaffold `AGENTS.md` for the current project.

### CLI-specific session controls

- `/permissions`: adjust the current session's permission mode.
- `/agents`: inspect or switch Agent threads.
- `/model`: choose the current model.
- `/status`: inspect current session settings.
- `/pets` / `/pet`: Open the pet picker in supported clients or terminals
- `/statusline`: Configure the status bar
- `/title`: Choose what appears in the terminal window or tab title without renaming the chat
- `/rename`: Rename the saved chat so it is easier to find later ([OpenAI CLI command reference](https://learn.chatgpt.com/docs/developer-commands?surface=cli))
- `/theme`: Choose an interface theme
- `/export`: Export the current session
- `/recap`: Generate a session recap
- `/debug-config`: Inspect the merged configuration
- `/keymap`: View or configure keyboard shortcuts

ChatGPT Web has its own composer command menu. Do not assume App or CLI commands exist there under the same name.

## Usage guidance

1. Type `/` and inspect what the current environment supports instead of memorizing an old list.
2. Turn a durable team workflow into a **Skill plus documentation** so it does not depend on experts knowing a command name.
3. Writes triggered by slash commands remain subject to sandboxing and approvals.

## Try it directly

1. Type `/`.
2. Inspect the available entries.
3. Choose one whose name and purpose are clear.

## A useful first exercise

1. Type `/` and inspect what the current environment offers.
2. Try one command with an understandable purpose.
3. Observe whether it changes mode or runs a workflow.
4. If the team must reuse it long-term, consider turning the process into a Skill.

Slash commands provide quick entry points; Skills preserve reusable workflows.

## Difference from CLI commands

| | In-chat `/` | Terminal `codex …` |
|---|---|---|
| Context | Current session and attached files | Directory selected with `--cd` / `-C` |
| Best for | Interactive exploration | Scripts and CI |

Treat slash commands as chat shortcuts. Inspecting the current environment is more useful than memorizing names.

See [CLI interactive mode](/en/guide/cli/interactive-mode/), [non-interactive mode](/en/guide/cli/non-interactive-mode/), and the [CLI command reference](/en/guide/reference/commands/).

## Official sources

- [Developer commands](https://learn.chatgpt.com/docs/developer-commands)
- [CLI reference](https://learn.chatgpt.com/docs/cli/reference)
- [Commands](https://learn.chatgpt.com/docs/reference/commands)
