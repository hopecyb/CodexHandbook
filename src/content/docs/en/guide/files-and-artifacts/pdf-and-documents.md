---
contentType: guide
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64, Python 3.12.14, Poppler 26.11.0, pdfplumber 0.11.9."
  summary: "All four pages of the two synthetic samples were rendered, checking three quotations, cross-page positions, and the damaged area in the image; this is not a test of other PDFs or of any client's recognition rate."
  evidence:
    - label: "Sample creation, page-by-page rendering, and extraction record"
      href: /downloads/pdf-change-review/validation/record.md
assets:
  - path: /downloads/pdf-change-review/pdf-change-review-1.0.0.zip
    purpose: "Two versions of a fictional handover notice, blank checklist, item-by-item reference answer, and test materials"
    license: CC0-1.0（原创材料）；OFL-1.1（嵌入字体）
    version: 1.0.0
title: PDF and Documents
description: Scope, tools, and verification when Codex reads, summarizes, or generates PDFs and long documents.
locale: en
source_locale: zh-CN
source_revision: 'e0deba4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
---

PDFs are common for specs, papers, scans, and exported reports. Unlike plain text, PDFs are **structurally complex, large, and hard to diff**—they need explicit task design.

Most PDF issues: incomplete structure understanding or scope that is too broad.

## What this page covers

- How to have the Agent “read” PDF content correctly
- [Check two PDFs clause by clause](#pdf-change-review)
- Format and path conventions when generating or updating PDFs
- Verification beyond “file exists”

## Why PDFs are tricky

PDFs may combine:

- Scanned images
- Multi-column layout
- Headers and footers
- Tables
- Mixed images and text

Clearer scope (“which section, what output”) usually means better results.

## Reading PDFs

### Recommended approach

1. **Specify path**: `docs/spec.pdf` or @ reference (per client support)
2. **State the goal**: summary, compare a chapter, extract table data
3. **Page or section**: limit scope on long docs to save context
4. **Sensitive content**: contracts, ID scans—follow [Sensitive context](/en/guide/context/sensitive-context/)

### Limits

- Scanned PDFs may need OCR; spot-check results
- Complex layout, columns, footnotes may lose structure
- Do not stuff huge PDFs into one task—segment or convert to Markdown outline first

<span id="pdf-change-review"></span>

## Two PDF versions: which clauses actually changed?

Before setting up an exhibition you receive two versions of an exhibit handover notice (《展品交接须知》). The person receiving items wants to know whether the work calendar and box labels need changing, not two summaries that each read well. Use the [offline exercise](/downloads/pdf-change-review/pdf-change-review-1.0.0.zip) to make a three-row checklist; the event and materials are fictional and written in Simplified Chinese.

<figure class="workshop-illustration">
  <img src="/illustrations/en/pdf-change-review.webp" srcset="/illustrations/en/pdf-change-review-560.webp 560w, /illustrations/en/pdf-change-review.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Two proofs side by side with marks on different pages, and an unclear impression under a magnifying glass." loading="lazy" decoding="async">
  <figcaption>Find the same clause first, then compare wording; the illustration is not the exercise original, so rely on the two PDFs for judgements and quotations.</figcaption>
</figure>

1. **Identify the versions.** Open [proof A (old)](/downloads/pdf-change-review/input/old.pdf) and [proof B (new)](/downloads/pdf-change-review/input/new.pdf) side by side, 2 pages each. Copy the [blank checklist](/downloads/pdf-change-review/starter/review.md), check only clauses one to three, and do not treat edition marks or footers as clauses.
2. **Find by clause number, not by page.** Copy the old page number and original sentence, then find the same clause in the new version. When a sentence vanishes from old page 1, turn to new page 2 first. If not one character changed, what changed is the page reference, not the handover practice.
3. **Go back to the page.** Zoom in on “第三条　签收” (clause three, sign-off) on new page 2. The heading is selectable but the body is an image; copy only characters you can read clearly and put brackets where it is damaged. Something an extraction tool did not read was not thereby deleted, and the old number cannot answer for the new version.

```text
Check input/old.pdf and input/new.pdf; fill in only my checklist and do not change the originals.
For each item give old page + original sentence, new page + original sentence, a verdict (content changed / only moved pages / to be verified), and the impact.
Find the matching place by clause number first, then look at the actual page; mark any gap where text cannot be made out and say which material is still needed.
Tell the person receiving items in two sentences: what to change now and what must wait for confirmation.
```

**Acceptance:** cover the “verdict” column; could another reader verify it independently from the two page numbers? For clause one they should be able to point out that the date changed but the time did not; for clause two they need both places with the identical sentence; for clause three they must say which field is missing and whom to ask for a clear original. Then look at the [item-by-item reference answer](/downloads/pdf-change-review/solution/review.md) and the [four-page test record](/downloads/pdf-change-review/validation/record.md). The table only answers differences provable on paper; it does not judge the validity of a real contract.

## Common misconceptions

### 1. Whole PDF ≠ reliable key points

For long, complex, or scanned PDFs:

- Specify range
- Specify task
- Process in segments

### 2. Scanned vs text PDFs differ a lot

Scans rely on OCR; OCR errors propagate to summaries and extractions.

### 3. PDF file exists ≠ done

Also verify:

- Opens correctly
- No garbled text
- Page count, TOC, tables correct
- CJK fonts embedded if needed

## Generating or updating PDFs

| Approach | Fits |
|---|---|
| Compile from Markdown/LaTeX | Technical docs, reports (reproducible) |
| Print from HTML | Simple layout |
| Library generation (e.g. reportlab) | Programmatic tickets, labels |

In the prompt specify:

- Output path and filename
- Page size, language, fonts (CJK PDFs especially)
- Whether to commit (large binaries often artifact or release)

## Copy-paste prompt pattern

```text
Read only pages 12–18 of `docs/spec.pdf` and extract acceptance criteria.
Do not summarize the whole document.
If OCR or layout is uncertain, say so explicitly.
```

## Repo policy

- Large PDFs: **Git LFS** or out of repo
- When diff is unreadable, verify by **opening file** + [Verify artifacts](/en/guide/quality/verify-artifacts/)
- Generated outputs: [Verifying generated artifacts](/en/guide/files-and-artifacts/generated-artifacts/)

## Common mistakes

- “Change one word in PDF” without editable source (`.md` / `.tex`)
- Confidential PDF in public repo then Cloud processing
- Accept on “file exists” without opening

## Acceptance checklist

- [ ] PDF opens in target reader/print environment
- [ ] Page count, TOC, key tables match expectation
- [ ] Repo size and LFS policy meet team norms

For PDFs, narrower scope is steadier. After generation, open and confirm content—not just presence.
