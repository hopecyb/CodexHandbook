---
legacyVerification:
  status: "verified"
  products: "ChatGPT Web / mobile App / desktop App; CLI and IDE are only for preparing and testing and have no management UI"
  checkedAt: "2026-11-19"
title: Automations and Scheduled tasks
description: Run previously verified tasks in ChatGPT on a schedule or on supported app events.
locale: en
source_locale: zh-CN
source_revision: 'f31f352'
translation_status: draft
translated_at: '2026-12-22'
---

Automations can run on a schedule, or be triggered by supported app events on eligible accounts. They suit periodic reports, ongoing follow-up, and bounded event flows; they are still not the same as arbitrary webhooks or general CI automation.

![Illustration: a loop conveyor under a big clock and calendar — a verified task card runs on schedule and produces a report, and a human reviewer gives a thumbs-up and can press pause at any time](/illustrations/en/automations-schedule.webp)

## Decide whether it fits

| Suitable | Unsuitable |
|---|---|
| Stable input sources and reviewable output | The problem must be redefined on every run |
| Driven by time/interval, or by supported app events | Arbitrary custom webhooks, unsupported repository events |
| Read-only checks, summaries, and drafts | Unattended main-branch merges or bulk deletion |
| Explicit no-change and stop conditions | Infinite retry after failure |

## Current management surfaces

- Create and manage them through the entry points currently available in ChatGPT Web, mobile, or the desktop App; which ones you get depends on account, plan, and rollout.
- Codex CLI and IDE have no Scheduled management UI; use them to test prompts, Skills, or scripts first.
- The desktop App can run a task against a local project or isolated worktree, but the computer must be awake, the App running, and the project still on disk.
- A Web task can use uploaded context, connected tools, Skills, and Plugins, but cannot read a local folder directly.

## Three trigger boundaries

| Type | Example | Suitable entry point |
|---|---|---|
| Time trigger | Generate a report every Monday | Scheduled task |
| Supported app events | GitHub PR review, comment, commit update, merge; supported events such as Gmail/Slack | Automation / Team Task, as listed in the current connector menu |
| Arbitrary repository/system events | Custom webhooks, any push pipeline | CI, GitHub Actions, webhooks, or SDK |

## In this section

- [Complete Scheduled tasks guide](/en/skills/automations/scheduled-tasks/): choose an execution mode, write a durable prompt, and define permissions and acceptance

## Official sources

- [OpenAI: Scheduled tasks](https://learn.chatgpt.com/docs/automations)
- [OpenAI: What’s new](https://learn.chatgpt.com/docs/whats-new)
