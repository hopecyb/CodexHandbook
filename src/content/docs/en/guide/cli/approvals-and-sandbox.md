---
sidebar:
  order: 60
legacyVerification:
  status: "verified"
  products: "CLI"
  basis: "The current OpenAI Help Center CLI getting-started documentation still distinguishes read/write, command execution, and sandbox/network boundaries by approval modes. This page focuses on the concepts of approvals and sandboxing and the difference in risk between interactive and unattended use, without stating specific button labels or mode names as fixed facts."
  checkedAt: "2026-11-19"
title: Approvals and sandbox
description: CLI approval policy for shell, disk, and network—and how sandbox limits Agent behavior.
locale: en
source_locale: zh-CN
source_revision: 'c5fe36a'
translation_status: draft
translated_at: '2026-12-22'
---

In the CLI, the Agent can **read files, write files, run shell commands, and possibly use the network**. Approvals and the sandbox are the safety valve between you and automation. Misconfiguring them leads to constant prompts in interactive use, or uncontrolled risk in unattended CI.

## What this page covers

- What an approval prompt is asking and how to choose
- How sandbox levels affect files and the network
- How teams align policy between the CLI and `AGENTS.md`

## What approvals and the sandbox each control

Think of it this way:

- **Approval** asks you: “Should this step go ahead?”
- **Sandbox** limits it: “Even if it goes ahead, what can it reach at most?”

The two work together and directly determine whether the CLI behaves conservatively or with boundaries opened too wide.

Concept basics: [Permissions and approvals](/en/guide/foundations/permissions-and-approvals/) · [Sandbox and network](/en/guide/foundations/sandbox-and-network/)

## How to read the current default combination

The common Auto combination is `workspace-write + on-request`: ordinary reads, writes, and local commands inside the workspace can run automatically; approval is requested according to policy only when an action leaves the workspace, accesses the network, or triggers another restricted capability. Organization-managed policy, untrusted projects, and a mode you select explicitly can be stricter.

| preset / combination | Reads, writes, and routine commands inside the workspace | Restricted actions such as outside the workspace or network |
|---|---|---|
| Auto (commonly `workspace-write + on-request`) | Usually run automatically | Approval requested or denied by policy |
| Read-only | Read-only actions run; writes are blocked | Broader permission requested or denied |
| Full access | File, command, and network boundaries are greatly relaxed | Usually no longer relies on step-by-step approval; use only in trusted environments |
| Organization-managed configuration | Follows administrator settings, which can be stricter than the above | Users cannot bypass the organization's baseline |

The options in approval prompts and how long they last change with versions, rules, and organization policy. **Do not choose long-term allow for commands you do not understand or for overly broad prefixes.** Actions already allowed inside the current sandbox usually do not trigger another prompt, so “no prompt” does not mean “no side effects”.

## Sandbox levels (conceptual)

| Level intent | Suited for |
|---|---|
| `read-only` | Reviewing untrusted code, read-only checks |
| `workspace-write` | Everyday development repositories; writes limited to the workspace |
| Full access / danger-full-access | Only trusted environments and tasks with a clear need, in line with company policy |

The sandbox may restrict:

- The range of writable directories
- Whether other projects under `$HOME` can be accessed
- Child processes and network capability

Where to configure: [CLI configuration](/en/guide/cli/configuration/) · Matrix: [Permission matrix](/en/guide/reference/permission-matrix/)

## Interactive vs non-interactive

| Mode | Approval characteristics |
|---|---|
| Interactive `codex` | A person is present and can judge each request |
| Non-interactive `exec` | You are not there, so tighten the sandbox and fix the prompt in advance |

Required reading for CI: [Non-interactive mode](/en/guide/cli/non-interactive-mode/) · [Human approval patterns](/en/cases/workflows/human-approval-patterns/)

Recommended CI principles:

- Read-only, or restricted write paths
- No arbitrary `curl` uploads of repository content
- Exit non-zero on failure and keep the logs

## Relationship to allow/deny rules

The experimental Rules feature, described in [Allow and deny rules](/en/guide/customization/rules/allow-and-deny-patterns/), controls whether a command leaving the sandbox is allow, prompt, or forbidden. Rules do not cover all permissions for paths, network, or MCP, and they do not replace the sandbox.

## Common mistakes

- Handling a customer repository after globally enabling “auto-approve all shell” on your machine
- Approving `sudo`, database deletion, or `~/.ssh` modification commands by mistake
- CI using the same relaxed configuration as a development machine
- Assuming the sandbox replaces code review. It guards against mistakes, not malicious prompt injection

## Common misconceptions

### Many prompts does not necessarily mean something is wrong with your settings

If you are just starting to learn the CLI, more approvals are often safer, because they force you to understand what each step does.

What really warrants caution is that you have started approving without reading, not that it asks too often.

### Relaxing once does not mean it is safe from then on

Some people relax the rules widely the first time to save effort, and then keep the same settings in other repositories and other tasks.

The problem is that security boundaries should follow task risk. Convenience last time is no reason to assume it is fine this time.

## Acceptance checklist

- [ ] You can explain what the latest approval request was doing
- [ ] You know where to change the sandbox level and restart the session
- [ ] Team documentation states which commands are forbidden and which can be expected to pass automatically

At the start, setting CLI approvals and the sandbox on the conservative side is usually steadier. Once you really know what you are opening up, relaxing bit by bit is not too late.

## References
- [OpenAI: Sandboxing](https://learn.chatgpt.com/docs/sandboxing)
- [OpenAI: Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)
