---
title: AI application roadmap
description: Distinguish papers, product launches, engineering articles, and the author’s learning suggestions; then move from each topic into practice.
locale: en
source_locale: zh-CN
source_revision: '95054c7'
translation_status: draft
translated_at: '2026-12-22'
prev: false
next:
  link: /en/ai-roadmap/timeline/
  label: Events and topic index
verification:
  kind: source-checked
  checkedAt: "2026-11-19"
  summary: Roadmap events are still organized by primary source; an entry point for current product changes was added so that topic history is not mistaken for a product changelog.
  evidence:
    - label: OpenAI Changelog
      href: https://learn.chatgpt.com/docs/changelog
    - label: OpenAI What's new
      href: https://learn.chatgpt.com/docs/whats-new
---

This map separates verifiable public events from learning suggestions. **Dates refer only to the papers, announcements, or articles listed in the table. They do not automatically mark when a concept was invented, adopted across an industry, or became mature.** Different techniques can be used together; chronological order is not a required learning sequence.

Each topic page offers primary sources, scope limits, and a practice exercise on this site. Checking sources is not the same as running software. The original URLs are retained; a year or month in a URL may differ from the corrected event date. Follow the date in the article text.

## Current product changes

This page is a roadmap of topics and public events, **not a 2026 product changelog**. As of 2026-11-19, the current product also includes GPT‑6.2 Sol/Astra, Hooks GA, Automations/Team Tasks triggered by supported app events, Record & Replay, Appshots, browser annotations, mobile remote access, and other capabilities. Their plans, regions, clients, and maturity differ, so this roadmap alone cannot tell you whether your account has them.

- Model selection: [How to choose a ChatGPT and Codex model](/en/guide/reference/model-selection/)
- Automation: [Scheduled tasks](/en/skills/automations/)
- Official news: [Changelog](https://learn.chatgpt.com/docs/changelog) · [What’s new](https://learn.chatgpt.com/docs/whats-new)
- Official pages for new capabilities: [Hooks](https://learn.chatgpt.com/docs/hooks) · [Record & Replay](https://learn.chatgpt.com/docs/extend/record-and-replay) · [Appshots](https://learn.chatgpt.com/docs/appshots)

Check product facts through the dated entry points above; the timeline below continues to cover only topic history and learning navigation.

![AI application engineering roadmap: Harness Engineering, Skills, context engineering, multi-agent collaboration, tool use, MCP, function calling, prompt engineering, and RAG in reverse chronological order, with the same dates as the table below](/illustrations/en/roadmap-ai-application.webp)

## Verifiable events

| Date | Type | Topic and specific event |
|---|---|---|
| 2026-02-11 | Engineering article | [Harness Engineering](/en/ai-roadmap/timeline/2026-02-harness-engineering/): Harness engineering article |
| 2025-10-16 | Engineering article | [Skills](/en/ai-roadmap/timeline/2026-04-skills/): Public introduction of Agent Skills |
| 2025-09-29 | Engineering article | [Context Engineering](/en/ai-roadmap/timeline/2025-09-context-engineering/): Article on context engineering |
| 2025-06-13 | Engineering article | [Multi-agent collaboration](/en/ai-roadmap/timeline/2025-06-multi-agent/): Engineering article on a multi-agent research system |
| 2025-03-11 | Product launch | [Tool Use](/en/ai-roadmap/timeline/2025-03-tool-use/): Announcement of agent tools |
| 2024-11-25 | Public protocol release | [MCP (Model Context Protocol)](/en/ai-roadmap/timeline/2024-11-mcp/): Public announcement of MCP |
| 2023-06-13 | Product launch | [Function Calling](/en/ai-roadmap/timeline/2023-06-function-calling/): Function calling launch announcement |
| 2022-11-30 | Product launch | [Prompt Engineering](/en/ai-roadmap/timeline/2022-11-prompt-engineering/): ChatGPT launch announcement |
| 2020-05-22 | Paper publication | [RAG (Retrieval-Augmented Generation)](/en/ai-roadmap/timeline/2023-11-rag/): Original RAG paper and submission history |

## Project topics

Read the following projects separately rather than ordering them by an unconfirmed first-release date.

- [OpenSpec (specification-driven development)](/en/ai-roadmap/timeline/2026-01-openspec/): The project’s official release page documents v1.0.0 (The OPSX Release). This review does not infer the project’s first release date from that version or retain an npm first-release date unsupported by the evidence reviewed.
- [OpenClaw (personal AI assistant project)](/en/ai-roadmap/timeline/2026-01-openclaw/): This page uses the official OpenClaw repository as the source for the project’s identity and description. This review did not find enough evidence to confirm its first release, so no first-release date is shown.

## Choose an exercise for your current task

- First time using Codex: start with the [beginner path](/en/guide/learning-paths/); you do not need to study the entire timeline first.
- Improve task instructions: use the [prompt comparison materials](/en/prompts/comparison-lab/) to save outputs and scores. This site has no measured conclusion about model effectiveness.
- Need supporting sources: use the [sourced-article exercise](/en/cases/write-an-article/) to practice matching claims to evidence.
- Need reliable reuse: choose a [Skill example](/en/skills/examples/) and check its inputs, boundaries, and verification record.
- Repeated execution failures: use the [failure-recovery lab](/en/guide/reference/troubleshooting/failure-recovery-lab/) to practice reading logs and changing one variable at a time.

The value of a topic for learning depends on your task. This section no longer uses labels such as “rising” or “emerging” to divide the entire industry into stages without a common measurement basis.
