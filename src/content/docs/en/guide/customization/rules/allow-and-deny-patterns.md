---
legacyVerification:
  status: "verified"
  products: "CLI / App"
  basis: "Checked against the current experimental Rules documentation for `.rules`, `prefix_rule`, the three decisions, active configuration layers, and `codex execpolicy check`; paths and network are no longer wrongly described as Rules capabilities."
  checkedAt: "2026-11-19"
title: Allow and deny rules
description: Use experimental prefix_rule entries to control which commands may run outside the sandbox, need approval, or are forbidden.
locale: en
source_locale: zh-CN
source_revision: '4d26d48'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 10
---

**Rules** are the current experimental policy for commands leaving the sandbox. A `.rules` file uses `prefix_rule` to decide whether a command requesting to run outside the sandbox should be `allow`, `prompt`, or `forbidden`. It is not a general allow/deny system for paths, network, or arbitrary tools.

## Contents

- How `allow` / `prompt` / `forbidden` work
- Relationship to the sandbox, approval prompts, and `AGENTS.md`
- Team rule examples

## What rules actually do

Think of a rule this way: when Codex wants a command to leave the current sandbox, it decides in advance whether to allow it, ask every time, or block it.

Its value is mainly of two kinds:

- Cut down on low-risk operations that happen every day yet keep needing confirmation
- Stop high-risk operations that should not happen automatically before they do

## Rule types (conceptual)

| decision | Behavior |
|---|---|
| `allow` | A matching command may run outside the sandbox with no further prompt |
| `prompt` | Approval is requested on every match |
| `forbidden` | Blocked outright, with no approval prompt |

Rules match only command argument prefixes. The read/write scope of paths is controlled by the sandbox; the network is controlled by the sandbox, approvals, or organization policy; MCP and other tools have their own permissions. When comparing with the [Permission matrix](/en/guide/reference/permission-matrix/), do not merge these layers into one mechanism.

## Recommended layering

```text
Organization-managed policy (cannot be overridden)
    ↓
rules in the active configuration layer + AGENTS.md (different jobs)
    ↓
User-level rules (for example ~/.codex/rules/default.rules)
    ↓
Constraints in the single-task prompt
```

## Common misconceptions

### Rules are not only about fewer prompts

Many people hearing about an allowlist for the first time assume its goal is fewer prompts and fewer interruptions.

Fewer prompts is only part of it. What matters more is letting low-risk actions through and stopping high-risk ones.

### Rules are not the sandbox

The sandbox limits “what can be reached at most”; Rules only decide whether a matching command may leave the sandbox. Path and network boundaries still belong in the sandbox, permissions, and managed config.

It is best to use both together rather than pick one as a substitute for the other.

### A team baseline cannot live only on one person's machine

If only your local rules know “no push” and “do not touch `.env`”, others can still fall into the trap.

Team baselines should be carried by managed configuration or trusted project configuration, and be reviewed. A project's `<repo>/.codex/rules/` is loaded only when that project configuration layer is trusted.

## Team example (illustrative, not for copy and use)

**Allow:**

- Package manager installs of dependencies **inside the project**
- Running the test scripts described in the documentation

**Deny:**

- `git push`, `git reset --hard`
- Reading or writing `.env*` (unless the task explicitly requires it)
- POSTing requests containing repository content to the public internet

Rules should be written in files the team can review, not just agreed verbally; for the real syntax, see [Command rules](/en/guide/customization/rules/command-rules/).

## Common mistakes

- An allowlist that is too broad (directly matching a shell wrapper can magnify risk)
- Only deny and no allow, so there are still too many approvals
- Rules that contradict `AGENTS.md`
- Using Rules in place of path, network, or MCP permission configuration

## Where to start

When you first organize rules, you do not need a complete policy right away. These two steps are already enough:

1. List 3 to 5 commands you run every day that carry low risk
2. List a few high-risk actions you never want executed automatically

Get the minimal boundary working first, then refine gradually.

## Security boundaries

- Rules **cannot** replace code review and branch protection
- Rules are still experimental; rerun rule tests after upgrades
- Malicious prompts may induce the Agent to try to bypass rules. Keep the sandbox strict by default
- Change rules through PRs, treating them like CI changes

Good allow/deny rules state up front which actions are reasonable and which should not happen.

## Official sources

- [OpenAI: Rules](https://learn.chatgpt.com/docs/agent-configuration/rules)
