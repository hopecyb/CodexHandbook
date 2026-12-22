---
legacyVerification:
  status: "verified"
  products: "Cloud"
  checkedAt: "2026-11-19"
title: Web and Cloud overview
description: The remote-task path from repository connection and reproducible environments to review and pull requests.
locale: en
source_locale: zh-CN
source_revision: '1962a8b'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 13
---

Codex Cloud runs coding tasks in isolated cloud environments. It is useful for long background tasks, parallel attempts, and work started from GitHub, GitLab (Beta), Linear, or Slack. It does not “remotely control your computer”. When you create a task from the web by selecting a remote repository, it does not automatically read unpushed files on your machine; when you delegate from the IDE to Cloud, the handoff can carry local source changes from the current conversation, so check the diff, untracked files, and secrets before submitting.

![Illustration: a repository in the browser links to isolated cloud containers that run the task, and the result returns as a pull request card with a green check](/illustrations/en/web-and-cloud.webp)

## Cloud task lifecycle

```text
Sign in with ChatGPT
  → connect GitHub / GitLab
  → create a repository environment
  → check out the selected branch or commit
  → run the setup script to install dependencies
  → let the Agent modify and verify within the network policy
  → inspect the summary, logs, and diff
  → follow up or create a PR
  → merge after human review and CI
```

Cloud provides isolation, reproducibility, and parallelism. It does not remove review.

## Local or Cloud

| Choose local | Choose Cloud |
|---|---|
| Work depends on uncommitted files or local services | Inputs are in a remote repository |
| You must interact with a process in real time | The task can run independently in the background |
| The change is small and fast | Work requires multiple build/test steps or parallel attempts |
| A required tool exists only on this computer | Scripts can recreate the environment |

Read [Local and cloud execution](/en/guide/foundations/local-vs-cloud/) before choosing.

## Recommended learning order

1. [Connect GitHub](/en/guide/web-and-cloud/connect-github/): authorize only required repositories.
2. [Cloud environments](/en/guide/web-and-cloud/cloud-environments/): pin tools, versions, and setup.
3. [Secrets and environment variables](/en/guide/web-and-cloud/secrets-and-variables/): distinguish direct environment variables from network secrets.
4. [Internet access](/en/guide/web-and-cloud/internet-access/): Agent access is off by default; open only required domains and methods.
5. [Delegate and follow up](/en/guide/web-and-cloud/delegate-and-follow-up/): send goals, constraints, and acceptance criteria.
6. [Create pull requests](/en/guide/web-and-cloud/create-pull-requests/) and [Code review](/en/guide/web-and-cloud/code-review/): turn a result into a mergeable deliverable.
7. [Cloud troubleshooting](/en/guide/web-and-cloud/troubleshooting/): diagnose repository, setup, network, and task layers.

When starting from the desktop App or IDE, also read [Local and cloud tasks](/en/guide/desktop-app/local-and-cloud-tasks/) or [Cloud tasks from the IDE](/en/guide/ide/cloud-task-workflow/).

## First exercise

Use a test repository with no production credentials. Ask Codex only to fix documentation links and run the link checker. Success means the environment starts, the diff contains only expected files, command output is visible, and the result can become a PR. A page showing “complete” is not sufficient acceptance evidence.

## Official sources

- [Codex Cloud](https://learn.chatgpt.com/docs/cloud)
- [Cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments)
- [Prompting: IDE handoff](https://learn.chatgpt.com/docs/prompting)
