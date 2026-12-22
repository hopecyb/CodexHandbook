---
legacyVerification:
  status: "verified"
  products: "CLI / API"
  basis: "Checked against the current Non-interactive mode and CLI reference for the use of `--output-schema`, `-o/--output-last-message`, and the `--json` JSONL event stream."
  checkedAt: "2026-11-19"
title: Structured output
description: Make exec produce machine-parseable results for downstream steps, dashboards, and gates.
locale: en
source_locale: zh-CN
source_revision: '68a69d7'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
---

Many first automations assume Codex will return “reasonable-looking prose.” Fine for humans; awkward for scripts.

Structured output solves a direct problem: Codex returns results in a format you specify.

If a non-interactive task only emits free text, downstream steps struggle to judge pass/fail, issue count, or severity. Structured output makes results easier for machines to consume.

## What this page covers

- When to require JSON / Markdown tables / fixed fields
- How to bind a JSON Schema with `--output-schema`
- Fallback when parsing fails

## Common misconceptions

### Structured output is for the next step

JSON and schema are not engineering pedantry—they matter when scripts judge outcomes, bots post comments, or dashboards display results. You need stable shape, not guesswork each run.

### Stable format ≠ reliable conclusions

Structured output guarantees shape, not correct understanding.

It solves the output interface—not task definition and verification.

## A simple split

- Free text: for humans
- Structured output: for programs

If the next step is `jq`, scripts, dashboards, gate rules, or auto-comment bots, do not rely on free-form natural language alone.

## Minimum viable practice

First save the output interface as a versioned JSON Schema, for example `schemas/review-output.json`:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "required": ["pass", "findings"],
  "properties": {
    "pass": { "type": "boolean" },
    "findings": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["severity", "file", "message"],
        "properties": {
          "severity": { "enum": ["P0", "P1", "P2"] },
          "file": { "type": "string" },
          "message": { "type": "string" }
        }
      }
    }
  }
}
```

Have the CLI validate the final message and write it to a file, then let downstream verify the business condition:

```bash
mkdir -p artifacts
tmp=$(mktemp artifacts/.review.XXXXXX)
if codex exec --cd . \
    --output-schema schemas/review-output.json \
    --output-last-message "$tmp" \
    "$(cat prompts/structured-review.md)" \
  && jq -e '.pass == true' "$tmp" >/dev/null; then
  mv "$tmp" artifacts/review.json || {
    status=$?
    rm -f "$tmp"
    exit "$status"
  }
else
  status=$?
  rm -f "$tmp"
  exit "$status"
fi
```

The temporary file sits in the same directory as the real artifact, and it replaces it atomically only when the command, the schema, and the business condition all pass. On failure the non-zero exit code is kept, and an old artifact is not mistaken for this run's result. The prompt should still describe the meaning of the fields, but format constraints are governed by the schema.

## Distinguish three kinds of output

| Entry point | What you get | Suited for |
|---|---|---|
| Default stdout | The final human-readable message | Viewing in a terminal, simple pipes |
| `-o` / `--output-last-message` | Only the final message written to the specified file | Artifacts, combined with `--output-schema` |
| `--json` | A JSONL event stream of the execution | Consuming progress, tool calls, and telemetry; not a single business JSON object |

## Common pitfalls

### 1. Relying only on the prompt saying “output JSON”

The result may carry explanations or drift in its fields. With the current CLI, prefer `--output-schema`; prompt-only is just a compatibility approach for older versions.

### 2. One field name today, another tomorrow

Once a script depends on a field, maintain the schema as an interface rather than changing it casually.

### 3. Expecting structured output to solve every vague problem

What it solves is “stable format”. If the task itself is poorly defined, JSON will only deliver muddled results reliably.

## Recommended workflow

```text
Define schema (version v1)
    → prompt references schema file @schemas/review-output.json
    → exec run
    → validate with jq / custom validator
    → exit 1 if it fails
```

For large output, you can require a file path field, have the Agent write to `artifacts/`, and have CI upload the artifact.

## How to decide

If the output needs to be consumed further by “the next program”, structure it where you can.
If the result is mainly for people to read and discuss, free text is usually more natural.

Whenever a result will be handed on to a program for processing, have Codex return it reliably with the agreed fields.

## Compared with the SDK

| | CLI + output schema | SDK |
|---|---|---|
| Integration cost | Low | Medium |
| Type safety | Convention + validation | SDK types available |
| Suited for | CI scripts | Multi-tenant services |

See [SDK overview](/en/guide/developer-platform/sdk-overview/).

## Common mistakes

- Constraining JSON only through the prompt, so explanations mixed in by the model break parsing
- Changing the schema without bumping the version, so old CI misparses
- Putting secrets in JSON fields that get echoed into logs
- Not designing explicit exit behavior for parse failures

## Acceptance checklist

- [ ] There is a schema file or documented fields
- [ ] CI fails explicitly on parse failure
- [ ] Sample output is kept in `fixtures/` for regression
- [ ] Consistent with the [exit code](/en/guide/developer-platform/non-interactive/exit-codes-and-retries/) strategy

## Reference sources
- [OpenAI: Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- [OpenAI: CLI reference](https://learn.chatgpt.com/docs/cli/reference)
