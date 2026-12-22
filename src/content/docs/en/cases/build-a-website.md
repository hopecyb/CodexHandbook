---
caseCategory: creation
directoryOrder: 40
title: 'Build a Website: From Event Materials to a Previewable Page'
description: Download requirements, a starter page, and a reference result to practice responsive layout, keyboard operation, and a reproducible button-link fix.
contentType: case
audiences: [creator, developer]
level: beginner
outputs: [html, markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Original reference page: Python 3.12.11 / Darwin arm64, Codex built-in browser, desktop and narrow screen; keyboard exercise: Playwright 1.62.1 / Chromium 153.0.8010.12, 1280 × 720."
  summary: "The original reference page and link fault were checked in September; the keyboard exercise added in November was measured before and after the fix with the same key sequence. This does not represent cross-browser compatibility, accessibility compliance, or reader completion."
  evidence:
    - label: "Browser review and actual visual fixes"
      href: /downloads/reading-event/validation/browser-review.md
    - label: "Link fault and repair log"
      href: /downloads/reading-event/validation/recovery.json
    - label: "Key-by-key record of the keyboard fault and its fix"
      href: /downloads/keyboard-event/validation/record.md
assets:
  - path: /downloads/reading-event/reading-event-1.0.0.zip
    purpose: "Fixed requirements, synthetic facts, starter HTML, reference page, faulty sample, acceptance template, and verification scripts"
    license: CC0-1.0
    version: 1.0.0
  - path: /downloads/keyboard-event/keyboard-event-1.0.0.zip
    purpose: "Keyboard fault page, fixed page, acceptance sheet, and browser focus trace for the same fictional event"
    license: CC0-1.0
    version: 1.0.0
locale: en
source_locale: zh-CN
translation_status: draft
translated_at: '2026-12-22'
source_revision: '9931f4a'
---

Turn an event brief into a one-page website you can open in a browser. The deliverables are a local static page and an acceptance record. The event and venue are fictional, and the registration method has not been decided.

[Download the complete exercise pack](/downloads/reading-event/reading-event-1.0.0.zip) · [Open the reference result](/downloads/reading-event/solution/index.html) · [Read about the materials](/downloads/reading-event/README.md)

## Goal and preparation

The page includes an event introduction, time, place, capacity, cost, what to bring, and information awaiting confirmation. Its main button links only to participation details on the same page; it must not imply that registration is available.

After extracting the pack, copy `starter` into a new `work` directory and let the model edit only `work/index.html`. Use the pack's `facts.md`, `brief.md`, and `prompt.md` as read-only inputs. Inspect `solution` only after finishing. You can open the HTML directly in a browser without installing frontend dependencies.

To use a local server, follow the optional Python command in the README. If its port is occupied, choose a free one; do not terminate an unknown service.

## Submit the task

```text
Using facts.md and brief.md, complete the current index.html as a one-page site
for a reading meetup. Edit only index.html, using HTML and inline CSS. Add no
dependencies, network calls, deployment, or sending. Keep the registration method
marked as unconfirmed; the main button should only jump to participation details
on this page. Check desktop and 375px narrow views, keyboard focus, and internal
links when done. Report actual checks and unfinished items; do not mark checks
that did not run as passed.
```

The [layout reference](/downloads/reading-event/wireframe.md) describes the reading order for two columns on desktop and one on mobile. Colors and decoration may differ; event facts, unknowns, and acceptance criteria must remain intact.

## Check the result

| Check | Acceptance criterion |
|---|---|
| Facts | 2026-10-17, 14:00–15:30, a fictional reading room, 18 people, free, and bringing a book voluntarily match the materials |
| Unknowns | Registration stays unconfirmed; no invented QR code, phone number, or link |
| Mobile | Readable at 375px without horizontal overflow |
| Interaction | Tab reaches the main button with visible focus; Enter or clicking takes you to participation details |
| Scope | Only `work/index.html` changed; no new dependency, data-collecting form, or external publication |

Copy the [acceptance template](/downloads/reading-event/review-template.md) outside the work directory and fill in your own results. The reference page was written by the author. Its record cannot replace acceptance checks on this run's model output.

## Follow a button-link failure and fix

In the pack, `fixtures/broken.html` has a button pointing to `#signup`, while the actual section is `#participation`. The page looks complete, but the button does not reach its destination.

Optionally run:

```sh
python3 validation/reproduce.py
```

The reproducer checks the broken page in a temporary directory, exits with 1, and reports `missing-fragment`. It then changes only the `href`, checks again, and exits with 0. The original fixture remains unchanged. The [saved log](/downloads/reading-event/validation/recovery.json) contains both results.

Do not “fix” this by deleting the button or ignoring the check. Change the target link only, then click it to verify. The link script cannot assess design, facts, or keyboard experience; check those separately.

<span id="keyboard-event"></span>

## Accept the event page without a mouse

The link address is correct this time, but can someone using only a keyboard reach it? [Download the keyboard acceptance exercise](/downloads/keyboard-event/keyboard-event-1.0.0.zip). It uses the same fictional sharing session with a different fault; you do not need to change the page from the previous section, and there is no real sign-up. The page materials are in Simplified Chinese.

<figure class="workshop-illustration">
  <img src="/illustrations/en/keyboard-event.webp" srcset="/illustrations/en/keyboard-event-560.webp 560w, /illustrations/en/keyboard-event.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="The Tab key of a keyboard is connected to an event page, with a focus ring around one link on the page." loading="lazy" decoding="async">
  <figcaption>Watch the focus ring before pressing the next key. The illustration is not a real screenshot; go by the exercise page for actual positions.</figcaption>
</figure>

**First be a visitor.** Copy `starter/` to `work/` and save a copy of the [acceptance sheet](/downloads/keyboard-event/review.md). Open `work/index.html` in a new desktop browser tab, starting from an address without a `#` fragment. Do not use the mouse at all; watch the focus ring, the outline showing where the next key press will act.

| Press in sequence | What should you see if all is well? |
|---|---|
| `Tab` → `Tab` | “跳到主要内容” (skip to main content) appears first; the second press should put the focus ring on “查看参与说明” (view participation notes). |
| `Shift+Tab` → `Tab` | You can go back to the skip link, then forward to the main link again, with nothing skipped and no trap. |
| `Enter` | Focus moves to the “参与说明” section and the address ends with `#participation`; it still says sign-up is not yet decided. |
| `Tab` → `Enter` | The ring moves to “回到活动标题” (back to the event title); after activation focus returns to the title and the address ends with `#event-title`. |

On the faulty page, **the second Tab skips the main link** and lands on “回到活动标题” further down. Note the first key press that deviates and where it actually landed, then give that to Codex; saying only “the button is broken” may lead it to fix an address that was correct all along.

```text
Fix only work/index.html: pressing Tab twice from the top of the page skips “查看参与说明” and lands on “回到活动标题”.
Keep the existing href values, event details, and focus ring; add no sign-up form, no network access, and send nothing.
Find the attribute that takes the main link out of the Tab order. After changing it, list the keys to retest and leave any result you did not actually check blank.
```

**After the fix, go through it again from the start.** The [reference fix](/downloads/keyboard-event/solution/index.html) only removes `tabindex="-1"` from the main link, so the link with an `href` returns to the normal Tab order. Do not search and replace across the page: the destination section keeps that attribute so it can receive focus on in-page jumps without taking an extra Tab stop. Open another new tab, press the seven keys in the table again, and write the two actual results side by side.

The [measured record](/downloads/keyboard-event/validation/record.md) gives the focus and address at each step before and after the fix on the same Chromium. If your first Tab goes into the browser toolbar, check that the page has focus and that the browser lets Tab reach links; note the environment difference. Passing this one path is not an accessibility review with a screen reader, in all browsers, or of a whole site.

## Actual visual adjustment and verification boundary

On the author's first mobile check, decorative book text overflowed its card. The author adjusted the narrow-view font size and padding, then checked again. Desktop and mobile observations, keyboard focus, the main button, and facts F1–F7 are in the [browser review](/downloads/reading-event/validation/browser-review.md).

This exercise did not test every browser, a physical phone, full screen-reader operation, or independent reader completion. No site was published and no model success rate was measured. Before publishing, separately confirm the hosting destination, public content, and deployment permission.

Next: [review diffs](/en/guide/quality/review-diffs/) · [failure recovery lab](/en/guide/reference/troubleshooting/failure-recovery-lab/)
