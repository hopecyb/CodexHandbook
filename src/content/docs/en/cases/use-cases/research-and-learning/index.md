---
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; bundled local sample."
  summary: "On a fixed sample, 20 feedback items and 14 distinct users were checked by ID; no inference about the wider population or technical root cause."
  evidence:
    - label: "Sample, acceptance rules, and how to rerun"
      href: /downloads/feedback-evidence/README.md
assets:
  - path: /downloads/feedback-evidence/feedback-evidence-1.0.0.zip
    purpose: "20 feedback items, blank table, grouped answer, and check script"
    license: CC0-1.0
    version: 1.0.0
title: Research and learning
description: Entry for source-backed research, comparison, and learning cases—search, citations, and conclusion boundaries.
locale: en
source_locale: zh-CN
source_revision: '40f2b17'
translation_status: draft
translated_at: '2026-12-22'
---

Research tasks differ from ordinary Q&A in one way:

> **You want not just an answer, but how it was reached and whether it's reliable.**

## Cases in this group

- [Competitive feature matrix](/en/cases/use-cases/research-and-learning/competitive-feature-matrix/) — Download the source excerpts and blank matrix for two fictional products, fill all six cells, then check each conclusion against the original wording.

<span id="feedback-evidence"></span>

## Turn 20 pieces of user feedback into an issue table

“Upload gets stuck at the end” and “payment is stuck waiting for manual review” both say “stuck”: are they the same problem? [Download the user feedback exercise (ZIP)](/downloads/feedback-evidence/feedback-evidence-1.0.0.zip). The input is `starter/feedback.csv`: each row has a feedback ID, a user ID, and the original words. The output is an issue table that lets you trace every ID back to those words. The materials are in Simplified Chinese.

<figure class="workshop-illustration">
  <img src="/illustrations/en/feedback-evidence.webp" srcset="/illustrations/en/feedback-evidence-560.webp 560w, /illustrations/en/feedback-evidence.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Several feedback slips bearing the same mark are clipped together, while a single slip with a unique mark is kept separately." loading="lazy" decoding="async">
  <figcaption>One person can write several items; an opinion raised only once must still be kept and findable.</figcaption>
</figure>

```text
Using the header of starter/issues-template.csv, organize starter/feedback.csv into my-issues.csv. Group by the specific step and symptom; each feedback item belongs to exactly one main issue. Count feedback items and distinct users in the group separately, list every feedback ID (space-separated), and quote one original sentence per group with its ID. Keep issues raised by only one person, and turn unproven causes into questions to verify. Keep the original table's Simplified Chinese column names and quote verbatim without converting characters. Also report the de-duplicated user count for the whole table.
```

**How to check the books:** F01 and F08 are the same person reporting an upload problem twice, so they count as 2 items and 1 person; F02 is about payment and does not belong with uploads. F06 comes from only one person, yet it concerns whether screen reader users can find the entry point, so do not bury it under “Other”.

Compare with `solution/issues.csv`: 6 issues cover 20 feedback items, with 14 distinct users overall. Adding up people per group gives 15 because U03 appears in two groups. Run `python3 scripts/check.py my-issues.csv` to check that each ID is used exactly once and that quotes match character for character; how severe each issue is still needs a separate judgement.

## What this group emphasizes

- How to require sources and citations
- Turning "I think" into "what I found in evidence"
- Keeping conclusions within what the material actually supports
