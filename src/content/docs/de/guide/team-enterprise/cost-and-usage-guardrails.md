---
title: Leitplanken für Kosten und Nutzung
description: Trenne Abonnementnutzung und API-Rechnungen und vermeide mit Aufgabenbudgets, Abbruchbedingungen und Teamwochenberichten unbegrenzte Wiederholungen.
contentType: guide
audiences: [team]
level: intermediate
outputs: [markdown, csv]
sidebar:
  order: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Offizielle Abrechnungsquellen wurden geprüft und Budgetentscheidungen, Zusammenfassungen und Ausnahmezweige synthetischer Logs ausgeführt. Echte Konten und Rechnungen wurden nicht gelesen, Modelle nicht ausgeführt; die Abbruchbedingungen sind Teamregeln, keine harten Plattformlimits.
  environment: Darwin / arm64, Python 3.12.11, Standardbibliothek.
  evidence:
    - label: Tatsächliche Ausführung synthetischer Materialien und Prüfgrenzen
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
    - label: Offizielle Codex-Nutzungshinweise
      href: https://learn.chatgpt.com/docs/pricing
    - label: Getrennte Abrechnung von ChatGPT und API
      href: https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform
    - label: Offizielle API-Preise
      href: https://developers.openai.com/api/docs/pricing
locale: de
source_locale: zh-CN
source_revision: '98caa29'
translation_status: draft
translated_at: 2026-11-30
---

Verlustbegrenzung im Team heißt nicht „noch etwas billiger“, sondern vorab festzulegen: Nach welcher Zeit ohne Abnahme wird gestoppt, wie viel Nacharbeit ist erlaubt und wer darf weitere Läufe freigeben? Nach dieser Seite kannst du Aufgaben budgetieren und mit einem Wochenbericht einschließlich Fehlschlägen über Fortsetzen, Verkleinern oder Pausieren entscheiden.

Persönliche Protokollierung und Modellvergleiche erläutert [Nutzung, Zeitaufwand und Modellwahl](/de/guide/quality/usage-time-and-model-choice/). Verwende weiter die [Nutzungsprotokollvorlagen](/downloads/usage-log/README.md); den Pilotplan findest du im [zweiwöchigen Teampfad](/de/guide/learning-paths/team/). Diese Seite ergänzt nur die Teamentscheidungsebene, keine Modellrangliste oder Preistabelle.

![Eine Aufgabenablage bewegt sich auf Schienen; neben einer Sanduhr schließt ein Tor an der Budgetgrenze, unfertige Materialien bleiben in einer Aufbewahrungsbox](/illustrations/de/c-task-budget-stop.webp)

## Zuerst klären, wo Kosten und Nutzung erfasst werden

Die folgenden Produktangaben wurden am **2026-11-30** geprüft. Preise, Kontingente, Kontoberechtigungen und verfügbare Zugänge ändern sich; maßgeblich ist die Kontoseite.

| Abrechnungsweg | Was zu bestätigen ist | Unzulässige Schlussfolgerung |
|---|---|---|
| Im Abonnement enthaltene Codex-Nutzung | Nutzungsfenster, Restkontingent und Rücksetzzeitpunkt des aktuellen Kontos | Aus Nachrichtenzahlen feste Aufgabenzahlen zusagen oder Restprozente direkt in API-Beträge umrechnen |
| Zusätzliche Credits oder Arbeitsbereichsabrechnung | Für den aktuellen Tarif geltende Regeln und geprüfte Aufzeichnungen | Sämtlichen Codex-Verbrauch als dieselbe Abonnementquote behandeln |
| API-key-Nutzung | API-Organisation, tatsächliches Modell und Funktionen, Nutzungsdetails und Rechnung | Abonnementpreis statt API-Tarif verwenden oder Schätzung mit tatsächlicher Abbuchung gleichsetzen |
| Unbekannter Weg | Von einer zum Kontozugriff berechtigten Person bestätigen lassen | Leerstellen mit null füllen oder eigenmächtig den Weg wechseln und weiterlaufen lassen |

Laut offiziellen Hinweisen zeigt das Nutzungsdashboard aktuelle Grenzen und Rücksetzzeitpunkte; API-key-Nutzung wird nach API-Tarifen abgerechnet. Diese Seite nennt weder feste Kontingente noch Kaufempfehlungen. [Codex-Nutzungshinweise](https://learn.chatgpt.com/docs/pricing)

ChatGPT und die API-Plattform haben getrennte Abrechnungssysteme. Credits einer verknüpften API-Organisation sind ebenfalls nicht gleich dem Creditguthaben in ChatGPT. API-Kosten hängen von Modell, Tokenverbrauch und gegebenenfalls Werkzeugen, Speicher oder weiteren Posten ab. Prüfe aktuelle Preise und Rechnung und setze nicht voraus, dass das Abonnement API-Ausgaben deckt. [Offizielle Abrechnungshinweise](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform), [API-Preise](https://developers.openai.com/api/docs/pricing)

Fordere Ausführende nicht zur Weitergabe von Konten oder Zugangsdaten auf. Wochenberichte verwenden Kontoaliase und bereinigte Belegverweise; Berechtigte prüfen die Originalaufzeichnungen. Bei unvollständiger Anzeige vermerke „Maßgeblich ist die Kontoseite“.

## Minimales Budget: vor jedem erneuten Lauf prüfen

Schreibe das Budget in die Aufgabenbeschreibung. Es ist eine Teamvereinbarung, kein automatisch durch den Prompt erzwungenes Plattformlimit. Bei langen Läufen müssen Ausführende den Fortschritt prüfen und Verantwortliche den tatsächlichen Stopp bestätigen.

```text
Ziel: Ein überprüfbares Ergebnis liefern; Budgetknappheit senkt die Abnahmekriterien nicht.
Erlaubter Umfang: <Eingaben, änderbare Dateien, erlaubte Aktionen>.
Budget: kumulierte Modellwartezeit <Sekunden>; menschliche Nacharbeit <Minuten>; höchstens <Anzahl> Wiederholungsläufe nach dem ersten Lauf.
Nach jedem Lauf Ergebnisse, Fehlerursachen, tatsächlichen Zeitaufwand und Restbudget sichern.
Bei Erreichen einer Budgetgrenze oder unbekanntem Abrechnungsweg keine weiteren Läufe starten; aktuellen Stand und Wiederaufnahmepunkt übergeben.
Nach bestandener Abnahme beenden; Fortsetzung erfordert Bestätigung von Grund, neuen Grenzen und Budget durch die verantwortliche Person. Nichts eigenmächtig kaufen oder den Abrechnungsweg wechseln.
```

Erfasse Wartezeit, menschliche Überprüfung und Nacharbeit getrennt. Falls eine Lieferfrist wichtig ist, definiere zusätzlich eine Frist nach verstrichener Echtzeit vom Start bis zur Übergabe. Wartezeit und menschliche Arbeit können sich überschneiden und ergeben addiert nicht einfach die Gesamtarbeitszeit. Auch parallele Aufgabenzeiten sind addiert nicht gleich der tatsächlich verstrichenen Zeit.

## Vollständiges Beispiel: drei Aufgaben ohne endlose „fast fertig“-Versuche

Die Materialien teilen sich mit der [Pflege gemeinsamer Regeln](/de/guide/team-enterprise/shared-instructions-maintenance/) das Verzeichnis `examples/complete-workflows/team/shared-instructions/`. Lies `brief.md`, `starter/budgets.json` und `starter/runs.csv` und erstelle mit `prompts/03-budget-review.md` deinen Wochenbericht. Alle Laufzeilen wurden manuell synthetisch erstellt; sie messen keine Codex-Laufzeiten.

Das synthetische Budget umfasst **900 Sekunden** kumulierte Wartezeit, **10 Minuten** Nacharbeit und höchstens **1 Wiederholungslauf** nach dem ersten Lauf. Diese Zahlen sind Übungsparameter, keine Produktpreise, Kontingente oder allgemeinen Empfehlungen. Bei Erreichen der Zeit- oder Nacharbeitsgrenze wird gestoppt; sind Wiederholungen ausgeschöpft, beginnt kein weiterer Lauf.

| Aufgabe | Beobachtung | Entscheidung |
|---|---|---|
| T01 | Zwei fehlgeschlagene Läufe, insgesamt 900 Sekunden Wartezeit, 1 Wiederholung | Keine weiteren Läufe; zuerst Ursache prüfen, keinen dritten Lauf starten |
| T02 | Ein akzeptierter Lauf, 240 Sekunden Wartezeit, keine Nacharbeit | Nach Abnahme beenden, nicht wegen Restbudget weiter verfeinern |
| T03 | Ein pausierter Lauf, Abrechnungsweg unknown | Keine weiteren Läufe; Verantwortliche klären zuerst den Weg, nicht als null Kosten erfassen |

Die vier Einträge ergeben 1.320 Sekunden Wartezeit, 8 Minuten menschliche Überprüfung und 9 Minuten Nacharbeit. Kontosnapshots, API-Rechnungen und menschliche Basislinie fehlen. Deshalb gibt es keine Aussagen zu Beträgen, Restkontingenten, Einsparquoten oder Modelleffizienz.

Führe im Materialverzeichnis aus:

```sh
python3 validation/check.py
# PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# Zusätzliche Ausgabe SELF-TEST: PASS (15 cases)
```

Das Skript prüft Summen, Stoppentscheidungen sowie Zweige für unbekannte oder ungültige Zahlen im festen Protokoll. Es überwacht keine laufenden Aufgaben und unterbricht Codex nicht aktiv. `solution/weekly-report.md` ist ein Referenzentwurf, dessen Erläuterungen weiterhin menschlich geprüft werden müssen. Wenn du eigene Budgets änderst, passe Prüfung und Erwartungswerte entsprechend an. Ein bestandener fester Beispieldatensatz beweist keine beliebigen Unternehmensregeln.

## Abbruchbedingungen brauchen eine Übergabeverantwortung

| Bedingung | Was Ausführende sichern | Was Verantwortliche vor Wiederaufnahme bestätigen |
|---|---|---|
| Zeit- oder Nacharbeitsbudget erreicht oder Wiederholungen ausgeschöpft | Eingabeversion, aktuelle Artefakte, Fehlerausgaben und kumulierte Werte | Fehlen Informationen, passt der Umfang oder die Methode nicht; Aufgabe verkleinern oder manuell erledigen? |
| Derselbe Fehler wiederholt sich ohne neue Belege | Minimalreproduktion und Vorher-nachher-Differenz | Blockade zuerst beheben, nicht denselben Prompt unverändert erneut senden |
| Abrechnungsweg, Kontingent oder Kostenbelege unklar | Bereinigte Logs und unbekannte Punkte | Berechtigte bestätigen Kontoinformationen und genehmigen neues Budget |
| Auffälligkeiten bei Berechtigungen, Datengrenzen oder externen Aktionen | Aktive Aufgaben, Warteschlangen und bereits entstandene Auswirkungen | Nach bestehendem [Rollback-Plan für Störungen](/de/guide/learning-paths/team/) vorgehen, nicht durch gelockerte Regeln Zeit sparen |

Nach dem Stopp weiterer Anfragen musst du auch prüfen, ob Prozesse, Cloud-Aufgaben und Warteschlangen noch laufen. Gesicherte Ergebnisse machen externe Auswirkungen nicht rückgängig. Diese synthetische Übung belegt weder reale Prozessstopps noch eine Kostendeckelung.

## Logs auswerten: zuerst Fehlschläge, dann Gesamtwerte

Behalte die Struktur von `usage-log/runs.csv` mit einer Zeile pro Lauf bei, gruppiere dieselbe Aufgabe über `task_id` und verknüpfe Wiederholungen über `retry_of`. Mache nicht jeden Fehlschlag zu einer neuen unabhängigen Erfolgsaufgabe. `starter/runs.csv` ist eine verkürzte Übungstabelle und ersetzt nicht die vollständige Vorlage.

Filtere im Wochenrückblick zuerst Fehlschläge, Abbrüche, Wiederholungen und unbekannte Abrechnungswege. Beurteile danach anhand von Eingabeversion, Schwierigkeit, Modelllabel und Regelversion die Vergleichbarkeit. Betrachte API-Beträge getrennt nach Währung und Abrechnungsbedingungen; geprüfte, geschätzte und unbekannte Werte ergeben keinen gemeinsamen Gesamtbetrag. Bei Abonnementsnapshots sind Rücksetzungen und parallele Aufgaben einzubeziehen. Die Differenz zweier Snapshots lässt sich nicht direkt einer einzelnen Aufgabe zuschreiben.

**Schlechtes Beispiel:** „Diese Woche drei Erfolge, etwas weniger Kontingent, geringe Kosten; Fehlschläge wiederholen wir bis zum Erfolg.“ Damit fehlen die Zahl aller Fehlversuche, Abrechnungsbelege und Stoppgrenzen.

**Besser:** „Diese Woche drei Aufgaben und vier Läufe: einer akzeptiert, zwei fehlgeschlagen, einer pausiert. T01 wurde an der Grenze gestoppt, bei T03 ist der Abrechnungsweg offen. Ohne Kostenbelege melden wir keine Beträge. Nächste Woche ergänzen wir nur die Fehlerreproduktion und erweitern weder Berechtigungen noch Stichprobenumfang.“

## Teamwochenbericht und Wiederaufnahmeentscheidung

```markdown
# Nutzungswochenbericht · <Zeitraum und Zeitzone>
- Verantwortliche, Aufgabenumfang und Eingabe-/Regelversion:
- Aufgaben / Läufe / Wiederholungen / akzeptiert / fehlgeschlagen / abgebrochen:
- Abnahmekriterien und nicht vergleichbare Stichproben:
- Wartesekunden / Minuten menschlicher Überprüfung / Minuten Nacharbeit:
- Abonnementfenster, Rücksetzungen, parallele Aufgaben und Snapshotbelege:
- Geprüfte API-Beträge und Währung / Schätzannahmen / Unbekanntes:
- Ausgelöste Stoppbedingungen, aktuelle Artefakte, bestätigter Stopp aktiver Aufgaben:
- Ursachenkategorien, offene Punkte und Wiederaufnahmepunkt:
- Nächste Woche fortsetzen/verkleinern/pausieren, einzelne Anpassung, Verantwortliche und Rückblickdatum:
- Nicht getestete Punkte und Lücken der menschlichen Basislinie:
```

Wiederaufnahme heißt nicht einfach Budgeterhöhung. Verantwortliche lesen zuerst die Fehlerbelege und entscheiden zwischen Informationen ergänzen, Regeln korrigieren, Aufgaben aufteilen oder manuell abschließen. Danach legen sie neues Budget, Prüfperson und Stoppunkt fest. Liegt das Problem nachweislich in gemeinsamen Anweisungen, ändere sie nach dem [Pflegeverfahren für gemeinsame Anweisungen](/de/guide/team-enterprise/shared-instructions-maintenance/), statt für jede Aufgabe spontan eine Ausnahme hinzuzufügen.
