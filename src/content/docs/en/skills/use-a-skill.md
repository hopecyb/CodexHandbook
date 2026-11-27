---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Current Codex runtime still supports explicit skill references and automatic matching when appropriate; OpenAI Help \"Skills in ChatGPT\" also confirms Skills are used automatically when helpful. This page focuses on triggers and writing principles."
  checkedAt: "2026-07-26"
title: Use a Skill
description: Explicit and implicit Skill triggers, and how to write a good description.
locale: en
source_locale: zh-CN
source_revision: '5fd7e53'
translation_status: reviewed
translated_at: 2026-07-26
reviewed_at: "2026-10-25"
---

A common early mistake is thinking "once installed, it just works." Using a Skill means having Codex follow a pre-written workflow.

A Skill can be **named explicitly** or **chosen automatically** when the task fits. Knowing both avoids debugging dead ends.


![Illustration: two ways to call a skill side by side — on the left a hand names one toolbox directly (explicit call), on the right the assistant reads labels and picks the matching toolbox itself (implicit trigger)](/illustrations/en/skills-trigger.webp)

## Trigger modes

1. **Explicit**: In supported environments, call with `$skill-name` (name matches frontmatter `name`)
2. **Implicit**: The model judges whether the task fits `description` semantically

## Telling the two apart

- **Explicit**: You directly say "use this Skill"
- **Implicit**: You do not name it, but your task reads like its intended scenario

When first trying Skills, prefer **explicit** triggers. That makes it easier to see:

- Whether the Skill was recognized
- Whether behavior matches expectations
- Whether name and description are correct

## Examples

```text
$pr-review Please review my current uncommitted changes
```

Or in natural language: "Review the diff the team way, focus on tests."

## Common misconceptions

### 1. I wrote a Skill, so it will always auto-trigger

Auto-trigger depends on a clear `description` and whether the task looks like its scenario.

### 2. Natural language and `$name` always behave the same

They do not necessarily behave identically.

`$name` is explicit—good for verification and forcing use. Natural language is convenient but the model may pick the wrong Skill or none at all.

### 3. If a Skill does not trigger, the Skill must be broken

It might also be:

- Wrong name
- `description` too broad
- Task wording missing trigger keywords

When debugging, check not only "is the file there?" but "does it read like something that would be selected?"

## Suggested test order

To get one clean run:

1. Call explicitly with `$skill-name`
2. Check output matches expectations
3. Adjust `description`
4. Test whether natural language triggers it

That separates "Skill content is wrong" from "auto-trigger conditions are weak."

## Writing a good description

- State when to use and when not to use
- Include keywords users might say (review, release, changelog)
- Avoid vague "help the user write code"
- Put core trigger scenarios **first** (Skill list has a character budget)

## Is the description clear enough?

A useful bar: after reading `description`, you know when to use it and when not to.

If it still sounds like "does everything," it is probably too broad.

More concepts: [Skills overview](/en/skills/overview/).
