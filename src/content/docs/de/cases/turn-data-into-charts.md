---
caseCategory: office
directoryOrder: 70
title: Monatsdaten als Diagramm und Fazit in einem Satz
description: Diese Seite zeigt, wie du trotz korrekter Zahlen irreführende Diagramme und Schlussfolgerungen vermeidest.
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 35
outputs: [markdown, csv, svg]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Die Referenzimplementierung mit Standardbibliothek, die unabhängige Prüfung und gezielt entworfene Fehlerfälle wurden ausgeführt; Lesertests, eine zweite menschliche Prüfung und eine visuelle Abnahme im Browser stehen aus.
  environment: Darwin arm64 / Python 3.12.11; offline mit Standardbibliothek, unabhängig von einem bestimmten Codex-Client.
  evidence:
    - label: Ausführungsübersicht auf dieser Seite und Protokolle im Material
      href: /cases/turn-data-into-charts/#verification
assets:
  - path: /downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip
    purpose: Synthetische Monatsdaten, Referenzdiagramme, unabhängiges Prüfskript und Fehlerbeispiele
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: '5fac425'
translation_status: draft
translated_at: 2026-11-30
---

Diese Seite zeigt, wie du trotz korrekter Zahlen irreführende Diagramme und Schlussfolgerungen vermeidest. Danach kannst du synthetische Daten für sechs Monate in ein Diagramm und ein überprüfbares Fazit in einem Satz umsetzen, ohne Aufrufe mit Personen zu verwechseln oder gemeinsame Veränderungen als Ursache darzustellen.

Du musst Codex lokale Materialien bereitstellen können. Zum Lesen und manuellen Prüfen sind keine Programmierkenntnisse erforderlich; die Referenzskripte im Paket benötigen Python 3.10+. Die Zeitangabe ist eine redaktionelle Schätzung und wurde nicht mit Lesenden gemessen.

![Sechs Säulen beginnen an derselben Nulllinie; eine Lupe gleicht jede Säulenhöhe mit den Rohdaten ab](/illustrations/de/b-chart-zero-baseline.webp)

## Zuerst das minimale Ergebnis ansehen

Die Eingabe umfasst sechs vollständige Kalendermonate mit 1200, 1500, 1350, 1800, 1650 und 2100 Aufrufen. Das minimale Fazit lautet:

> Im Juni 2026 gab es insgesamt 2100 Aufrufe, 900 mehr als im Januar (75 %); die Zahl stieg im Zeitraum nicht jeden Monat.

Das ist weder die Summe über sechs Monate noch eine Aussage zur Leistung einzelner Beiträge. Laut Datenwörterbuch können die monatlichen Aufrufe auch von früher veröffentlichten Inhalten stammen. Die Gesamtzahl geteilt durch die im jeweiligen Monat veröffentlichten Beiträge eignet sich daher nicht zur Bewertung der Qualität einzelner Beiträge.

## Materialien und Ergebnisse

Materialverzeichnis im Repository: `examples/complete-workflows/creator/turn-data-into-charts/`. Öffne dieses Verzeichnis und lies `README.md` und `brief.md`. Die Materialien stehen unter CC0 1.0 und enthalten ausschließlich synthetische Daten; [vollständiges Übungspaket v1.0.0 herunterladen (ZIP)](/downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip) oder nur die [README ansehen](/downloads/turn-data-into-charts/README.md).

| Verzeichnis oder Datei | Zweck |
|---|---|
| `input/monthly.csv`, `input/data-dictionary.md` | Originaltabelle für sechs Monate, Berechnungsgrundlagen und Diagrammvorgaben |
| `prompts/01-inspect.md` bis `03-verify.md` | Drei Aufgaben: Materialien lesen, Ergebnisse erstellen, unabhängig prüfen |
| `solution/` | Generator mit Standardbibliothek, Referenzdiagramm, Daten-CSV und Berichtsseite |
| `validation/` | Unabhängige Prüfung, Fehlertests, Eingabehashes, manuelle Checkliste und Ausführungsprotokoll |

Die Ergebnisse sind `my-output/chart.svg`, `chart-data.csv` und `report.md`. SVG ist ein Vektorformat, das sich offline im Browser öffnen lässt; dieses Beispiel installiert keine Diagrammbibliothek und greift nicht auf das Netzwerk zu. Monate und Werte im Diagramm sind exakt erzeugte Übungsergebnisse, keine konzeptionelle Illustration.

## 1. Diagramm wählen, dann Achsen festlegen

Monatssummen einer einzelnen Datenreihe lassen sich mit Säulen vergleichen; ein Liniendiagramm kann ebenfalls den zeitlichen Verlauf zeigen. Für diese Übung verwenden wir einheitlich Säulen, damit sich jede einzeln abgleichen lässt. Monate sind keine Anteile eines Ganzen, daher eignet sich kein Kreisdiagramm. Beitragszahlen und Aufrufe haben unterschiedliche Einheiten: Stelle sie weder auf derselben vertikalen Achse dar noch verstärke einen vermeintlichen Zusammenhang durch zwei Achsen.

Die vertikale Achse reicht von 0 bis 2400 Aufrufen in Schritten von 600; die horizontale Achse zeigt Januar bis Juni in dieser Reihenfolge. Über jeder Säule steht der Originalwert; der Titel nennt Zeitraum und Bezugsgröße. Diese Obergrenze passt zum aktuellen Beispiel. Bei anderen Daten musst du erneut prüfen, ob Werte über die Zeichenfläche hinausragen.

Gib Codex diese minimale Aufgabe:

```text
Lies brief.md, input/monthly.csv und input/data-dictionary.md, ohne solution anzusehen.
Liste zuerst Monate, Einheiten sowie Prüfungen auf fehlende und doppelte Einträge auf und begründe die Wahl eines Säulendiagramms.
Schreibe in das neu angelegte my-output/: chart.svg, chart-data.csv, report.md.
Die vertikale Achse beginnt bei 0, endet bei 2400 und hat Schritte von 600; beschrifte jede Säule mit dem Originalwert.
Formuliere nur ein durch die Daten belegtes Fazit in einem Satz mit Quelle und Bezugsgrundlage, ohne Wachstumsursachen zu nennen.
Ändere weder input noch solution oder validation; melde zuerst etwaige Widersprüche.
```

Für den vollständigen Ablauf verwendest du die drei Prompts in `prompts/`. Lass zuerst bestätigen, dass sechs Datenzeilen gelesen wurden, und erstelle danach das Diagramm. Gib nicht zuerst ein Fazit vor, für das anschließend „Beweise“ gesucht werden sollen.

## 2. Diagramm, Tabelle und Fazit unabhängig prüfen

Führe im Materialverzeichnis aus:

```sh
python3 validation/check.py --output my-output
```

Der Prüfer importiert keine Generatorfunktion. Er liest die Originaltabelle unabhängig ein, prüft die CSV, analysiert Säulenhöhen und Basislinie im SVG und gleicht die wesentlichen Zahlen im Fazit ab. Er ist auf das feste Format dieser Übung zugeschnitten und kein allgemeines Prüfwerkzeug für beliebige SVG-Diagramme.

Rechne zusätzlich manuell nach: 2100 − 1200 = 900; 900 ÷ 1200 = 75 %. Im März sind es 150 weniger als im Februar, im Mai 150 weniger als im April. „Kontinuierliches Wachstum“ trifft daher nicht zu. Aufrufe entsprechen nicht der Zahl unterschiedlicher Personen, und die Daten erklären keine Ursachen der Veränderungen.

## 3. Fehlerbeispiel und Korrektur

**Entworfenes Gegenbeispiel, kein tatsächliches Modellprotokoll**: „Beginne die Säulen bei 600, damit das Wachstum deutlicher wird; schreibe im Fazit, dass die Zahlen jeden Monat weiter steigen und damit eine höhere Inhaltsqualität belegen.“

Korrektur: „Setze die Säulenbasis wieder auf 0 und behalte alle Monate bei; vergleiche nur den ersten und letzten Monat, benenne die zwischenzeitlichen Rückgänge und erkläre keine Ursachen.“ Im Negativtest wurde die Säulenhöhe in einer temporären Kopie um die Länge für 600 Aufrufe verringert und bestätigt, dass der Prüfer dies ablehnt. Details stehen in `validation/failure.md`.

## 4. Fehlerbehebung und Abschlusscheckliste

| Symptom | Wiederherstellung |
|---|---|
| Eingabe nicht gefunden | Im Materialverzeichnis prüfen, ob die Dateien vorhanden sind; das Modell darf keine Daten für sechs Monate erfinden |
| Chinesische Zeichen unlesbar oder Diagramm abgeschnitten | SVG im Browser öffnen und lokale Schriftarten sowie Beschriftungspositionen prüfen; nur die erzeugte Kopie korrigieren |
| Gleiche Zahlen, aber irreführendes Diagramm | Nulllinie, Säulenhöhen, Skalierung und Beschriftungen gemeinsam prüfen und das Diagramm neu erzeugen |
| Prüfung fehlgeschlagen | my-output anhand der Fehler korrigieren, nicht die Originaltabelle oder den Prüfer ändern |

- [ ] Alle sechs Monate sind vorhanden; die Diagramm-CSV stimmt in jedem Eintrag mit der Originaltabelle überein.
- [ ] Die Säulen beginnen bei null, die Einheit sind Aufrufe, und das Diagramm ist im Browser lesbar.
- [ ] Das Fazit nennt den Vergleichszeitraum und behauptet weder kontinuierliches Wachstum noch eine Zahl unterschiedlicher Personen oder Ursachen.
- [ ] Ausführungsprotokoll und menschliche Prüfung werden getrennt aufbewahrt; der Hash der Originaleingabe bleibt unverändert.

Bewahre bei einer Neuerstellung das alte `my-output/` zum Vergleich auf und erzeuge die Ergebnisse in einem neuen Verzeichnis, ohne die Originaltabelle zu überschreiben. Lies danach das [Beispiel zum Verkaufswochenbericht](/de/cases/analyze-a-spreadsheet/), um Bereinigung und Zusammenfassung zu verstehen; diese Seite konzentriert sich auf Diagramme und wiederholt nicht die Bereinigung von Transaktionsdaten.

<a id="verification"></a>

## Ausführungsprotokoll und Geltungsbereich

Am 2026-11-30 führte der Autor unter Darwin arm64 / Python 3.12.11 die Referenzimplementierung, `python3 validation/check.py` und `python3 validation/test_failures.py` aus; alle endeten mit Exit-Code 0. Ausgabe der unabhängigen Prüfung:

```text
CHECK PASS: 6 bars; zero baseline; 900 / 1200 = 75%
```

Die Prüf- oder Ausführungsunterbefehle für Fehlerfälle endeten erwartungsgemäß mit Exit-Code 1; das Testskript bestätigte die Ablehnung und endete mit 0. Vollständige Befehle, unveränderte Ausgaben und Exit-Codes stehen in `validation/record.md` im Material. Die SHA-256-Hashes der Eingaben stehen in `validation/input-manifest.json`.

Ein Website-Build, Aufgaben in einem echten Client und Zeitmessungen mit Lesenden wurden nicht durchgeführt; die visuelle Prüfung des Diagramms, die Bewertung der Formulierungen und die Abnahme der Illustration stehen aus. Erfolgreiche Skriptprüfungen decken nur die festen Materialien und die vereinbarte Struktur dieser Übung ab.
