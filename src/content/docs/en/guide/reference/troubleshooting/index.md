---
title: Troubleshooting Index
description: Choose a troubleshooting route by symptom, failure stage, and observable evidence.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Cross-read the handbook's CLI, authentication, permissions, Cloud, and MCP troubleshooting pages; this page routes symptoms and does not claim to have reproduced account or client faults.
  evidence:
    - label: CLI troubleshooting
      href: /guide/cli/troubleshooting/
    - label: Sign-in and authentication
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Cloud troubleshooting
      href: /guide/web-and-cloud/troubleshooting/
    - label: MCP troubleshooting
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 110
locale: en
source_locale: zh-CN
source_revision: '2532231'
translation_status: draft
translated_at: 2026-11-30
---

Use this table when you encounter a problem but do not know whether to troubleshoot App, CLI, IDE, or Cloud. Find the **earliest failing stage** first: installation, sign-in, startup, execution, or acceptance. Do not reinstall, change configuration, and switch models all at once.

## Symptom → where to go

| Symptom | Evidence to confirm first | Where to go | Avoid for now |
|---|---|---|---|
| Installation fails or the command is missing | Client, operating system, installation method; whether CLI help works | [Install the CLI](/en/guide/getting-started/install-cli/) · [Desktop troubleshooting](/en/guide/desktop-app/troubleshooting/) · [IDE troubleshooting](/en/guide/ide/troubleshooting/) | Reinstalling all clients together |
| Sign-in or authentication fails | Current identity, workspace, redacted error, and failure stage | [Sign-in and authentication](/en/guide/getting-started/sign-in-and-authentication/) | Pasting sign-in files or keys |
| Signed in, but a model or feature is unavailable | Account access, plan, role, usage, and administrator policies | [Accounts and access](/en/guide/getting-started/account-plans-and-access/) · [Model selection](/en/guide/reference/model-selection/) | Treating an access restriction as an installation failure |
| CLI startup or configuration problems | Version, help output, and most recent single configuration change | [CLI troubleshooting](/en/guide/cli/troubleshooting/) · [Configuration basics](/en/guide/customization/configuration/config-basics/) | Deleting all configuration |
| Files missing or the wrong directory edited | Actual working directory and input's relative path | [CLI troubleshooting](/en/guide/cli/troubleshooting/) | Asking the Agent to recreate missing input |
| File writes or tool actions denied | Denied target, action, and permission settings | [Permissions and approvals](/en/guide/foundations/permissions-and-approvals/) · [CLI approvals and sandbox](/en/guide/cli/approvals-and-sandbox/) | Granting all permissions to eliminate the message |
| Reading and writing work but networking fails | Required domain, execution location, and failure stage | [Sandbox and network](/en/guide/foundations/sandbox-and-network/) · [Cloud internet access](/en/guide/web-and-cloud/internet-access/) | Inferring network permissions from file permissions |
| Cloud cloning or environment preparation fails | Repository authorization and preparation-stage logs | [Connect GitHub](/en/guide/web-and-cloud/connect-github/) · [Cloud troubleshooting](/en/guide/web-and-cloud/troubleshooting/) | Changing application code directly |
| Cloud is missing variables or PR creation fails | Variable names and scope, target branch, and original message | [Secrets and variables](/en/guide/web-and-cloud/secrets-and-variables/) · [Create a PR](/en/guide/web-and-cloud/create-pull-requests/) | Printing secrets or removing branch protection |
| MCP does not start, tools do not appear, or calls time out | Which layer fails: configuration, startup, authentication, or calls | [MCP troubleshooting](/en/skills/mcp/debugging-mcp/) | Updating all servers at once |
| A long task forgets constraints or context becomes confused | Current goal, required files, conflicting or repeated instructions | [Keep context focused](/en/guide/context/keep-context-focused/) · [Context compaction](/en/guide/context/compaction/) | Adding entire old conversations |
| A completed run has incorrect results, or exec fails | Actual diff, exit status, artifacts, and independent checks | [Review the result](/en/guide/getting-started/review-the-result/) · [Non-interactive mode](/en/guide/cli/non-interactive-mode/) · [Prompt debugging](/en/prompts/prompt-debugging/) | Accepting results just because the reply says “done” |
| Files damaged or changes exceed scope | Pre-change state, pre-existing work, and this run's diff | [Undo and recover](/en/guide/getting-started/undo-and-recover/) | Resetting the whole workspace |
| Rules stop working or permissions change after migration | Source rules, target rules, scope, and migration diff | [Migrate from other tools](/en/guide/reference/migrate-from-other-tools/) | Assuming renaming means full compatibility |
| Unsure which entry point or billing method to use | Work location, sign-in method, and billing method | [Choose your client](/en/guide/choose-your-client/) · [Frequently asked questions](/en/guide/reference/faq/) | Treating tool selection as fault repair |

## From a minimal record to a single-variable recheck

Minimal example: “CLI help works; reading `README.md` from the exercise copy reports that the file is missing.” Check the directory first rather than immediately signing in again.

For a complete record, copy this template and remove private information first:

```text
Client and version:
Operating system and working directory:
Input files and allowed modification scope:
Actual command or shortest sequence of actions:
Expected result:
Actual result, exit status, and redacted logs:
Earliest failing stage:
The one item changed this round:
Recheck result and unverified items:
```

Bad example: “It does not work; I have already changed the model, network, and configuration.” Better: “Preserve the original error; keep the model, input, and network fixed, correct only the starting directory, and retry.”

Compare before-and-after results for the same minimal input. If the change is ineffective, undo that single change and keep the evidence; do not overwrite pre-existing work. See [Errors and messages reference](/en/guide/reference/error-reference/) for specific steps, or [FAQ](/en/guide/reference/faq/) for short answers.

## Follow along with logs

[Five failure recovery records](/en/guide/reference/troubleshooting/failure-recovery-lab/) provides downloadable inputs and real command logs to practice recovering from unintended source changes, citation numbering problems, suggested-input binding, directory scope issues, and state corruption. Each case includes a single-variable correction and recovery record. These are locally designed drills, not client sign-in or network incidents.

## When the cause is still unidentified

Take the redacted record above to [Official resources](/en/guide/reference/official-resources/). Do not describe an unknown cause as a confirmed product defect, or describe unexecuted recovery steps as successful records.
