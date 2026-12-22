---
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; bundled local sample."
  summary: "Fixed sample of 4 items; checks commitments, proposals, owners, and deadlines, and does not grade free wording."
  evidence:
    - label: "Sample, acceptance rules, and how to rerun"
      href: /downloads/meeting-actions/README.md
assets:
  - path: /downloads/meeting-actions/meeting-actions-1.0.0.zip
    purpose: "Meeting quotes, blank action table, reference answer, and field checks"
    license: CC0-1.0
    version: 1.0.0
title: Artifact-first work
description: Agree on final artifact shape and path first, then derive steps—good for docs, config, reports, and other deliverables.
locale: en
source_locale: zh-CN
source_revision: 'db770b2'
translation_status: draft
translated_at: '2026-12-22'
---

**Artifact-first** means clarifying deliverable shape and location before Codex derives steps. It fits tasks with clear outputs—Markdown docs, OpenAPI, migration scripts, slide outlines—and can pair with [specification-driven work](/en/cases/workflows/specification-driven-work/).

## What this page covers

- How to describe artifact structure instead of process details
- Consistency checks for multi-file deliverables
- Alignment with [Files and artifacts](/en/guide/files-and-artifacts/) capabilities

<span id="meeting-actions"></span>

## Turn meeting notes into action items you can follow up

A table sent to colleagues after a meeting has to tell “I am responsible” apart from “you could ask them”. [Download the meeting actions exercise (ZIP)](/downloads/meeting-actions/meeting-actions-1.0.0.zip), unzip it, and give Codex the 5 sentences of meeting notes in `starter/notes.md`. The table uses three fixed status values from the Chinese materials: `已承诺` (committed), `提议` (proposed), and `待确认` (to be confirmed).

<figure class="workshop-illustration">
  <img src="/illustrations/en/meeting-actions.webp" srcset="/illustrations/en/meeting-actions-560.webp 560w, /illustrations/en/meeting-actions.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="An empty chair beside a meeting table; on the table are a task card someone has signed and a note still waiting to be claimed." loading="lazy" decoding="async">
  <figcaption>Record who said what, then decide whether it is a commitment, a suggestion, or something still to be confirmed.</figcaption>
</figure>

```text
Using the header of starter/actions-template.csv, organize the meeting notes into my-actions.csv without changing the original. For each item give the task, status (use the three status values from README.md exactly), owner, deadline, source sentence ID and original words, then say how to follow up. Where there is no definite person or time, enter “未定”; do not treat the person who made a suggestion as the one doing it. Keep the materials' Simplified Chinese headers, statuses, and verbatim quotes without converting characters. Write definite deadlines as YYYY-MM-DD HH:MM.
```

**Do not just count rows when you check.** In M02, 方晴 both takes on the sign-up page copy and gives a deadline; in M05, 周禾 agrees to review the roadmap but gives no date. Both rows are commitments, but only the first can have a deadline. Check two more: M03 is a proposal, and 林舟, mentioned in M04, has not taken the work on.

Read the output in your own words first, then compare it with `solution/actions.csv`, or ask Codex to run `python3 scripts/check.py my-actions.csv` in the exercise folder to check four citations and key fields. Next, try the [delivery verdict questions](/en/guide/quality/definition-of-done/#delivery-verdict).

## Minimum viable approach

```text
Target artifacts:
- docs/api/auth.md (3 sections: overview, endpoints, error codes)
- Style consistent with @docs/api/users.md

Output outline and bullet points per section first; do not write full text;
after I confirm, generate and self-check internal links.
```

## Recommended workflow

```text
Define artifact list (path + format + sample reference)
    → Outline or skeleton files
    → Human confirmation
    → Fill content + cross-links
    → Verify (lint, link check, preview)
```

For visual artifacts, request screenshots or preview notes—see [Verify artifacts](/en/guide/quality/verify-artifacts/).

## Common mistakes

- Artifact paths don't match repo conventions (wrong directory)
- Single file only, ignoring navigation and index updates
- No sample reference—style feels disjointed
- Binary artifacts (pptx/docx) without instructions for opening and reviewing them manually

## Safety boundaries

- Generated content with third-party copyright needs human compliance review
- Do not overwrite production config paths—produce on a branch or under `draft/` first

## Acceptance checklist

- [ ] All declared files exist and open
- [ ] Format matches reference sample
- [ ] Links / TOC / frontmatter valid
- [ ] Meets [Definition of done](/en/prompts/define-done/)
