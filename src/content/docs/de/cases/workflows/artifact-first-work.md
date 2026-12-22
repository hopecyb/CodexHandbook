---
title: Artefakt zuerst
description: Zuerst Form und Pfad des finalen Artefakts vereinbaren, dann Schritte ableiten — geeignet für Docs, Configs, Reports und ähnliche Liefergegenstände.
locale: de
source_locale: zh-CN
source_revision: 'db770b2'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; mitgelieferte lokale Beispieldaten."
  summary: "Feste Stichprobe mit 4 Einträgen; prüft Zusagen, Vorschläge, Verantwortliche und Fristen, bewertet keine freie Formulierung."
  evidence:
    - label: "Stichprobe, Abnahmekriterien und erneute Ausführung"
      href: /downloads/meeting-actions/README.md
assets:
  - path: /downloads/meeting-actions/meeting-actions-1.0.0.zip
    purpose: "Besprechungsaussagen, leere Aufgabentabelle, Musterlösung und Feldprüfung"
    license: CC0-1.0
    version: 1.0.0
---

**Artefakt zuerst** bedeutet: Form und Speicherort des Liefergegenstands klar machen, bevor Codex die Schritte ableitet. Geeignet für Markdown-Docs, OpenAPI, Migrationsskripte, Foliengliederungen und ähnliche klar umrissene Ausgaben; kombinierbar mit [Spezifikationsgetriebene Arbeit](/de/cases/workflows/specification-driven-work/).

## Schwerpunkte dieser Seite

- Wie man Artefaktstruktur statt Prozessdetails beschreibt
- Konsistenzprüfung bei Mehrdatei-Artefakten
- Ausrichtung an den Fähigkeiten unter [Dateien und Artefakte](/de/guide/files-and-artifacts/)

<span id="meeting-actions"></span>

## Aus Besprechungsnotizen nachverfolgbare Aufgaben machen

Die Tabelle, die nach der Besprechung verschickt wird, muss „ich bin verantwortlich“ von „man könnte die Person fragen“ unterscheiden. [Übungspaket Besprechungsaufgaben (ZIP) herunterladen](/downloads/meeting-actions/meeting-actions-1.0.0.zip), entpacken und Codex die 5 Sätze aus `starter/notes.md` geben. Die Tabelle nutzt drei feste Statuswerte aus den chinesischen Materialien: `已承诺` (zugesagt), `提议` (vorgeschlagen) und `待确认` (zu klären).

<figure class="workshop-illustration">
  <img src="/illustrations/en/meeting-actions.webp" srcset="/illustrations/en/meeting-actions-560.webp 560w, /illustrations/en/meeting-actions.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Ein leerer Stuhl am Besprechungstisch; darauf eine Aufgabenkarte, die jemand ausgefüllt hat, und ein Zettel, den noch niemand übernommen hat." loading="lazy" decoding="async">
  <figcaption>Erst festhalten, wer was gesagt hat, dann entscheiden: Zusage, Vorschlag oder noch zu klären.</figcaption>
</figure>

```text
Ordne die Besprechungsnotizen mit der Kopfzeile von starter/actions-template.csv als my-actions.csv, ohne das Original zu ändern. Gib je Eintrag Aufgabe, Status (exakt die drei Statuswerte aus README.md), Verantwortliche, Frist, Nummer und Wortlaut des Quellsatzes an und dann, wie nachgefasst wird. Ohne feste Person oder Zeit trage „未定“ ein; halte nicht die Person, die etwas vorgeschlagen hat, für die ausführende. Behalte Kopfzeilen, Statuswerte und wörtliche Zitate in vereinfachtem Chinesisch bei, ohne Schriftzeichen umzuwandeln. Feste Fristen als YYYY-MM-DD HH:MM.
```

**Zählen Sie bei der Abnahme nicht nur Zeilen.** In M02 übernimmt 方晴 den Text der Anmeldeseite und nennt eine Frist; in M05 sagt 周禾 die Prüfung der Roadmap zu, nennt aber kein Datum. Beide Zeilen sind Zusagen, doch nur die erste kann eine Frist haben. Prüfen Sie zwei weitere: M03 ist ein Vorschlag, und der in M04 erwähnte 林舟 hat nichts übernommen.

Lesen Sie die Ausgabe zuerst in eigenen Worten, vergleichen Sie sie dann mit `solution/actions.csv`, oder lassen Sie Codex im Übungsordner `python3 scripts/check.py my-actions.csv` ausführen, um vier Zitate und die wichtigsten Felder zu prüfen. Als Nächstes folgen die [Fragen zum Abnahmeurteil](/de/guide/quality/definition-of-done/#delivery-verdict).

## Minimal brauchbares Vorgehen

```text
Ziel-Artefakte:
- docs/api/auth.md (mit 3 Abschnitten: Überblick, Endpunkte, Fehlercodes)
- Stil konsistent mit @docs/api/users.md

Zuerst Inhaltsgliederung und Stichpunkte pro Abschnitt; noch keinen Volltext;
nach meiner Bestätigung generieren und interne Links selbst prüfen.
```

## Empfohlener Workflow

```text
Artefaktliste definieren (Pfad + Format + Beispielreferenz)
    → Gliederung oder Dateigerüste
    → Manuelle Bestätigung
    → Inhalt füllen + Querverlinkung
    → Überprüfen (Lint, Linkcheck, Vorschau)
```

Bei visuellen Artefakten Screenshots oder Vorschaubeschreibungen verlangen; siehe [Artefakte überprüfen](/de/guide/quality/verify-artifacts/).

## Häufige Fehler

- Artefaktpfad weicht von Repository-Konventionen ab (falsches Verzeichnis)
- Nur eine Datei erzeugen, Navigation und Index-Update vergessen
- Kein Abgleich mit dem Beispiel → Stilbruch
- Binäre Artefakte (pptx/docx) ohne Hinweis, wie man sie manuell öffnet und abnimmt

## Sicherheitsgrenzen

- Generierte Inhalte mit Drittanbieter-Copyright brauchen menschliche Compliance-Prüfung
- Produktions-Config-Pfade nicht überschreiben; zuerst in Branch oder unter `draft/` erzeugen

## Abnahme-Checkliste

- [ ] Alle deklarierten Dateien existieren und lassen sich öffnen
- [ ] Format stimmt mit dem Referenzbeispiel überein
- [ ] Links / Verzeichnisse / Frontmatter sind gültig
- [ ] Entspricht [Done definieren](/de/prompts/define-done/)
