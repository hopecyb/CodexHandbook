---
caseCategory: creation
directoryOrder: 85
contentType: case
level: beginner
audiences: [creator, team]
outputs: [markdown]
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "The author's answer was checked cell by cell against seven fictional excerpts. Model outputs and independent readers' completion rates were not tested."
assets:
  - path: /downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip
    purpose: "Three dated fictional source documents, a blank six-cell matrix, the author's answer and notes on checking the evidence."
    license: CC0-1.0
    version: 1.0.0
title: "Case study: Competitive feature matrix"
description: "Compare comments, version history and export options for two fictional products. Cite the evidence for each cell and distinguish confirmed answers from open questions."
locale: en
source_locale: zh-CN
source_revision: "f57773f"
translation_status: reviewed
translated_at: "2026-11-30"
reviewed_at: "2026-11-30"
---

Your team is choosing a task tracker. Can guests comment? How long are previous versions kept? Can a project export its task list directly to CSV? The deliverable isn't a ranking: it's a **two-product, three-question matrix** that lets a colleague verify each answer and see what still needs asking of the vendor.

[Download the offline exercise (ZIP)](/downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip) · [Read the source excerpts](/downloads/competitive-feature-matrix/starter/sources.md) · [Open the blank matrix](/downloads/competitive-feature-matrix/starter/matrix.md)

## 1. Set up your worksheet

Unzip the pack, copy `starter/` to a new `work/` directory and open only `work/`. It contains `sources.md` (seven numbered excerpts from three documents) and `matrix.md` (the blank matrix). Keep the author's answer closed for now. Fill in the table with a text editor or ask Codex for help; the exercise works offline.

The Chinese source pack is a snapshot dated 2026-11-30. Compare only the fictional **纸桥 2.0 Team edition** and **页舟 3.1 Team edition**. A newer document date or the possibility of converting a file is a clue, not a product guarantee.

## 2. Fill one cell, then apply the same rule to the other five

Q1 says invited guests may comment but may not edit the task body. The first cell for 纸桥 could read **“Confirmed: invited guests can comment, but cannot edit the task body [Q1].”** Writing “guests can edit tasks” would be wrong even with the right citation.

| What the evidence says | What to enter |
|---|---|
| An excerpt explicitly answers the question for this version and role | Mark it “Confirmed”; give the yes, no or number, the excerpt ID and any qualification. |
| Two sources disagree about the same question | Mark it “Conflicting evidence — needs confirmation”; record both claims and IDs. Don't use the publication dates to guess which applies. |
| The material describes a related feature without answering the question | Mark it “Insufficient evidence — needs confirmation”; say what's missing and cite the closest passage. |

Try this prompt from `work/`:

```text
Read sources.md and fill in matrix.md only. Compare the Team editions of 纸桥 2.0 and 页舟 3.1. Stay offline; don't read the author's answer.
In every cell, record the status, the answer or gap, and the excerpt ID. Preserve qualifiers such as guest, administrator and direct export.
If sources conflict, quote both passages with their IDs. If no retention period is given, don't invent one.
Below the matrix, write one specific question for the vendor for each unresolved cell.
```

## 3. Follow the citations back before handing it over

For each of the six cells, find the original sentence in `sources.md`. Does the ability to restore an older version tell you how many days it's kept? Is “XLSX only” the same evidence as “CSV is not mentioned”? When two documents covering the same version disagree, did you keep both?

Now open the [author's matrix and notes](/downloads/competitive-feature-matrix/solution/matrix.md). You should find **4 confirmed cells, 1 conflict and 1 with insufficient evidence**. Counts aren't enough: each citation must support its claim, and both open cells need a specific follow-up question. If you turned “not stated” into “not supported”, revise that cell and say what its passage actually establishes.

Keep your own `work/matrix.md` as the deliverable, not the author's answer. The exercise checks your citations and reasoning, not which product wins.

## Optional: repeat with real products

Fix the version, plan, role and date consulted. Replace the fictional excerpts with official sources, keeping the URL and section name for each passage. Record internal trial observations separately from public documentation; leave open questions unresolved until the vendor answers. For a reusable evidence table, see the [source-backed research Skill](/en/skills/examples/research-skill/) and [guide to validating sources](/en/guide/quality/validate-sources/).
