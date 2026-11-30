---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE"
  basis: "Gegen die im Handbuch bereits geprüften Kapitel zu Freigabe, Sandbox/Netzwerk, Ergebnisprüfung und Rückgängig/Wiederherstellen abgeglichen; diese Seite erklärt nur Sicherheitsvoraussetzungen und risikoarme Praxis vor der ersten Nutzung und hängt nicht von konkreten Produkt-UI-Details ab."
  checkedAt: "2026-07-26"
title: Sicherheits-Checkliste für Anfänger
description: "Sicherheitsprüfungen, die du vor der ersten Nutzung sehen solltest."
locale: de
source_locale: zh-CN
source_revision: '86dc9e7'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
sidebar:
  order: 120
---

Vor der ersten Nutzung kannst du dich fragen: „Wenn es falsch liegt — zahle ich einen zu hohen Preis?“

Diese Liste soll das Risiko der ersten Nutzung drücken.

Vor dem Start abhaken:

- [ ] Ich nutze ein wegwerfbares Übungsverzeichnis — kein Produktions-Repo
- [ ] Im Verzeichnis liegen keine echten Secrets, Passwörter, Kundendaten
- [ ] Ich habe das Arbeitsverzeichnis und die zur Bearbeitung freigegebenen Dateien geprüft. Ich verlasse mich nicht auf eine Rückfrage, um Fehler zu verhindern.
- [ ] Ich genehmige keine Befehle oder Netz-Anfragen, die ich nicht verstehe
- [ ] Ich prüfe den Diff, bevor ich das Ergebnis annehme
- [ ] Ich weiß, wie man [rückgängig macht](/de/guide/getting-started/undo-and-recover/)

Konzeptergänzung: [Berechtigungen und Freigaben](/de/guide/foundations/permissions-and-approvals/) · [Sandbox und Netzwerk](/de/guide/foundations/sandbox-and-network/).

## Häufige Missverständnisse

### 1. Die Sicherheitsliste ist nur für besonders Vorsichtige

Sie ist für den ersten Einstieg — weil man beim ersten Mal leicht überschätzt, wie viel man bereits versteht.

### 2. Keine gefährlichen Befehle klicken = schon sicher genug

Häufigere Erstprobleme:

- Falsches Projekt
- Sensible Dateien mitgenommen
- Diff nicht geprüft
- Kein Plan zum Rückgängigmachen

### 3. Beim Nutzen lernen — diese Punkte vorher egal

Beim Nutzen lernen ist ok — diese Punkte vor dem Start einmal durchzugehen ist stabiler.

Erste Codex-Nutzung: Fehlerkosten zuerst niedrig halten — danach wird alles leichter.
