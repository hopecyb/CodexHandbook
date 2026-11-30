---
legacyVerification:
  status: "verified"
  products: "Organisationsversion / Teamfunktionen (tarifabhängig)"
  basis: "Die aktuellen OpenAI-Hilfe- und Plugin-/App-Dokumente betonen weiterhin, dass der Teameinsatz von Codex/ChatGPT Governance-Funktionen wie rollenbasierten Zugriff, Plugin-Aktivierung, Aktionsfreigaben, Datengrenzen und Auditverantwortung benötigt. Diese Seite dient nur der Navigation im Team- und Unternehmenskapitel, konzentriert sich auf Governance-Modell und Lesereihenfolge und bindet sich nicht an konkrete Verwaltungspfade."
  checkedAt: "2026-07-26"
title: Teams und Unternehmen
description: Einführung, Standards, Verwaltung und Sicherheits-Governance für einen kontrollierten Codex-Einsatz im großen Maßstab.
sidebar:
  order: 70
locale: de
source_locale: zh-CN
source_revision: '62b8606'
translation_status: draft
translated_at: 2026-11-30
---

Das Kapitel **Teams und Unternehmen** richtet sich an Engineering-Verantwortliche sowie Plattform- und Sicherheitsteams. Es zeigt, wie Codex vom persönlichen Werkzeug zu einem im Team steuerbaren, prüfbaren und auswertbaren System wird. Zusammen mit dem [Lernpfad · Team](/de/guide/learning-paths/team/) gelesen, liegt der Schwerpunkt dieses Kapitels stärker auf Governance und Einführung.

Wenn du Codex bislang allein nutzt oder die Grundlagen noch kennenlernst, kannst du dieses Kapitel zurückstellen. Hier geht es vor allem darum, Grenzen, Abläufe und Verantwortlichkeiten bei gemeinsamer Nutzung zu klären.

Im Mittelpunkt stehen diese Fragen:

- Wer darf es nutzen?
- Welcher Handlungsumfang ist erlaubt?
- Wie werden Probleme nachverfolgt?
- Wie werden risikoreiche Erweiterungen freigegeben?

![Illustration: Ein Team und mehrere Agenten arbeiten an gemeinsamen Regeln, umgeben von Leitplanken; Menschen bestätigen die Prüfung mit ihrer Unterschrift](/illustrations/de/team-guardrails.webp)

## Inhalt dieses Kapitels

- [Gemeinsame Anweisungen und Skills pflegen](/de/guide/team-enterprise/shared-instructions-maintenance/): Prüfung, Versionierung, Ausmusterung und Quartalskontrolle.
- [Leitplanken für Kosten und Nutzung](/de/guide/team-enterprise/cost-and-usage-guardrails/): Aufgabenbudgets, Abbruchbedingungen und Teamwochenberichte.

- Vom Pilotprojekt im kleinen Team zur organisationsweiten Einführung
- Sicherheit, Compliance und Erweiterungsrisiken (Plugin/MCP)
- Querverweise auf andere Kapitel dieses Handbuchs

## Für wen es sich eignet

| Rolle | Zuerst empfohlen |
|---|---|
| EM / Verantwortliche | [Bedrohungsmodell](/de/guide/team-enterprise/security/threat-model/) · [Akzeptable Nutzung](/de/guide/team-enterprise/governance/acceptable-use/) |
| Plattformengineering | [Teamregeln](/de/guide/customization/rules/team-rules/) · [Hooks](/de/skills/hooks/hooks-overview/) |
| Sicherheit | [Plugin- und MCP-Risiken](/de/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Prompt-Injection](/de/guide/team-enterprise/security/prompt-injection/) |

## Governance-Modell (Konzept)

```text
Richtlinien (organisationsseitig verwaltet, AUP)
    ↓
Standards (AGENTS.md, Liste freigegebener Erweiterungen)
    ↓
Ausführung (Regeln, Sandbox, Hooks, CI)
    ↓
Beobachtung (Audits, Kennzahlen, Rückblick)
```

## Kapitelnavigation (Einstieg)

| Thema | Seiten |
|---|---|
| Sicherheit | [Bedrohungsmodell](/de/guide/team-enterprise/security/threat-model/) · [Plugin/MCP-Risiken](/de/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Prompt-Injection](/de/guide/team-enterprise/security/prompt-injection/) |
| Governance | [Richtlinie zur akzeptablen Nutzung](/de/guide/team-enterprise/governance/acceptable-use/) |

Die Roadmap ergänzt Unterthemen wie adoption, administration und deployment-patterns. Siehe [chapter-outline](https://github.com/hopecyb/CodexHandbook/blob/main/docs/planning/chapter-outline.md) (Planungsdokument im Repository).

## Bezug zur individuellen Konfiguration

- Organisationsseitig verwaltete Ebene in [AGENTS.md-Priorität](/de/guide/customization/agents-md/scope-and-precedence/)
- [Strategie für Teamregeln](/de/guide/customization/rules/team-rules/)

## Häufige Fehler

- Nur Sitzplätze kaufen, ohne Schulung und Standards
- Persönlich gelockerte Sandbox als Organisationsstandard betrachten
- Alle Community-Plugins ohne Liste freigeben

## Abnahmecheckliste

- [ ] Schriftliche AUP oder gleichwertige Richtlinie vorhanden
- [ ] Freigabeverfahren für risikoreiche Erweiterungen vorhanden
- [ ] Ansprechpartner für Vorfälle festgelegt (Sicherheit/Plattform)

## Häufige Missverständnisse

### 1. Muss ich dieses Kapitel schon lesen, wenn ich allein arbeite?

Nicht unbedingt sofort im Detail.  
Du solltest aber wissen: Sobald Codex vom persönlichen Werkzeug zum Teamsystem wird, geht es um mehr als gute Prompts.

### 2. Warum ist hier ständig von Audits, Governance und Richtlinien die Rede?

Im Team besteht das größere Risiko darin, dass Grenzen bei langfristiger gemeinsamer Nutzung immer unklarer werden.

### 3. Was lese ich zuerst, wenn ich nur einen Überblick möchte?

Beginne mit:

- [Plugin- und MCP-Risiken](/de/guide/team-enterprise/security/plugin-and-mcp-risk/)
- [Richtlinie zur akzeptablen Nutzung](/de/guide/team-enterprise/governance/acceptable-use/)

Wenn dir vor allem der persönliche Einstieg wichtig ist, stelle das Kapitel zurück. Kehre zur Einführung im Team, Berechtigungsverwaltung oder Risikokontrolle zurück.
