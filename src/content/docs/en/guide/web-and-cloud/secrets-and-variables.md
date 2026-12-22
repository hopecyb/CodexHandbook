---
legacyVerification:
  status: "verified"
  products: "Cloud"
  checkedAt: "2026-11-19"
title: Secrets and environment variables
description: Distinguish Cloud direct environment variables from network secrets, and understand original-value visibility, proxy substitution, and network boundaries.
locale: en
source_locale: zh-CN
source_revision: 'dbcba7c'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
---

Cloud currently distinguishes direct environment variables from network secrets. The key question is no longer “everything is deleted after setup” but whether programs in the task can read the original value, when the proxy substitutes it, and where requests are allowed to go.

| Type | What the Agent/program sees | Phase | Suitable content |
|---|---|---|---|
| Environment variable | Programs in the environment can read the original value | Setup and task phases, depending on environment configuration | Non-sensitive configuration, or temporary low-privilege credentials whose original value really must be read |
| Network secret | The Agent sees a placeholder; a network proxy substitutes the real value in matching requests | Usable in both setup and task phases | HTTPS authentication requests sent to explicitly allowed domains |

A network secret is not “absent in the task phase”, nor is it a variable that lets any program read the original value directly. The proxy replaces the placeholder only in HTTPS requests to allowed destinations; still narrow domains, ports, methods, and credential permissions to the minimum.

## Example: access a private package registry

Evaluate a network secret first: allow only the private registry domain, and let the proxy replace the placeholder when the package manager sends requests to that HTTPS destination. Do not print the variable in logs, and do not open unrelated domains.

Consider a direct environment variable only if a tool must read the original token in-process and cannot work through the network proxy, and then use a read-only, short-lived, minimally scoped credential. Be explicit that programs and child processes in the task may touch the original value; you cannot describe it as disappearing automatically before the Agent.

## Incorrect example

```text
Configure a production API_KEY as an ordinary environment variable, then ask
the Agent to curl the external service and verify a real order.
```

This lets task programs read a sensitive value and, with network access open, creates a risk of exfiltration or accidental operations. Use test fixtures, mocks, or temporary credentials with very narrow permissions instead; if you only need to authenticate to a fixed HTTPS service, prefer a domain-restricted network secret.

## Configuration review

1. List the values that setup and task phases each actually need.
2. When you only need to authenticate to a fixed HTTPS destination, prefer a network secret.
3. Use a direct environment variable only when a program must read the original value, and narrow the credential's permissions.
4. Never write values into prompts, issues, PRs, the repository, or `AGENTS.md`.
5. Run a secret scanner and inspect setup logs.
6. Rotate regularly and delete credentials no longer in use.

Setup runs in a separate Bash session; a temporary `export` in the script does not automatically become environment configuration. Values needed by later tasks should be declared through environment configuration, not left to the temporary state of a setup shell.

## Relationship to CI

GitHub Actions Secrets and Codex Cloud Secrets are separate storage systems and do not synchronize automatically. You can unify variable **names** for documentation, but do not copy the same production token with more permissions than the task needs.

## After exposure

Revoke or rotate the credential immediately, then clean up the exposed content in logs, chats, issues, and Git history. Deleting the current file alone is not enough to retract a Secret that has already spread.

## Official sources

- [Cloud environments: variables and secrets](https://learn.chatgpt.com/docs/environments/cloud-environments)
