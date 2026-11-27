---
legacyVerification:
  status: "verified"
  products: "ChatGPT desktop App / Codex CLI / IDE"
  checkedAt: "2026-08-25"
title: Debug MCP connections
description: Diagnose MCP failures across configuration, transport, authentication, and tool layers.
locale: en
source_locale: zh-CN
source_revision: 'de0bea5'
translation_status: reviewed
translated_at: 2026-08-26
reviewed_at: "2026-10-25"
---

“MCP tool does not work” hides several failure layers. Identify the layer first, then change one variable.

![Illustration: a transparent four-layer cross-section — configuration, transport, authentication, tools — with an assistant inspecting each layer by flashlight while a broken pipe segment is repaired](/illustrations/en/mcp-debugging.webp)

## Preserve four pieces of evidence

```bash
codex mcp list
codex mcp --help
node --version    # only for a Node.js STDIO server
python3 --version # only for a Python STDIO server
```

Also record server name, STDIO versus Streamable HTTP, exact error, and whether it occurred in App, CLI, or IDE. Never record the complete token.

## Four-layer triage

| Layer | Symptom | First check |
|---|---|---|
| Configuration | Server absent from list | File path, TOML syntax, server name, `enabled` |
| Startup/connection | Initialization timeout | STDIO command and PATH, or HTTP URL, TLS, proxy |
| Authentication | 401/403 or sign-in request | OAuth state, token environment variable, scope |
| Tool | Server online but call fails | Tool name, arguments, allowlist, timeout |

## 1. Confirm configuration loaded

- User file: `~/.codex/config.toml`.
- Project file: `.codex/config.toml`, loaded only for a trusted project.
- App, CLI, and IDE share configuration on one Codex host; do not maintain drifting copies.
- Use `codex mcp list` or `/mcp`; file existence is not success evidence.

## 2. STDIO startup failure

Check that `command` is on PATH, runtime version is supported, `cwd` exists, and dependency provenance is trusted.

Running the command directly proves only that it starts. A protocol server may wait indefinitely for input; that is not a complete tool-call test.

Raise `startup_timeout_sec` only for a genuinely slow initialization. The default is 10 seconds; a huge value can hide a wrong command.

## 3. Streamable HTTP connection failure

Check in order:

1. URL and TLS certificate.
2. Corporate proxy or VPN.
3. Existence of the environment variable named by `bearer_token_env_var`.
4. Whether OAuth needs `codex mcp login <server-name>` again.
5. Whether server logs received initialization.

Do not temporarily put the token in static `http_headers`; it can leak into configuration and screenshots.

## 4. Server online, tool unavailable

| Symptom | Check |
|---|---|
| Tools absent | `enabled_tools` / `disabled_tools`, server tool list |
| Tool not found | Server version, renamed tool, stale session list |
| Argument validation | Tool schema rather than old prompt fields |
| Timeout | Smaller query, then `tool_timeout_sec`; default 60 seconds |
| Empty result | Verify source-system visibility and filters with the same identity |

## Minimal reproduction prompt

```text
Inspect only MCP server <server-name>:
1. Report visible tool names.
2. Call <readonly-tool> with <minimal-arguments>.
3. Preserve the error type and server message, but redact credentials.
4. Do not call another server or write.
```

## Acceptance after repair

- [ ] `codex mcp list` shows expected state.
- [ ] One read-only tool succeeds with minimal arguments.
- [ ] The root cause names a layer rather than “restart fixed it.”
- [ ] Temporary tokens, debug logs, and broad permissions are removed.
- [ ] Team configuration and repair notes are updated.

## Official source

- [OpenAI: Model Context Protocol](https://learn.chatgpt.com/docs/extend/mcp)
