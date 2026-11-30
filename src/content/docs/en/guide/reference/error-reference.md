---
title: Errors and Messages Reference
description: Triage common failures using minimal reproductions, diagnostic evidence, and single-variable fixes, without maintaining an unverified error-code table.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Read the handbook's troubleshooting topics and ran local codex --help, codex exec --help, and codex --version (0.162.1); did not reproduce authentication, network, Cloud, or MCP incidents, and do not treat symptom labels as fixed error text.
  evidence:
    - label: CLI troubleshooting
      href: /guide/cli/troubleshooting/
    - label: Non-interactive mode
      href: /guide/cli/non-interactive-mode/
    - label: MCP troubleshooting
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 100
locale: en
source_locale: zh-CN
source_revision: 'a2ed8d4'
translation_status: draft
translated_at: 2026-11-30
---

Use this page to choose your next check from a failure record. Except for explicitly marked terminal messages, the table entries are **symptom categories, not guaranteed verbatim error messages**. Do not infer fixed exit codes or server-side error meanings from them.

## Preserve a minimal reproduction first

Record the client, version, operating system, working directory, input, verbatim error, and expected result. Keep only the smallest task that triggers the issue; remove credentials and private content from logs.

You can first run local help checks that do not call a model:

```sh
codex --version
codex --help
codex exec --help
```

All three commands were actually run during this edit: the version output was `codex-cli 0.162.1`, both help commands displayed usage, and all exit codes were 0. The sandbox also printed a warning that it could not create PATH aliases. Successful help output does not prove that installation, sign-in, or model tasks all work. The failure reproductions below are **suggested checks; no incidents were triggered in a real account**.

## Installation, directories, arguments, and configuration

| Message or symptom | Minimal reproduction / check input | Diagnostic evidence | Fix and recheck |
|---|---|---|---|
| `command not found: codex` | Run `codex --help` in a new terminal | The shell has not found the command; this is not a model task failure | Check the installation method and `PATH` against [Install the CLI](/en/guide/getting-started/install-cli/), then rerun the same help command |
| Help works, but files are missing or the wrong project is edited | Check the working directory and the relative path of a known file in an exercise copy | Is the starting directory actually the target project, and does the file exist? | Enter the correct directory; local help confirms that `-C` / `--cd <DIR>` sets the working root. See [CLI troubleshooting](/en/guide/cli/troubleshooting/) |
| Unrecognized argument | Compare the original command with `codex --help` and `codex exec --help` | Which entry point owns the argument, and does the local version list it? | Keep only arguments listed by local help; do not copy them from other tools or versions. See [Non-interactive mode](/en/guide/cli/non-interactive-mode/) |
| Startup or loading problems after a configuration change | Keep a pre-change copy and compare only the latest configuration difference | Do file hierarchy, syntax, and supported settings match the current version? | Revert that single change, then add settings one at a time using [Configuration basics](/en/guide/customization/configuration/config-basics/); do not delete the whole configuration directory |

The minimal command skeleton below was confirmed by local help; **only the arguments were checked—the following model task was not run**. Use it after confirming that your current directory is an exercise copy:

```sh
codex exec --cd . --sandbox read-only "Read README.md, summarize its purpose, and quote the original text; do not modify files or access the network."
```

The natural-language instruction not to modify files is a task constraint; `--sandbox read-only` is an execution restriction. Neither means all communication with model services is cut off. See [Sandbox and network](/en/guide/foundations/sandbox-and-network/) for network boundaries.

## Authentication, usage, and permissions

| Message or symptom | Minimal reproduction / check input | Diagnostic evidence | Fix and recheck |
|---|---|---|---|
| Sign-in or authentication failure | Check `codex login status` using the handbook's authentication page and record the redacted message | Is the command installed, and does the current identity match the target entry point? | Follow [Sign-in and authentication](/en/guide/getting-started/sign-in-and-authentication/); do not put tokens in logs |
| No access or usage limits after sign-in | Check the current account, workspace, plan, and usage messages | Is this an access or allowance issue rather than an installation problem? | Follow the account page and administrator policy; see [Accounts and access](/en/guide/getting-started/account-plans-and-access/), rather than repeatedly reinstalling |
| File writes or tool calls denied | In a copy, preserve the denied step, target path, and current permission description without expanding the test scope | Is this a filesystem boundary, denied approval, or organization policy? | Narrow the task to allowed paths or stop the action; see [Permissions and approvals](/en/guide/foundations/permissions-and-approvals/) and [CLI approvals and sandbox](/en/guide/cli/approvals-and-sandbox/) |
| Network access failure | Record the domain needed by the failed action and the failure stage; do not test unrelated websites | Writable files do not imply network permission; also distinguish local, Cloud, and external services | Check [Sandbox and network](/en/guide/foundations/sandbox-and-network/) or [Cloud internet access](/en/guide/web-and-cloud/internet-access/); do not simply disable all boundaries |

The basis for `codex login status` is the handbook's authentication page. It was not run during this edit, and credentials were not read. Check service status codes together with response bodies against official documentation; this page does not assert a single cause for a number.

## Cloud, extensions, and task results

| Message or symptom | Minimal reproduction / check input | Diagnostic evidence | Fix and recheck |
|---|---|---|---|
| Cloud cannot access a repository | Choose one target that should be authorized and record redacted repository authorization logs | Did repository connection or environment preparation fail? | Check authorization using [Connect GitHub](/en/guide/web-and-cloud/connect-github/), then see [Cloud troubleshooting](/en/guide/web-and-cloud/troubleshooting/) |
| Cloud is missing variables or dependencies | Compare required variable names, setup stages, and logs without printing values | Are names, scope, or environment preparation inconsistent? | Correct one item using [Secrets and variables](/en/guide/web-and-cloud/secrets-and-variables/), then retry the same task |
| PR creation or push fails | Preserve the target branch and original rejection message; do not repeatedly push | Repository permissions, branch protection, or workflow requirements may be involved | Check [Create pull requests](/en/guide/web-and-cloud/create-pull-requests/); do not change protection rules to remove the error |
| MCP does not start, tools are missing, or calls time out | Investigate one server at a time, recording its command path, startup logs, and connection stage | Distinguish configuration, transport, authentication, and tool execution layers | Verify each layer using [MCP troubleshooting](/en/skills/mcp/debugging-mcp/); missing dependencies and tool timeouts are different failures |
| Confused context or omitted constraints | Start a new task with one input and one clear goal | Does the new task still fail, and does the old context contain conflicts? | Make a short handoff; see [Keep context focused](/en/guide/context/keep-context-focused/) and [Compaction](/en/guide/context/compaction/) |
| exec exits nonzero, or the reply claims success but the result fails acceptance | Save the command, exit status, logs, and actual artifacts; verify with an independent check | Distinguish process failure from content acceptance failure; the final reply alone is not enough | See [Non-interactive mode](/en/guide/cli/non-interactive-mode/) and [Verification and human review](/en/guide/foundations/verification-and-human-review/); fix only the item identified by evidence |

## Complete record example and a better troubleshooting request

The following is a synthetic report template, not an actual incident log from this edit:

```text
Entry point and version: CLI; enter the actual codex --version output
System and directory: enter the system; current directory is an exercise copy
Minimal input: README.md; summarize its purpose only, without writing files
Command: paste the command actually run, removing credentials
Expected: quote original sentences from README.md
Actual: paste the verbatim error, exit status, and stage; say not started if it never started
Recent change: only the starting directory changed
Recheck: retry from the correct copy; record the result rather than saying it should pass
```

Bad example: “If permission fails, switch to full permissions, change the model, reinstall, and clear configuration.” Better: “Preserve the error, first confirm the denied target and active policy, adjust only the task scope, and retry the same minimal input.”

## Acceptance and recovery after a fix

1. Retry the original minimal input under the same conditions and check the expected result, not just whether the error disappears.
2. Record the single change, command, exit status, artifacts, and unverified items. Mark checks you did not run as “not run.”
3. If the change is ineffective, restore the configuration or exercise copy you just changed without overwriting pre-existing work. For file recovery, see [Undo and recover](/en/guide/getting-started/undo-and-recover/).
4. If the cause remains unidentified, take the redacted record to [Official resources](/en/guide/reference/official-resources/), or return to [Triage by symptom](/en/guide/reference/troubleshooting/).
