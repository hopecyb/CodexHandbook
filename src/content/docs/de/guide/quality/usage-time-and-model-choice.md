---
title: Nutzung, Zeitaufwand und Modellwahl
description: Erfasse Abonnementkontingent, API-Kosten, Wartezeit und Nacharbeit getrennt und wähle Modelle anhand vergleichbarer Aufgaben, statt Verbrauch mit Qualität gleichzusetzen.
contentType: guide
audiences: [beginner, creator, developer, team]
level: intermediate
outputs: [csv]
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-09-18"
  summary: Offizielle Angaben zu Nutzung, API-Preisen und Reasoning-Abrechnung wurden geprüft; Vorlagen und Schätzungen sind didaktische Entwürfe, keine Messungen von Modellgeschwindigkeit, Kosten oder Einsparquoten.
  evidence:
    - label: Offizielle Codex-Nutzung und Preise
      href: https://learn.chatgpt.com/docs/pricing
    - label: Offizielle API-Preise
      href: https://developers.openai.com/api/docs/pricing
    - label: Erläuterungen zu Reasoning-Modellen
      href: https://developers.openai.com/api/docs/guides/reasoning
assets:
  - path: /downloads/usage-log/usage-log-1.0.0.zip
    purpose: Zwei Vorlagen für Laufkosten und Zeitaufwand sowie Kontingentaufnahmen mit Quellenhinweisen
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: 'b859055'
translation_status: draft
translated_at: 2026-11-30
---

Kläre zuerst, was du erfasst: das verbleibende Kontingent, die Kosten eines API-Aufrufs, die Wartezeit oder die menschliche Nacharbeit. Diese Größen haben unterschiedliche Einheiten und sind nicht austauschbar.

[Protokollvorlagen herunterladen](/downloads/usage-log/usage-log-1.0.0.zip) · [Ausfüllhinweise](/downloads/usage-log/README.md)

## Vier getrennte Aufstellungen führen

| Kennzahl | Erfassungsgrundlage | Häufige Fehlinterpretation |
|---|---|---|
| Abonnementkontingent | Aktuell angezeigtes Zeitfenster, verbleibender Anteil und Rücksetzzeitpunkt | Verbleibende Prozente direkt in Dollar oder eine feste Aufgabenzahl umrechnen |
| API-Kosten | Tatsächliche Nutzung, Modell und geltender Preis des Aufrufs; mit Rechnung abgleichen | Abonnementpreis statt API-Tarif verwenden oder Schätzungen als tatsächliche Abbuchung behandeln |
| Wartezeit | Beginn, Ende, Warteschlange und Wiederholungen derselben Aufgabe | Nur den letzten erfolgreichen Durchlauf erfassen und fehlgeschlagene Laufzeiten auslassen |
| Menschlicher Aufwand | Überprüfung und Nacharbeit getrennt messen | Die gesamte Modellwartezeit als eingesparte Arbeitszeit verbuchen |

Laut offizieller Preisbeschreibung beeinflussen Modell, Kontext, Reasoning, Werkzeuge und Cache den Aufgabenverbrauch; geschätzte Nachrichtenzahlen sind keine festen Obergrenzen. Maßgeblich ist das aktuelle Nutzungsdashboard; in CLI-Sitzungen zeigt `/status` den Status. Die Nutzung per API key wird nach API-Tarifen abgerechnet. [Offizielle Erläuterung](https://learn.chatgpt.com/docs/pricing)

Kontingentaufnahmen können andere Aufgaben und das Zurücksetzen des Zeitfensters einschließen. Aus „vorher und nachher 5 % weniger“ folgt weder ein fester Verbrauch von 5 % pro Aufgabe noch eine verlässliche Zusage über die verbleibende Aufgabenzahl.

## Vor API-Schätzungen die Abrechnungsgrundlage klären

Schlage den passenden Preis für Modell, Eingabe-/Cache-/Ausgabekategorie und Servicebedingungen nach und rechne anschließend mit der tatsächlichen Nutzung. Weitere kostenpflichtige Posten erfasst du getrennt. Diese Seite führt keine zusätzliche feste Modellpreisliste. [API-Preise](https://developers.openai.com/api/docs/pricing)

Reasoning-Token werden als Ausgabe-Token abgerechnet. Prüfe, ob das erfasste Feld den Reasoning-Anteil bereits enthält, damit du ihn nicht doppelt addierst. Prüfe auch, welche Reasoning-Stufen das jeweilige Modell unterstützt. [Erläuterungen zu Reasoning-Modellen](https://developers.openai.com/api/docs/guides/reasoning)

Lehrbeispiel: Bei 10.000 Eingabe- und 2.000 Ausgabe-Token ohne Cache oder weitere Kosten ergeben **erfundene** Tarife von 2 US-Dollar pro Million Eingabe-Token und 10 US-Dollar pro Million Ausgabe-Token eine Schätzung von 0,04 US-Dollar. Das zeigt nur die Einheitenumrechnung und entspricht weder einem Modellangebot noch einer echten Rechnung.

## Einstellungen mit denselben Aufgaben vergleichen

Wähle zunächst Aufgaben mit klaren Abnahmekriterien und erstelle mit den aktuell verfügbaren Einstellungen eine Basislinie. Halte Eingaben, Werkzeugberechtigungen, Projektanweisungen und Bewertung konstant. Ändere jeweils nur einen wesentlichen Faktor: Modell oder Reasoning-Einstellung.

Vergleiche Korrektheit, Grenzen, Belege und Nacharbeit einzeln, nicht nur die Antwortgeschwindigkeit. Erfüllt eine leichtere Einstellung die Abnahmekriterien nicht zuverlässig, kläre zuerst, ob Informationen fehlen, der Umfang unklar ist oder das Reasoning nicht ausreicht. Entscheide erst danach über eine höhere Einstellung. Sie ersetzt weder Quellenprüfung noch Tests.

Das ist eine Bewertungsempfehlung dieses Handbuchs, kein gemessener Sieg eines bestimmten Modells. Nutze die [drei Prompt-Vergleichssätze](/de/prompts/comparison-lab/) und [Beispiele zur Workflow-Bewertung](/de/guide/quality/workflow-evaluation/), um eigene Beobachtungen festzuhalten.

## Bedingungen der Stichprobe erfassen

Die [Lauftabelle](/downloads/usage-log/runs.csv) erfasst Eingabehash, tatsächliches Modelllabel, Client, Reasoning-Einstellung, Abrechnungsweg, Zeiten, Wiederholungen, Ergebnis und Kostenbelege. Die [Kontingentaufnahmen](/downloads/usage-log/allowance-snapshots.csv) halten Zeitfenster und Rücksetzzeitpunkt separat fest.

Behalte Fehlschläge und Abbrüche bei und erfasse menschliche Überprüfung und Nacharbeit getrennt. Lasse unbekannte Felder leer und erläutere sie; eine Null würde fälschlich keinen Verbrauch behaupten. Nutze Kontoaliase und veröffentliche keine Schlüssel, Kontodaten oder privaten Protokolle.

Die Downloadtabellen enthalten derzeit keine gemessenen Durchläufe. Ohne passende menschliche Basislinie berechnest du keine Einsparquote; ohne wiederholte Stichproben behauptest du keinen stabilen Geschwindigkeitsvorteil. Auch kürzere Modellwartezeit lohnt sich nicht unbedingt, wenn mehr Nacharbeit entsteht.

## Vorgehen bei nahenden Limits

Sichere zuerst Ergebnisse, offene Punkte und den Wiederaufnahmepunkt. Prüfe, ob die Aufgabe in wiederholten Versuchen feststeckt oder irrelevantes Material liest. Reduziere unwesentlichen Umfang entsprechend dem Ziel, behalte aber Qualitäts- und Sicherheitskriterien bei. Lasse wichtige Prüfungen nicht aus, nur um vor dem Kontingentende fertig zu werden.

Wenn weitere Läufe nötig sind, prüfe vor der Wahl dein aktuelles Kontingent und den Abrechnungsweg. Diese Seite schaltet weder automatisch auf API-Abrechnung um noch kauft sie Kontingent oder ändert Kontoeinstellungen. Teams können den [zweiwöchigen Pilotpfad](/de/guide/learning-paths/team/) nutzen, um Entscheidungsgründe und Rückfallbedingungen festzuhalten.

Aktuelle Modelle, Unterschiede zwischen Zugängen und Aufgabenempfehlungen findest du unter [Modellwahl: einen Einstieg nach Aufgabe finden](/de/guide/reference/model-selection/).

Für Teams geht es mit [Leitplanken für Kosten und Nutzung](/de/guide/team-enterprise/cost-and-usage-guardrails/) weiter: Verknüpfe Protokolle mit Aufgabenbudgets, Abbruchbedingungen und Wochenentscheidungen. Regelprobleme werden über die [Pflege gemeinsamer Anweisungen](/de/guide/team-enterprise/shared-instructions-maintenance/) geprüft.
