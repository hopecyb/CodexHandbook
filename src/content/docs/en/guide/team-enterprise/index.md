---
legacyVerification:
  status: "verified"
  products: "Organization / team features (depending on plan)"
  basis: "Current OpenAI Help Center and Plugin/app documentation continues to emphasize governance capabilities for team adoption of Codex/ChatGPT, including role-based access, Plugin enablement, action approvals, data boundaries, and audit responsibilities. This page only navigates the team and enterprise chapter, focusing on the governance model and reading order without depending on specific administration paths."
  checkedAt: "2026-07-26"
title: Teams and Enterprise
description: Adoption, standards, administration, and security governance for scaling Codex without losing control.
sidebar:
  order: 70
locale: en
source_locale: zh-CN
source_revision: '62b8606'
translation_status: draft
translated_at: 2026-11-30
---

The **Teams and enterprise** chapter is for engineering leads, platform teams, and security teams. It focuses on moving Codex from individual usefulness to team-level manageability, auditability, and review. Read alongside [Learning paths · Team](/en/guide/learning-paths/team/); this chapter emphasizes governance and implementation.

If you currently use Codex on your own or are still learning the basics, you can leave this chapter until later. It mainly covers how to clarify boundaries, processes, and responsibilities when many people use it together.

The main questions are:

- Who can use it
- What scope of action is allowed
- How problems can be traced
- How high-risk extensions are approved

![Illustration: a team and multiple Agents collaborate around shared rules inside guardrails, with a human signing off at a review desk](/illustrations/en/team-guardrails.webp)

## Chapter contents

- [Maintaining shared instructions and Skills](/en/guide/team-enterprise/shared-instructions-maintenance/): review, versioning, deprecation and retirement, and quarterly health checks.
- [Cost and usage guardrails](/en/guide/team-enterprise/cost-and-usage-guardrails/): task budgets, stop conditions, and team weekly reports.

- A path from a small team pilot to organization-wide rollout
- Security, compliance, and extension (Plugin/MCP) risks
- Cross-references to other handbook chapters

## Who should read this

| Role | Suggested starting points |
|---|---|
| EM / lead | [Threat model](/en/guide/team-enterprise/security/threat-model/) · [Acceptable use](/en/guide/team-enterprise/governance/acceptable-use/) |
| Platform engineering | [Team rules](/en/guide/customization/rules/team-rules/) · [Hooks](/en/skills/hooks/hooks-overview/) |
| Security | [Plugin and MCP risks](/en/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Prompt injection](/en/guide/team-enterprise/security/prompt-injection/) |

## Governance model (conceptual)

```text
Policy (organization-managed controls, AUP)
    ↓
Standards (AGENTS.md, approved extension list)
    ↓
Execution (rules, sandbox, Hooks, CI)
    ↓
Observation (audits, metrics, retrospectives)
```

## Chapter navigation (getting started)

| Topic | Pages |
|---|---|
| Security | [Threat model](/en/guide/team-enterprise/security/threat-model/) · [Plugin/MCP risks](/en/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Prompt injection](/en/guide/team-enterprise/security/prompt-injection/) |
| Governance | [Acceptable use policy](/en/guide/team-enterprise/governance/acceptable-use/) |

The roadmap will add adoption, administration, deployment-patterns, and other details. See [chapter-outline](https://github.com/hopecyb/CodexHandbook/blob/main/docs/planning/chapter-outline.md) (repository planning document).

## Relationship to customization

- The organization-managed layer in [AGENTS.md precedence](/en/guide/customization/agents-md/scope-and-precedence/)
- [Team rule policies](/en/guide/customization/rules/team-rules/)

## Common mistakes

- Buying seats without training or standards
- Treating a relaxed personal sandbox as the organization default
- Approving all community Plugins without an inventory

## Acceptance checklist

- [ ] A written AUP or equivalent policy exists
- [ ] High-risk extensions have an approval process
- [ ] Incident contacts are clear (security/platform)

## Common misconceptions

### 1. Do I need this chapter if I work alone?

You do not necessarily need to study it now.  
But keep in mind that once Codex becomes a team system rather than an individual tool, writing prompts is no longer the only concern.

### 2. Why does this chapter keep discussing audits, governance, and policies?

In a team environment, the greater risk is that boundaries gradually become blurred as many people use the system together over time.

### 3. Where should I start if I only want the concepts?

Start with:

- [Plugin and MCP risks](/en/guide/team-enterprise/security/plugin-and-mcp-risk/)
- [Acceptable use policy](/en/guide/team-enterprise/governance/acceptable-use/)

If your priority is getting started individually, leave this chapter until later and return when you begin team rollout, permission management, or risk control.
