---
legacyVerification:
  status: "verified"
  products: "IDE, Cloud"
  checkedAt: "2026-11-19"
title: Cloud tasks from the IDE
description: Delegate a long task from the IDE to Codex Cloud and return to reviewable results.
locale: en
source_locale: zh-CN
source_revision: '2f19726'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
---

The IDE can keep quick iteration local or connect to Codex web to delegate longer work to Cloud. The entry point remains the editor, but execution environment, repository state, and network boundaries move to the cloud.

## When to delegate

| Keep local | Delegate to Cloud |
|---|---|
| You need rapid back-and-forth with the current selection | The task has many steps or runs for a long time |
| You need to verify on your machine right away and do not want to upload current changes | Inputs are already in a remote repository, or you have confirmed they may be uploaded with the IDE handoff |
| It requires a local-only tool | The cloud environment can recreate dependencies and verification |
| You need to control a live local process | You want to continue other work locally |

Distinguish the entry points first: a task created directly from the web or a remote repository starts from the selected repository, branch, or commit and does not read files on your machine automatically. When you use Cloud handoff from the IDE, the current conversation context is passed along with the delegation, **and it can include local source changes**. Processes running on your machine do not move with it. Before delegating, check the diff, untracked files, and context to confirm what may be uploaded; do not put any credentials into files, diffs, or prompts.

## Delegation checklist

- [ ] Signed in with a ChatGPT account; Codex Cloud does not accept API-key sign-in.
- [ ] GitHub is connected, or the currently supported GitLab Beta integration is in use.
- [ ] The cloud environment can run setup and verification scripts.
- [ ] Required variables and Secrets are configured in the environment, not pasted into the prompt.
- [ ] The local diff, untracked files, and conversation context have been checked, and what may be uploaded with the handoff is confirmed.
- [ ] Goal, allowed paths, exclusions, and acceptance commands are explicit.

## End-to-end example

```text
Goal: Fix the retry module waiting one extra time after reaching its limit.
Starting point: acme/retry-service, branch fix/retry-limit.
Scope: Modify only src/retry.ts and its tests.
Constraints: Do not upgrade dependencies, change the public API, or push to main.
Acceptance: Run pnpm test -- retry and pnpm typecheck; show the diff and command results.
```

Recommended flow:

1. Attach relevant files or selections in the IDE to confirm the boundary.
2. Choose Cloud to continue the longer task.
3. Inspect the plan, progress, and verification results in Cloud.
4. Return to the IDE or web and inspect the reviewable result.
5. Fetch the branch or use a pull request to obtain the change.
6. Rerun tests in a trusted local environment and review manually before merging.

“Complete” in the cloud means remote execution ended. It does not mean the code is ready to merge. Remote dependencies, operating-system behavior, or credentials can differ from local and CI environments.

## Conflicts and security

- Do not let local and cloud runs modify the same file simultaneously.
- Do not paste production credentials into prompts; use environment Secrets.
- Do not treat Cloud internet access as a default capability; configure allowed domains per environment.
- Pushing, opening a PR, and merging are separate actions. Keep a human or CI gate before merging.

Next, read [Cloud environments](/en/guide/web-and-cloud/cloud-environments/) and [Create pull requests](/en/guide/web-and-cloud/create-pull-requests/).

## Official sources

- [Codex IDE](https://learn.chatgpt.com/docs/codex/ide)
- [Codex Cloud](https://learn.chatgpt.com/docs/cloud)
- [Prompting: passing context from the IDE to Cloud](https://learn.chatgpt.com/docs/prompting)
