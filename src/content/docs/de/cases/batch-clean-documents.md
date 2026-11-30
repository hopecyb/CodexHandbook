---
caseCategory: office
directoryOrder: 80
title: Ungeordnete Dokumente stapelweise aufbereiten – erst Vorschau, dann ausführen
description: Diese Seite zeigt, wie du Dokumente mit uneinheitlichen Namen, Formaten und Feldern aufbereitest, ohne die Originale zu verlieren.
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 40
outputs: [markdown, csv]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Referenzimplementierung mit Standardbibliothek, unabhängige Prüfung und entworfene Fehlerfälle wurden ausgeführt; keine Tests mit Lesenden, keine zweite menschliche Prüfung und keine visuelle Abnahme im Browser.
  environment: Darwin arm64 / Python 3.12.11; offline mit Standardbibliothek, ohne Bindung an einen bestimmten Codex-Client.
  evidence:
    - label: Ausführungsübersicht dieser Seite und Protokoll in den Materialien
      href: /cases/batch-clean-documents/#verification
assets:
  - path: /downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip
    purpose: Synthetische ungeordnete Dokumente, Vorschau- und Rücknahmeskripte, Referenzergebnisse und Fehlerbeispiele
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: '03b75ef'
translation_status: draft
translated_at: 2026-11-30
---

Diese Seite zeigt, wie du Dokumente mit uneinheitlichen Namen, Formaten und Feldern aufbereitest, ohne die Originale zu verlieren. Danach kannst du zunächst eine Vorschau prüfen, dann drei synthetische Textdokumente als standardisierte Kopien und Feldtabelle ausgeben und die erzeugten Ergebnisse wieder entfernen.

Du musst Codex lokale Materialien bereitstellen können. Lesen und manuelles Prüfen erfordern keine Programmierkenntnisse; für die mitgelieferten Referenzskripte brauchst du Python 3.10+. Die Zeitangabe ist redaktionell geschätzt und wurde nicht mit Lesenden gemessen.

![Ungeordnete Dokumente passieren zuerst eine Vorschaukontrolle; anschließend entstehen geordnete Kopien, während die Originale auf einer eigenen Ablage bleiben](/illustrations/de/b-document-preview-gate.webp)

## Unterschied zur Übung „Dateien ordnen“

[Dateien ordnen: Was tun bei gleichen Namen?](/de/guide/context/file-and-folder-context/#organize-files) übt Verzeichniskontext und Namenskonflikte. Hier verschiebst du nicht erneut viele Dateien, sondern vereinheitlichst Feldaliasnamen, Datumsformate und Textstruktur **innerhalb der Dateien**. Zusätzlich erzeugst du eine Feldtabelle mit nachvollziehbaren Quellen.

Der Umfang beschränkt sich auf drei UTF-8-Textdateien, nicht auf Word-Formatvorlagen, PDF-Layout oder Texterkennung aus Scans. Einheitliche Dateinamen sind nur ein Teil der Ergebnisse; die ursprünglichen txt-Dateien bleiben immer erhalten.

## Kleinstes Beispiel und Materialien

Aus `日期：2026/06/03` und `主题：选题会` in `零散记录 甲.txt` entsteht `documents/2026-06-03_DOC-01.md`; die Feldtabelle enthält `DOC-01,2026-06-03,选题会,角色甲`. Beim Text werden nur äußere Leerzeichen entfernt; „Zwei Entwürfe bestätigen“ wird nicht sprachlich überarbeitet.

Materialverzeichnis im Repository: `examples/complete-workflows/creator/batch-clean-documents/`. Alle Personenangaben sind synthetische Rollen; die Materialien stehen unter CC0 1.0. [Vollständiges Übungspaket v1.0.0 herunterladen (ZIP)](/downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip) oder nur die [README ansehen](/downloads/batch-clean-documents/README.md).

| Material | Inhalt |
|---|---|
| `brief.md`, `input/rules.md` | Änderungsumfang, Feldaliasnamen sowie Datums- und Benennungsregeln |
| `input/*.txt` | Drei synthetische Dokumente mit uneinheitlichen Namen und Doppelpunkten |
| `prompts/` | Erst lesen, dann Vorschau und Ausführung, zuletzt prüfen |
| `solution/clean.py`, `solution/preview.json`, `solution/reference/` | Referenzwerkzeug mit Standardbibliothek, Vorschau und Ergebniskopien |
| `validation/` | Unabhängige Sollwerte, Eingabehashes, Fehler-/Rollback-Tests und Protokolle |

## 1. Die Vorschau muss vor der Ausführung kommen

```text
Lies brief.md, input/rules.md und die drei txt-Dateien, aber nicht solution.
Liste Quellname, Zielname, Kennung, Datum, Titel, verantwortliche Person und die Textbehandlung auf.
Vereinheitliche Daten als YYYY-MM-DD; ordne ID/编号, 主题/标题 und 内容/正文 gemäß Regeln zu.
Gib zunächst preview.json aus, schreibe keine endgültigen Dokumente und warte, bis ich die drei Zuordnungen geprüft habe.
Halte bei fehlenden Feldern, doppelten IDs, unbekannten Feldern oder ungültigen Daten an; rate nicht.
Lass Originale unverändert; Ergebnisse dürfen nur in ein neu angelegtes my-output/.
```

Prüfe Zielnamen und Daten einzeln und kontrolliere auch, ob Text unbeabsichtigt geändert oder entfernt wurde. Die Vorschau ist mehr als die Anzahl „3 Dateien werden verarbeitet“. `prompts/02-produce.md` verlangt an dieser Stelle eine Bestätigungspause, statt Vorschau und Ausführung mit einer einzigen Anweisung automatisch zu verketten.

Der Vorschaubefehl des Referenzwerkzeugs lautet wie folgt. Führe ihn im Materialverzeichnis mit Python 3.10+ aus:

```sh
python3 solution/clean.py preview --plan preview.json
```

Er erzeugt keine endgültigen Dokumente. Die Vorschau enthält SHA-256 der Quelldateien – einen Fingerabdruck zum Erkennen geänderter Bytes – und sämtliche Felder. Eine bestehende gleichnamige Vorschau wird nicht überschrieben; wähle nach Prüfung einen neuen Namen.

## 2. Nach Bestätigung Kopien und Feldtabelle erzeugen

Führe erst nach Bestätigung der Vorschau separat aus:

```sh
python3 solution/clean.py apply --plan preview.json --output my-output
python3 validation/check.py --output my-output
```

Die Ergebnisse umfassen drei `documents/*.md`, `fields.csv` und `execution.json`. Das Werkzeug liest die Originale erneut und vergleicht die gesamte Vorschau mit dem aktuellen Inhalt. Bei geänderten Eingaben oder einer manuell bearbeiteten Vorschau hält es an. Das Ausgabeverzeichnis darf noch nicht existieren; vorhandene Verzeichnisse werden weder überschrieben noch automatisch mit einem Namenssuffix umgangen.

Der unabhängige Prüfer ruft keine Bereinigungsfunktion auf. Er prüft Namen, Text, Felder und Originalhashes anhand dreier fester Sollwertgruppen. Öffne anschließend alle drei Dokumente manuell: Kennung, Datum und verantwortliche Person müssen jeweils dem Original entsprechen. Die richtige Dateianzahl beweist noch keinen richtigen Inhalt.

## 3. Fehlerbeispiel und bessere Formulierung

**Entworfenes Gegenbeispiel:** „Bringe alle Dokumente in ein Format, überschreibe gleiche Namen und ergänze eine verantwortliche Person, wenn sie fehlt.“ Das verwechselt gleiche Namen mit gleichem Inhalt und erfindet Angaben.

Besser: „Liste Probleme bei fehlenden Feldern auf, ergänze keine Namen; prüfe zuerst die drei Zuordnungen und halte an, wenn das neue Verzeichnis schon existiert. Bewahre die Originale auf und vereinheitliche die Struktur in Kopien.“ Die tatsächlich ausgeführten Negativtests decken veraltete Vorschauen, veränderte Vorschauen, wiederholte Ausführung und das Rückgängigmachen nach Bearbeitung ab. Sie sind kein Protokoll eines Modelldialogs.

## 4. Rückgängig machen, ohne spätere Änderungen zu verlieren

Entferne ausschließlich die unveränderten Ergebnisse dieses Durchlaufs:

```sh
python3 solution/clean.py rollback --output my-output
```

Der Rollback löscht **das gesamte Ergebnisverzeichnis dieses Durchlaufs**; die Originale bleiben unverändert. Prüfe zuvor, ob du die Ergebnisse noch brauchst, und speichere bei Bedarf eine Kopie. Das Werkzeug kontrolliert Ausführungsmanifest, Dateihashes sowie zusätzliche Dateien/Verzeichnisse. Bei bearbeiteten Ergebnissen, geänderten Originalen oder zusätzlichen Dateien verweigert es die Löschung und erhält den Zustand zur manuellen Prüfung, statt zwangsweise aufzuräumen.

| Symptom | Nächster Schritt |
|---|---|
| Eingaben geändert, Vorschau veraltet | Diff lesen, Vorschau mit neuem Namen erzeugen und bestätigen |
| Ausgabe existiert bereits | Altes Verzeichnis behalten und einen neuen leeren Zielpfad wählen |
| Fehlende Felder oder doppelte IDs | Mit den Originalmaterialien abgleichen; Prüfer nicht zur Umgehung ändern |
| Rollback verweigert | Ausführungsmanifest und spätere Änderungen ansehen, benötigte Inhalte separat sichern und dann manuell entscheiden |

- [ ] Drei Vorschauzuordnungen manuell bestätigt, nicht nur ihre Anzahl.
- [ ] Drei Dokumente und Feldtabelle stimmen Punkt für Punkt überein; Text wurde nicht umgeschrieben.
- [ ] Eingabehashes sind unverändert und Quellen über das Ausführungsmanifest nachvollziehbar.
- [ ] Verweigerung und Rollback in einer temporären Kopie getestet; endgültiges Ergebnisverzeichnis bleibt erhalten.

Lies weiter unter [Ergebnisse überprüfen](/de/guide/quality/). Der Rollback dieses Beispiels beruht darauf, die Originale nicht zu verändern; er verspricht keine Wiederherstellung beliebiger bereits überschriebener Dateien.

<a id="verification"></a>

## Ausführungsprotokoll und Geltungsbereich

Am 2026-11-30 führte der Autor unter Darwin arm64 / Python 3.12.11 die Referenzimplementierung, `python3 validation/check.py` und `python3 validation/test_failures.py` aus; alle endeten mit Exitcode 0. Die unabhängige Prüfung gab aus:

```text
CHECK PASS: 3 names, bodies, fields; input hashes unchanged
```

Prüf- oder Ausführungsunterbefehle der Fehlerfälle endeten erwartungsgemäß mit 1; nach Bestätigung der Verweigerung endete das Testskript mit 0. Vollständige Befehle, unveränderte Ausgaben und Exitcodes stehen in `validation/record.md` der Materialien. Eingabe-SHA-256 stehen in `validation/input-manifest.json`.

Es wurden weder Website-Build noch Aufgaben in einem echten Client oder Zeitmessungen mit Lesenden ausgeführt. Diagrammdarstellung, natürlichsprachliche Bewertungen und Illustration benötigen noch eine manuelle Abnahme. Erfolgreiche Skripte decken nur die festen Materialien und vereinbarten Strukturen dieser Übung ab.
