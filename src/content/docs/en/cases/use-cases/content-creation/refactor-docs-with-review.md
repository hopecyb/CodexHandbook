---
caseCategory: development
directoryOrder: 75
contentType: case
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Darwin arm64, Python 3.12.11 standard library."
  summary: "Only the translation-drift exercise was run. The bad case exits 1 and exits 0 after page-by-page review; three regression tests pass. The docs-site build steps are examples; no independent translation review or client test was done."
  evidence:
    - label: "Offline check commands, expected failures, and actual results"
      href: /downloads/translation-drift/validation/run.md
assets:
  - path: /downloads/translation-drift/translation-drift-1.0.0.zip
    purpose: "One Chinese page, two deliberately wrong translations, an offline checker, and page-by-page review references"
    license: CC0-1.0
    version: 1.0.0
title: Refactor docs with review
description: "Refactor an Astro/Starlight docs site in small steps; use one Chinese page and two translations to practise marking them stale, fixing the body, and verifying a shared download."
locale: en
source_locale: zh-CN
source_revision: '6873734'
translation_status: draft
translated_at: '2026-12-22'
---

This case demonstrates a **content engineering** task: multi-file Markdown, sidebar config, build verification. The stack is similar to this handbook, but the pattern applies to any static site.

Want to practise updating translations only? Jump to the [offline exercise with one page and two translations](#translation-drift); no docs site needed first.

## Metadata

| Item | Value |
|---|---|
| Domain | Content creation / docs engineering |
| Entry | CLI or IDE |
| Risk | Medium (many links and navigation) |
| Duration | 1–3 hours (depends on scale) |

Template reference: [Case study template](/en/cases/use-cases/case-study-template/)

## Background

After adding a new handbook chapter, you need to:

1. Update `astro.config` sidebar slugs
2. Fix in-page relative links
3. `npm run build` with zero errors

Humans often miss slugs; this fits Agent **checklist execution + build verification**.

## Preparation

- [ ] Clean git branch
- [ ] Local `npm run build` works
- [ ] List new page paths and target sidebar positions

## Task prompt (example)

```text
Goal: add environment-variables.md under 12-reference and wire it into sidebar and index links.
Constraints: only change src/content/docs and astro.config.mjs; do not upgrade dependencies.
Acceptance: npm run build succeeds; no dead links.
Steps: config first, then md, then update 12-reference/index.md.
```

## Execution notes

- **Config before content**: avoids missing-slug build errors
- Commit in batches of 3–5 files for easier review
- Use [Explore–Plan–Execute–Verify](/en/cases/workflows/explore-plan-execute-verify/)

## Checks

- [ ] Every sidebar slug has a matching file
- [ ] Internal links follow relative path conventions
- [ ] Build log has no Starlight warnings (if team requires zero warnings)

<a id="translation-drift"></a>

## The Chinese source changed: how do you stop other languages teaching the old steps?

A Chinese shopping-cart handout has just changed “edit the original” to “copy first and edit only the copy”, and the download checklist moved to v2. English readers will still damage the original, and Japanese readers will click a checklist that does not exist at the last step. Both pages still build; `reviewed` on a translation only means someone looked at it last time.

<figure class="workshop-illustration">
  <img src="/illustrations/en/translation-drift.webp" srcset="/illustrations/en/translation-drift-560.webp 560w, /illustrations/en/translation-drift.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Three cards with different marks, linked by lines to a source folder and a download tray; a magnifying glass is checking along the connections." loading="lazy" decoding="async">
  <figcaption>A revision marker tells you to look; which file readers should edit and where to download still has to be checked in the body.</figcaption>
</figure>

[Download the offline exercise with one page and two translations (ZIP, v1.0.0)](/downloads/translation-drift/translation-drift-1.0.0.zip). Unzip it and open a terminal in the directory containing `drift.py`; you only need Python 3.10+ and about 20–30 minutes. Run the commands one by one; on Windows you can replace `python3` with `py -3`. The pages in the exercise are in Chinese, English, and Japanese.

```sh
python3 drift.py init
python3 drift.py check
python3 drift.py mark-stale
```

The first only creates a new `work/` and keeps the inputs. The second should exit **1**: English reports `EDIT_TARGET`, Japanese reports `DOWNLOAD`, and both report `REVIEW`. Compare `input/zh-before.md.txt` with `work/zh.md` and tell apart “the file to edit changed” from “the checklist changed”. The third marks both outdated translations `stale` and **keeps the old `source_revision`**; changing a label is not changing the translation.

| Which page | Change only this in the copy | How to review |
|---|---|---|
| `work/en.md` | In step 2, `starter/cart.js` → `work/cart.js` | Read the translation: does it say copy first, then edit only the copy? Do not drop “only”, and never make the original the file to edit. |
| `work/ja.md` | Download target `/ja/downloads/cart-check-v2.txt` → `/downloads/cart-check-v2.txt` | Shared files take no language prefix. Open `work/public/downloads/cart-check-v2.txt` and confirm it really is the new checklist. |

Fix English first and run `python3 drift.py check`: the target error disappears, but `stale` should remain. After checking sentence by sentence, confirm one language at a time; use the actual review date:

```sh
python3 drift.py review en --date 2026-11-30
python3 drift.py check
# Only now fix the Japanese page, and open the checklist to review.
python3 drift.py review ja --date 2026-11-30
python3 drift.py check
```

In the middle you should see `en: OK` while Japanese is still red, exit **1**; only at the end `en: OK` and `ja: OK`, exit **0**. Each review updates `source_revision`, `translation_status`, and `reviewed_at`. Save the red and green output and the two body differences. Running `review` without fixing fails, and you should not clear the red by bulk-refreshing version numbers.

**Do not let a green light read the translation for you.** If English “only” became “never”, the paths are unchanged and the checker might still pass. It only checks this exercise's paths, links, and review records. `reference/` in the package holds two reference results; `python3 test_drift.py` replays everything in a temporary directory without touching your copy. When you take this back to your own site, take “list the affected pages → mark them stale → fix the body and review by hand → confirm language by language”, not the exercise script as a stamp for the whole site.

## Failure recovery

| Issue | Action |
|---|---|
| Sidebar slug error | Fix slug or add md per astro docs |
| Dead link | `grep` target path; fix link or add page |
| Build OOM | Change in batches; increase Node memory locally |

## Retro

- Third similar "new chapter + sidebar" task should become a Skill
- Check off ROADMAP items so docs and plan stay aligned

## References
- This repo's actual M2 docs iteration flow
