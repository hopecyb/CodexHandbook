---
title: Handbook updates and corrections
description: See handbook changes, affected exercises, verification boundaries, and how to report a problem tied to a specific page.
contentType: reference
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: Compiled from the current repository content and run records. This is a handbook change log, not an OpenAI product release log or a claim that the site has been deployed.
locale: en
source_locale: zh-CN
source_revision: 'dc211fe'
translation_status: draft
translated_at: '2026-12-22'
---

This page records what changed in the handbook, which tasks are affected, and what has been verified. Dates refer to content preparation. For actual publication status, check the version of the site you are visiting. For changes to product capabilities, follow the official sources linked from the relevant tutorials.

The linked downloads and historical run records are shared source materials and may contain Chinese text; this English page does not imply that those files have been translated.

<span id="twelve-topics"></span>

## 2026-11-30: how to read the 12 additions

No need to read from start to finish. If you are just starting, look at the first three; if you already have files to handle, pick by task. The six new exercise packages sit in their pages; no sign-in and no uploading your own material.

| Type | Your problem | What you take away |
|---|---|---|
| Diagram | [After you close the chat, what remains?](/en/guide/foundations/threads-tasks-and-projects/#state-after-close) | One picture separating chat history, working directory, Git commits, and cloud results |
| Decision guide | [Hand it to Codex, write a script, or do it yourself?](/en/guide/start-here/what-is-codex/#choose-human-script-or-codex) | Split off the step to hand over by consequence, verifiability, and repetition |
| Version reference | [I used to do it this way; must I change now?](/en/guide/updates/#migration-quick-reference) | Old wording, which clients it affects, and how to confirm without running a real task |
| Development | [Fix a shopping-cart bug on Windows](/en/cases/use-cases/software-development/fix-a-bug-with-verification/#powershell-cart) | Check red and green tests on a working copy in PowerShell |
| Documentation | [Outdated translation, broken link, or changed meaning?](/en/cases/use-cases/content-creation/refactor-docs-with-review/#translation-drift) | A revision record that keeps machine checks and human judgement apart |
| Reading | [Two PDF versions: which clauses actually changed?](/en/guide/files-and-artifacts/pdf-and-documents/#pdf-change-review) | Real changes, page moves only, and missing evidence, listed separately |
| Migration | [Moving from Claude Code or Cursor to Codex](/en/guide/choose-your-client/#agent-import) | Migrate one item and check that it takes effect in the new client |
| File exercise | [Tidying files: what about duplicate names?](/en/guide/context/file-and-folder-context/#organize-files) | A previewable plan that never overwrites same-named files, with recovery steps |
| Collaboration | [Turn meeting remarks into action items](/en/cases/workflows/artifact-first-work/#meeting-actions) | Commitments, suggestions, and open questions kept apart; nothing claimed for others |
| Research | [Who said the 20 pieces of feedback?](/en/cases/use-cases/research-and-learning/#feedback-evidence) | Deduplicate by user; keep same-words-different-cause feedback and minority views |
| Web | [Check an event page without a mouse](/en/cases/build-a-website/#keyboard-event) | A repeatable keyboard path and focus records before and after the fix |
| Delivery judgement | [Would you ship this result as it is?](/en/guide/quality/definition-of-done/#delivery-verdict) | Decide first, then check the key fields against the original words |

<span id="migration-quick-reference"></span>

## I used to do it this way; must I change now?

First see whether the change comes from a **product version** or a **handbook correction**. The table was checked as of 2026-11-30; it does not mean every feature shipped that day. For the CLI, run `codex --version` and compare with your own client's help. To look up usage you need not send a task or change permissions.

<figure class="workshop-illustration">
  <img src="/illustrations/en/migration-quick-reference.webp" srcset="/illustrations/en/migration-quick-reference-560.webp 560w, /illustrations/en/migration-quick-reference.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Two mechanical drawings of different versions side by side, with a gauge at hand for checking the new one." loading="lazy" decoding="async">
  <figcaption>Check versions like proofreading drawings: keep the old claim, the new usage, and your own environment apart.</figcaption>
</figure>

| Old usage or claim | What to do now | Affected entry points | How to confirm |
|---|---|---|---|
| Old scripts use `codex exec --full-auto` | CLI 0.147.0 removed the flag. If you need workspace writes, use `--sandbox workspace-write` as the release notes say; check the approval policy separately and do not switch to skipping approvals. | Non-interactive CLI scripts; the desktop app has no command line to copy. | Look at the sandbox options in `codex exec --help` where the script really runs, without passing a task. See the [0.147.0 release notes](https://github.com/openai/codex/releases/tag/rust-v0.147.0). |
| Switching tools means moving all settings by hand | Versions that support import let you pick only what you need; try one rule with no sensitive information first. | Import in the desktop app and `/import` in the CLI are different interfaces. | Check the sources and types listed in the import preview; if there is no entry point, keep the original setup. See the [August 11 update](https://learn.chatgpt.com/docs/changelog) and the [migration steps](/en/guide/choose-your-client/#agent-import). |
| "Rename a chat with `/title`", "view the queue with `codex queue`" | The former sets the terminal title; rename chats with `/rename`. The latter delivers a message to an existing session and is not a read-only query. | CLI interactive commands and terminal subcommands; not web buttons. **This is a handbook correction.** | Type `/` in the composer to read command descriptions; in the terminal only read `--thread` and `--message` in `codex queue --help`, without trial sends. See the [official command list](https://learn.chatgpt.com/docs/developer-commands?surface=cli). |
| Waiting for an approval prompt as proof a file was written | Workspace and permission settings decide whether extra approval is needed. Look at the actual file or diff instead of judging by a prompt. | Local CLI / desktop app; managed environments also follow organization policy. **This is also a handbook correction.** | Check the current mode and directory first; after the task, view the target file read-only. See [official approval docs](https://learn.chatgpt.com/docs/agent-approvals-security) and [your first task](/en/guide/getting-started/run-your-first-task/). |

## 2026-11-30 · Approvals, exercise directories and a feature comparison

- For the [first task](/en/guide/getting-started/run-your-first-task/), check the directory and file before sending the request, then inspect the diff. A write need not trigger a prompt. See [approvals and sandboxing](/en/guide/cli/approvals-and-sandbox/) for differences between modes.
- The [shopping-cart case](/en/cases/use-cases/software-development/fix-a-bug-with-verification/) and [developer path](/en/guide/learning-paths/developer/) both use the exercise root: copy `starter/` to `work/` and run `work/cart.test.js` before and after the fix. If you tried the old exercise, keep your edits and start from a fresh copy rather than overwriting the existing folder.
- The [case directory](/en/cases/) lists how to get the materials. The [beginner path](/en/guide/learning-paths/beginner/) lists only what is in the download. The [prompt comparison](/en/prompts/comparison-lab/) distinguishes 12 recorded runs from general performance claims.
- The [competitive feature matrix](/en/cases/use-cases/research-and-learning/competitive-feature-matrix/) now includes offline sources, a blank worksheet and a reference answer. Of six cells, one has conflicting evidence and one has insufficient evidence; explain what each would need to be resolved.
- The [CLI reference](/en/guide/reference/commands/) distinguishes sending a message from querying a queue; the [slash command reference](/en/guide/reference/slash-commands/) distinguishes a terminal title from a saved chat name. [Review a PR](/en/cases/review-a-pr/) uses the name declared by the downloadable Skill: `$scoped-review`.

## 2026-09-18: Exercises readers can follow and their verification boundaries

| Change | What it means for readers | Verification record |
|---|---|---|
| The [weekly sales report](/en/cases/analyze-a-spreadsheet/) now has complete inputs and outputs | Download 46 rows of synthetic data to practice refunds, deduplication, and period-over-period changes | [Independent algorithm check](/downloads/sales-weekly-report/record.md) |
| The [source-backed article](/en/cases/write-an-article/) now has a fact map and conflicting material | Practice preserving unknowns without treating a synthetic interview as real testimony | [Source and structure checks](/downloads/source-backed-article/validation/record.md) |
| The [slide deck](/en/cases/create-a-slide-deck/) provides PPTX, PDF, and eight preview pages | Inspect editable text and slide appearance; compatibility with every app is not guaranteed | [Software and rendering record](/downloads/article-to-slides/validation/record.md) |
| The [creator path](/en/guide/learning-paths/creator/) and [developer path](/en/guide/learning-paths/developer/) now proceed through artifacts | Each step includes materials, acceptance checks, and a next step; developers can record red and green tests | [Developer rerun record](/downloads/developer-path/run-record.json) |
| [Four Skill types](/en/skills/examples/) now have complete downloadable packages | Review, writing, research, and automation each have references and checks; trigger samples are not routing measurements | “Verification environment and evidence” on each detail page |
| [Issue triage](/en/cases/use-cases/team-automation/issue-triage-suggestions/) corrects its schema and launch threshold | “Three samples and 80% agreement” is no longer presented as a basis for launch; human review remains advised | [Dry-run record](/downloads/issue-triage/validation/record.md) |
| [Link checking](/en/cases/use-cases/team-automation/scheduled-link-check/) and [failure recovery](/en/guide/reference/troubleshooting/failure-recovery-lab/) now include run materials | Reproduce local errors and recovery. External links, real scheduling, and sign-in failures remain untested | [Recovery record](/downloads/failure-recovery/validation/record.md) |

## 2026-09-18: Case filtering and learning-path navigation

The [case directory](/en/cases/) supports filtering by task type and keyword, with shareable filtered URLs. Cards take outputs and verification status from case metadata. In the Simplified and Traditional Chinese versions, learning-path sidebars show only the current path, steps, and related help; the beginner overview is pinned first and the five steps are numbered. Empty filter results can be reset. Without scripts, readers can still browse every case.

## 2026-09-18: Twelve recorded prompt comparison runs

The [three prompt comparisons](/en/prompts/comparison-lab/) now include two actual runs for each variant, A and B, in each of three tasks—a weekly sales report, a source-backed article, and a bug fix—for 12 runs total, with artifacts, elapsed time, and criterion-by-criterion scores. The [results package](/downloads/prompt-comparison-results/prompt-comparison-results-1.0.0.zip) retains tool errors, missing log fields, and redacted path hashes. The primary Agent reviewed the runs without blinding, model labels are unknown, and the results do not establish a general success rate or time savings.

## 2026-09-18: Complete website exercise

The [build a website case](/en/cases/build-a-website/) now includes fixed requirements, a starter HTML page, a reference result, an acceptance template, and a broken button anchor to diagnose. The reference page was checked on desktop and at a 375px narrow viewport, with actual fixes and link logs retained. It makes no claim about deployment, sign-ups, or model performance.

## 2026-09-18: A more focused Chinese entry point

The home page now groups tasks, role-based paths, troubleshooting, and reusable materials, removing repeated positioning and capability explanations. Simplified and Traditional Chinese main navigation emphasizes tasks, learning paths, and the reference directory. The roadmap moved into the resources menu, and mobile uses the same entry points.

## 2026-09-18: Fixed beginner materials and recovery exercise

The [five-step beginner path](/en/guide/learning-paths/beginner/) uses one set of synthetic event materials, a reference announcement, four error samples, and review and handoff templates. The exercise progresses from read-only work and a single-file edit to restoring a real copy. The author's script record proves only the file-operation sequence; there is no independent model evaluation or evidence that readers completed it successfully.

## 2026-09-18: Roadmap dates and practice entry points

The [AI application roadmap](/en/ai-roadmap/) now distinguishes papers, product launches, engineering articles, and project topics that are not sorted by first-release date. Each topic has specific sources and a practice entry point. The date of one article is no longer used as the date of an industry-wide trend, and structural checks of a Skill package are not presented as a client trigger test. Original URLs remain, but historical year-month labels are not current event dates. Each topic provides source links and applicability limits in the body.

## 2026-09-18: Clarifications that prevent common misreadings

- The pricing entry is now “Price reference.” Sourced snapshots in their original currencies are separated from unknowns; estimates no longer drive a global high-to-low price comparison. Check the actual seller's display before buying.
- Relevant pages now explain sources, applicability, and actual run scope directly in the body. A “run tested” claim covers only the named scripts and environments; it is not a reliability rate for model output.
- [Instruction priority](/en/guide/context/context-priority/) distinguishes message roles, how project instructions are discovered, and execution permissions. It no longer broadly claims that newer or stricter instructions always win.
- [SDK](/en/guide/developer-platform/sdk-overview/) and [Webhook](/en/guide/developer-platform/webhooks/overview/) pages distinguish local execution, self-hosted services, and callback design; proposed interfaces are not presented as official contracts.
- [Task levels](/en/prompts/ask-for-a-plan/) distinguish direct execution, planning first, and action approval, avoiding pauses at every step regardless of risk.

The relevant pages describe their sources and limits in the body. This update summary is not a complete API reference.

## If you find a problem on a page

Every handbook page has a localized “Report a page issue (GitHub draft)” link in its footer. It includes only the page title and site path, then opens a public Issue draft that has not been submitted. Review it before submitting it yourself; a GitHub account is required.

Identify the section, expected and actual content, necessary environment, and public evidence. Remove API keys, account details, private paths, customer data, and unredacted logs. The draft does not collect task records or include the page query string.

Without a GitHub account, copy the page path and problem description into a local note and ask a collaborator with access to submit it. This does not promise a response time or send a message automatically.

## How maintainers handle reports

After reproducing an issue or checking the source, record why it was accepted, revised, or could not yet be confirmed. When changing a product fact, update the body and its evidence without marking unrelated pages as updated. When changing an exercise, synchronize the source material, download package, and article. If an earlier conclusion is invalid, explain the impact of the old approach and the migration steps instead of simply saying the content was “improved.”

When updating this page, link the affected pages and public sources and state what remains untested. This is a community handbook change log, not an official OpenAI release log.
