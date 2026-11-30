---
title: Frequently Asked Questions
description: Find the next step for installation, sign-in, execution, results, permissions, costs, and privacy in 30 short answers.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Cross-read the handbook's installation, authentication, account, permissions, and verification topics; this page routes questions without asserting fixed prices or default permissions, and accounts, installation, and client interfaces were not tested.
  evidence:
    - label: Install the CLI
      href: /guide/getting-started/install-cli/
    - label: Sign-in and authentication
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Accounts, plans, and access
      href: /guide/getting-started/account-plans-and-access/
    - label: Verification and human review
      href: /guide/foundations/verification-and-human-review/
sidebar:
  order: 20
locale: en
source_locale: zh-CN
source_revision: 'ad6a8ea'
translation_status: draft
translated_at: 2026-11-30
---

This page routes individual questions to the relevant authoritative pages; it does not replace full instructions. Find your symptom, then follow the links in the short answer. If you have a complete error message, go directly to the [Errors and messages reference](/en/guide/reference/error-reference/).

![A stream of failure signals passes through a routing disk into a toolbox, keyhole, and magnifying glass, with only the matching channel illuminated](/illustrations/en/e-faq-routing.webp)

## Installation problems

**1. Which client should I install first?**

Choose by where you work: manage tasks on the desktop, run commands in a terminal, collaborate in an editor, or work on repositories in the cloud. See [Choose your client](/en/guide/choose-your-client/); you do not need to install every entry point at once.

**2. My terminal says `command not found: codex`. Should I sign in again?**

Check installation and your current shell's `PATH` first. Authentication is not the first check while the command itself is missing. See [Install the CLI](/en/guide/getting-started/install-cli/).

**3. Can I use one installation command from the web on every operating system?**

Do not copy commands across systems. Choose the official installation method for your operating system and package manager, then check the version. See [Install the CLI](/en/guide/getting-started/install-cli/).

**4. Is an IDE extension that will not open the same problem as a failed CLI installation?**

Troubleshoot the editor, extension, and sign-in state for the entry point you actually use; do not reinstall every client. See [IDE troubleshooting](/en/guide/ide/troubleshooting/), or [Desktop troubleshooting](/en/guide/desktop-app/troubleshooting/) for desktop issues.

## Sign-in problems

**5. Can I treat ChatGPT sign-in and API key sign-in as interchangeable?**

Their billing and administration boundaries differ. Confirm your current identity and entry point, then check the account page. See [Sign-in and authentication](/en/guide/getting-started/sign-in-and-authentication/).

**6. Why can I not access a feature even though I have an account?**

Signing in does not grant every kind of access. Check your plan, workspace, seat, role, and administrator policies next. See [Accounts, plans, and access](/en/guide/getting-started/account-plans-and-access/).

**7. Sign-in succeeded, but it seems to be using another account. Where should I look first?**

Check the active account, workspace, or API organization first. Do not conflate personal and team spaces under the same email address. See [Sign-in and authentication](/en/guide/getting-started/sign-in-and-authentication/).

**8. My API key works locally but not in Cloud. Is that a fault?**

Not necessarily. This handbook's authentication page states that Cloud requires ChatGPT sign-in; you also need to check plan and workspace permissions. Use official documentation for current requirements. See [Accounts and access](/en/guide/getting-started/account-plans-and-access/).

## Execution problems

**9. It starts but keeps saying files are missing. Should I change the prompt first?**

Confirm the actual working directory, relative paths, and existence of input files first. Do not let the Agent guess missing contents. See [CLI troubleshooting](/en/guide/cli/troubleshooting/).

**10. What if a long task gets slower and forgets earlier constraints?**

Create a short handoff with the goal, confirmed conclusions, and remaining steps, and reduce the next round's input. See [Keep context focused](/en/guide/context/keep-context-focused/) and [Context compaction](/en/guide/context/compaction/).

**11. Where should I look when a Cloud task gets stuck preparing its environment?**

Start with environment preparation logs and distinguish dependency, repository access, and execution-stage problems. See [Cloud troubleshooting](/en/guide/web-and-cloud/troubleshooting/); do not immediately label it a model failure.

**12. A model option is unavailable. Should I switch clients?**

Check current account access, the entry point, and model documentation first; do not infer support from a name. See [Model selection](/en/guide/reference/model-selection/). Available options depend on official documentation and your account page.

**13. Can I put an interactive task straight into CI?**

First specify inputs, allowed scope, outputs, and failure conditions, then design unattended permissions. See [Non-interactive mode](/en/guide/cli/non-interactive-mode/); do not paste an entire chat unchanged.

## Incorrect results

**14. Does Codex saying “done” mean the tests passed?**

No. Check actual commands, exit statuses, outputs, and diffs; list checks that were not run separately. See [Verification and human review](/en/guide/foundations/verification-and-human-review/).

**15. How do I recover files that should not have been changed?**

Stop expanding the changes, preserve the diff, distinguish pre-existing work from this task's changes, then revert selectively. See [Undo and recover](/en/guide/getting-started/undo-and-recover/); do not simply clear the whole workspace.

**16. Is there a minimal way to improve a vague prompt?**

Replace “fix it for me” with “read the specified files, change only the specified scope, verify with the specified command, and report unverified items.” See [Anatomy of a good task](/en/prompts/task-anatomy/) and [Prompt debugging](/en/prompts/prompt-debugging/).

**17. If `AGENTS.md` is not taking effect, will pasting it repeatedly help?**

First check the starting directory, applicable files, overrides, and conflicts. After changing instructions, use a new session to verify their sources. See [Scope and precedence](/en/guide/customization/agents-md/scope-and-precedence/).

**18. Why did results change after I moved rules from another tool?**

Rule content can migrate, but loading behavior, permissions, and session state should not be assumed equivalent. See [Migrate from other tools](/en/guide/reference/migrate-from-other-tools/); migrate one rule first and run smoke tests.

## Permission blocks

**19. Are approvals and the sandbox the same thing?**

No. Approvals determine when to ask; the sandbox constrains execution boundaries. Environment and organization policies also matter. See [Permissions and approvals](/en/guide/foundations/permissions-and-approvals/) and [Sandbox and network](/en/guide/foundations/sandbox-and-network/).

**20. If I write “allow all operations,” will nothing be blocked?**

Project instructions do not replace actual permission settings or lift managed restrictions. See [What is AGENTS.md?](/en/guide/customization/agents-md/what-is-agents-md/).

**21. Is it abnormal for files to be writable while network access is denied?**

File access and network access are different boundaries. First identify which step needs the network and its target domain. See [Sandbox and network](/en/guide/foundations/sandbox-and-network/), and [Internet access](/en/guide/web-and-cloud/internet-access/) for Cloud.

**22. If MCP tools do not appear, will full permissions fix it?**

First troubleshoot four layers: configuration, startup, authentication, and tool calls. Model Context Protocol (MCP) connections also depend on external service permissions. See [MCP troubleshooting](/en/skills/mcp/debugging-mcp/).

## Usage and costs

**23. Does a ChatGPT subscription equal API allowance?**

Do not treat the two bills as one allowance pool. Confirm the sign-in and billing method for this run first; use the account page for specific entitlements. See [Accounts, plans, and access](/en/guide/getting-started/account-plans-and-access/).

**24. What is the current monthly price, and how many uses does it include?**

This page does not freeze prices or allowances. See [Plan selection and pricing sources](/chatgpt-pricing/), and check the [official current pricing page](https://learn.chatgpt.com/docs/pricing) and your own account page.

**25. Does reinstalling help after reaching a usage limit?**

Check your current identity, usage, and limit window first; do not treat an allowance issue as an installation fault. See [Accounts and access](/en/guide/getting-started/account-plans-and-access/). Use the account's message for the reset time.

**26. How can I reduce wasted usage?**

Narrow the task, confirm inputs and acceptance criteria first, then choose a model for the task. No fixed savings percentage is promised. See [Usage, time, and model choice](/en/guide/quality/usage-time-and-model-choice/).

## Data and privacy

**27. Does running locally mean all data stays on my machine?**

Execution location alone does not establish the complete data flow. Check model services, networking, and external tools too. See [Sandbox and network](/en/guide/foundations/sandbox-and-network/) and [Team security](/en/guide/team-enterprise/security/).

**28. Can I paste sign-in files or an API key into a support ticket?**

Do not submit or paste credentials. Redact logs first, retaining the error and failure stage. See [Credential security in sign-in and authentication](/en/guide/getting-started/sign-in-and-authentication/).

**29. Is project data used for training, and how long is it retained?**

Do not infer this from the client name. Check the sign-in method, account data settings, and organization policies against official documentation and the account page. See the [official authentication and data policy entry point](https://learn.chatgpt.com/docs/auth) and [Team acceptable use policy](/en/guide/team-enterprise/governance/acceptable-use/).

**30. After connecting a Plugin or MCP, do I still need to check where data goes?**

Yes. Check each connection's source, authorization scope, and external actions. Installed does not mean reviewed. See [Plugin and MCP risks](/en/guide/team-enterprise/security/plugin-and-mcp-risk/).

## How to ask when the issue remains unresolved

Minimal example: “The CLI displays help but cannot find the input file. The current directory is an exercise copy, and the input's relative path is `starter/input.md`.” For a complete record, add the client version, operating system, redacted commands and logs, expected and actual results, and the one change already attempted.

Bad example: “Everything is broken; reinstall it all.” Better: “Keep the current configuration, first determine whether the failure is in installation, authentication, or execution, change one variable at a time, and check the result before continuing.”

When verifying, check actual results using the topic page rather than judging the reply's tone. After a failure, preserve the original evidence, undo ineffective attempts, then return to the [Troubleshooting index](/en/guide/reference/troubleshooting/) to choose the next route.
