---
caseCategory: development
casePreparation: own-input
directoryOrder: 70
contentType: case
outputs: [markdown]
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Die aktuellen Codex-Use-Cases bei OpenAI Developers enthalten weiterhin „Review GitHub pull requests“ und betonen das Auffangen von Regressionen und potenziellen Problemen vor der menschlichen Prüfung. Das Beispiel auf dieser Seite verlangt nur eine strukturierte Diff-Prüfung mit P0/P1 und Dateipfaden und hängt nicht an einer bestimmten Oberfläche oder festen Befehlen."
  checkedAt: "2026-07-26"
title: Einen PR prüfen
description: Vor dem Merge eine strukturierte Diff-Prüfung mit Codex durchführen.
locale: de
source_locale: zh-CN
source_revision: '632adcb'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
---


## Metadaten

| Feld | Inhalt |
|---|---|
| Zielgruppe | Entwickler / Teams |
| Client | CLI / IDE / Cloud |
| Geschätzte Dauer | 20–40 Minuten |

## 1. Ziel und Kontext

**Ziel:** Vor dem Merge Scope-Creep, Sicherheitsrisiken und Testlücken finden.

**Erfolgskriterien:** Die Prüfausgabe ist auf konkrete Dateien/Zeilen zurückführbar; P0-Punkte sind behoben oder blockieren den Merge.

## 2. Empfohlener Prompt

```text
Ermittle zuerst den tatsächlichen Zielbranch des PR. Prüfe nur die committeten Änderungen vom gemeinsamen Vorfahren des Zielbranches und des aktuellen Branches bis HEAD. Lass lokale, nicht committete Änderungen außen vor und ändere keinen Code:
1. Geht der Umfang über das Issue hinaus?
2. Gibt es offensichtliche Sicherheitsrisiken (Secrets, Injection, Berechtigungen)?
3. Fehlen Tests oder Dokumentation?
Ausgabe als Checklist mit P0/P1 und Dateipfaden.
```

## 3. Team-Verstetigung

- Nach der Installation des [Review-Skills aus dem Handbuch](/de/skills/examples/review-skill/) ausdrücklich `$scoped-review` aufrufen und den tatsächlichen Zielbranch des PR nennen. Nur dann `main` angeben, wenn das auch der Zielbranch ist.
- CI-Integration siehe [Code-Review-Automatisierung](/de/guide/developer-platform/ci-cd/code-review-automation/)

## 4. Verwandt

- [Prüf-Vorlage](/de/prompts/templates/review/)
- [Prüfung vor dem Merge](/de/cases/workflows/review-before-merge/)
