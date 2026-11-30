---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Diese Seite dient als Beispielübersicht. Die aufgeführten Beispiele für Schreiben, Review, Recherche und Automatisierung sind gängige Workflow-Typen, die Codex/Skills derzeit unterstützen können."
  checkedAt: "2026-07-26"
title: Skill-Beispiele
description: Beispiele für Schreiben, Review, Recherche, Automatisierung, Upgrade-Pläne, Release Notes, Sicherheitschecks und Übersetzungsabgleich.
locale: de
source_locale: zh-CN
source_revision: 'f706ad4'
translation_status: draft
translated_at: 2026-11-30
---

Prüfe zuerst den Stand der Materialien und wähle dann ein Beispiel. Vollständige Pakete enthalten Eingaben, Referenzen und Prüfskripte; bei Gerüsten musst du Ressourcen und tatsächliche Prüfungen ergänzen. Sie sind nicht unmittelbar als überprüfte Workflows zu verstehen.

| Beispiel | Materialstand | Bereits geprüfter Umfang |
|---|---|---|
| [Schreib-Skill](/de/skills/examples/writing-skill/) | Vollständiges Downloadpaket source-backed-writer | Acht strukturelle Regressionstests bestanden; Fakten und Stil vom Autor selbst geprüft, Modellqualität nicht getestet |
| [Review-Skill](/de/skills/examples/review-skill/) | Vollständiges Downloadpaket scoped-review | Sieben Regressionstests zum Diff-Umfang bestanden; Modellrouting und Erkennungsrate nicht getestet |
| [Recherche-Skill](/de/skills/examples/research-skill/) | Vollständiges Downloadpaket evidence-research | Acht Regressionstests zur Quellen- und Belegstruktur bestanden; Recherchequalität des Modells nicht getestet |
| [Automatisierungs-Skill](/de/skills/examples/automation-skill/) | Vollständiges Downloadpaket quiet-link-monitor | Acht Zustandstests bestanden; echte Zeitplanung und Zustellung nicht getestet |
| [Upgrade-Plan für Abhängigkeiten](/de/skills/examples/dependency-upgrade-planner/) | Quellmaterialpaket dependency-upgrade-planner | Acht Regressionstests für schreibgeschützte Planung bestanden; tatsächliche Installation und Kompatibilität nicht getestet |
| [Release-Notes-Entwurf](/de/skills/examples/release-notes-drafter/) | Quellmaterialpaket release-notes-drafter | Acht Regressionstests zu Gruppierung und Grenzen bestanden; Textfakten und echte Veröffentlichung nicht getestet |
| [Leichter Sicherheitscheck](/de/skills/examples/security-review-lite/) | Quellmaterialpaket security-review-lite | Acht Regressionstests für statische Regeln bestanden; kein vollständiges Sicherheitsaudit, Erkennungsrate nicht getestet |
| [Bericht über Übersetzungsdrift](/de/skills/examples/doc-translation-sync/) | Quellmaterialpaket doc-translation-sync | Acht Regressionstests für strukturelle Drift bestanden; semantische Übersetzungsqualität nicht getestet |

Verwandte Seite: [Den ersten Skill erstellen](/de/skills/create-your-first-skill/).

Erfasse mit der [Methode zur Workflow-Evaluierung](/de/guide/quality/workflow-evaluation/) Auslösung, Grenzen, Format, Qualität und Zeitaufwand getrennt; bestandene Beispielskripte entsprechen nicht der Gesamterfolgsquote des Modells.
