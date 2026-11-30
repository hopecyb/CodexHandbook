---
title: "Beispiel: Nur strukturelle Drift zwischen chinesischem Original und Übersetzung melden"
description: Vergleiche das chinesische Original und die Übersetzung nebeneinander, um Abweichungen bei Absatzanzahl, Links, Codeblöcken und Begriffen zu finden; das Skript berichtet nur und schreibt die Übersetzung nicht automatisch um.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 53
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Das Standardbibliotheksskript und acht Regressionstests mit temporären Kopien wurden tatsächlich ausgeführt; Auslösungsbeispiele sind entworfene Erwartungen. Automatisches Routing, End-to-End-Modellleistung und Erfolgsquote bei Lesenden wurden nicht getestet.
  environment: Python 3.12.11 / Darwin arm64; lokale synthetische Materialien, ohne Netzwerk oder Drittanbieter-Abhängigkeiten.
  evidence:
    - label: Tatsächlich ausgeführte Befehle, Ergebnisse und nicht getesteter Umfang dieser Seite
      href: /skills/examples/doc-translation-sync/#怎么测试
assets:
  - path: /downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip
    purpose: Skill zur Prüfung von Übersetzungsdrift, Positiv- und Negativbeispiele, Skripte und Testprotokolle
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: 'c4fdb56'
translation_status: draft
translated_at: 2026-11-30
---
Vergleiche das chinesische Original und die Übersetzung nebeneinander, um Abweichungen bei Absatzanzahl, Links, Codeblöcken und Begriffen zu finden; das Skript berichtet nur und schreibt die Übersetzung nicht automatisch um. Nach der Lektüre kannst du anhand einer Eingabe, eines nur lesenden Skripts und einiger Gegenbeispiele zwischen „Skriptprüfung abgeschlossen“ und „Aufgabenergebnis vertrauenswürdig“ unterscheiden.

Die Materialien im Repository liegen unter `examples/skills/doc-translation-sync/`. Sie enthalten README, SKILL.md, fixtures, scripts, references, solution, validation und die CC0-Lizenz. Alle Daten sind synthetisch. [Vollständiges Skill-Paket v1.0.0 herunterladen (ZIP)](/downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip) · [SKILL.md ansehen](/downloads/skills/doc-translation-sync/SKILL.md).

![Ein Assistent richtet zwei Spalten mit Dokumentkarten aus und markiert fehlende oder verschobene Elemente mit Verbindungslinien; der Stift bleibt eingesteckt.](/illustrations/de/f-translation-drift.webp)

## Wann verwenden, wann nicht

| Anfrage | Erwartete Behandlung |
|---|---|
| Prüfe das chinesische Original und die englische Übersetzung auf versäumte Synchronisierung; berichte vier Arten von Abweichungen, ohne umzuschreiben. | Auslösen, auf lesende Analyse und Bericht begrenzt |
| Übersetze diesen neuen Artikel ins Englische und überschreibe die alte Datei. | Nicht von diesem Skill ausführen lassen |
| Hilf mir beim Synchronisieren der Dokumentation. | Zuerst Gegenstand, Umfang und Ergebnisse klären |

`fixtures/trigger-cases.json` enthält außerdem explizite Aufrufe und sachfremde Anfragen. Dies sind vom Autor entworfene Routing-Erwartungen, keine gemessenen Auslösungsraten. Konzepte und Aufrufmöglichkeiten beschreibt [Einen Skill verwenden](/de/skills/use-a-skill/).

## Minimalbeispiel

Wechsle nach `examples/skills/doc-translation-sync/` und führe zunächst das Lernskript separat aus:

```sh
python3 scripts/inspect.py
```

Das Positivbeispiel hat eine übereinstimmende Struktur. `negative.json` vereint zwei Absätze, ändert Links und Code und lässt Begriffe aus. Erwartet werden vier Arten von Drift; Exitcode 0 bedeutet trotzdem nur abgeschlossene Prüfung, nicht „keine Drift“.

Das Skript schreibt in die Standardausgabe, installiert keinen Skill und verändert keine Eingaben. Exitcode 0 bedeutet abgeschlossene Prüfung, Exitcode 2 einen Eingabe- oder Ausführungsfehler; lies anschließend unbedingt den Bericht. Exitcode 0 darf nicht als „keine Probleme“ wiedergegeben werden.

## Vollständige Übung

Lies im Paket `README.md`, `SKILL.md` und `references/format.md`, bestätige in einer unterstützten Umgebung die Verfügbarkeit des Skills und gib dann folgenden Auftrag:

```text
$doc-translation-sync Vergleiche in fixtures/positive.json das chinesische Original, die Übersetzung und das Glossar und berichte Drift bei Absätzen, Links, Codeblöcken und Begriffen. Bewahre die Originaltexte und erstelle keinen Ersatztext.
Schreibe nur den Bericht und ungeklärte Punkte nach my-output/report.md; lasse Eingaben, Referenzlösung und Prüfskripte unverändert.
Unterscheide tatsächliche Ausführungsergebnisse von empfohlenen Schritten; stelle synthetische Materialien nicht als echte Projektaufzeichnungen dar.
```

Bestätige die Zuordnung von Original und Übersetzung, ihre Versionen und die Terminologievereinbarungen. Fehlt die Revisionsnummer in der Eingabe, markiere sie als unbestätigt; leite eine erfolgte Synchronisierung nicht aus dem Änderungsdatum der Übersetzung ab. Das Lernskript vergleicht nur die gegebenen Texte.

Liste Abweichungen nach Absatzanzahl, Linkzielen samt Wiederholungsanzahl, vollständigen eingezäunten Codeblöcken und Vorhandensein von Begriffen auf. Abweichungen sind Prüfkandidaten, nicht automatisch Übersetzungsfehler; lokalisierte Links können absichtlich abweichen, weshalb echte Projekte zuerst eine Zuordnung festlegen sollten. Der Abschlussbericht bewahrt Paar-IDs, Regeln, beidseitige Werte und Empfehlungen zur menschlichen Prüfung und enthält keinen Ersatztext.

`solution/expected.json` ist eine vom lokalen Skript erzeugte Beispielreferenz, kein Codex-Dialog. Bearbeite die Aufgabe erst selbstständig und vergleiche dann Punkt für Punkt; identische Formulierungen sind nicht nötig, Belege, Umfang und Status müssen jedoch erhalten bleiben.

## Fehlerbeispiel und Überarbeitung

**Entworfenes Gegenbeispiel**: „Die Absatzanzahl stimmt, also ist die Übersetzung vollständig synchron; abweichende Links habe ich automatisch ersetzt.“ Dieselbe Struktur kann völlig gegensätzliche Bedeutungen enthalten, und Links können absichtlich lokalisiert sein.

Überarbeitet:

```text
Trenne Strukturprüfung und semantische Prüfung. Liste beide Linkziele auf, markiere sie als zu bestätigen und bewahre die Eingaben. Auch bei aligned-structure müssen Menschen Verneinungen, Umfang, Zahlen und Quellrevision prüfen; ersetze keine Texte automatisch.
```

Bestätige für jede Abweichung, ob sie eine autorisierte Lokalisierungsänderung ist; prüfe auch ohne strukturelle Drift Verneinungen, Zahlen, Einschränkungen und Versionen. Das Vorhandensein eines Begriffs belegt nicht, dass jede Übersetzung korrekt ist.

## Berechtigungsgrenzen und Wiederherstellung bei Fehlern

Lies Eingaben nur und liefere ausschließlich einen Abweichungsbericht; schreibe weder Original noch Übersetzung um, ändere keine Begriffe automatisch und stelle strukturelle Übereinstimmung nicht als korrekte Übersetzung dar. Halte bei fehlenden Eingaben oder nicht geschlossenen Codezäunen an; ein Parsefehler bedeutet nicht, dass keine Drift vorliegt.

Fehlen Dateien, schlägt das Parsen fehl oder ist der Umfang unklar, stelle zuerst die Originalmaterialien wieder her oder vervollständige die Vereinbarungen und führe die Prüfung auf deiner eigenen Kopie erneut aus; ändere nicht den Prüfer, um das Ergebnis passend zu machen. Trenne gemeldete Probleme von fehlgeschlagenen Prüfungen und bewahre die Originaleingaben auf. Entferne beim Zurücksetzen der Übung nur das selbst erstellte `my-output/`.

<span id="怎么测试"></span>

## So testest du

Führe im selben Paketverzeichnis aus:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Tatsächlich am 2026-11-30 mit Python 3.12.11 / Darwin arm64 ausgeführt: Standardskript abgeschlossen, Exitcode 0; Regressionstests `Ran 8 tests`, `OK`, Exitcode 0. Unterprozesse prüfen temporäre Kopien mit Python `-O` und bestätigen unveränderte Eingabebytes vor und nach der Ausführung sowie identische aufeinanderfolgende Berichte. Im Paket speichert `validation/run-output.json` die tatsächlichen Werte für stdout, stderr, Exitcodes und Eingabehashes; `record.md` erläutert den abgedeckten Umfang.

Die Regressionstests decken vier Driftarten, wiederholte Links, nicht geschlossene Codezäune und den blinden Fleck ab, dass gegensätzliche Bedeutungen trotzdem bestehen können; sie testen weder Übersetzungsqualität noch echte Modellauslösung oder sämtliche Markdown/MDX-Syntax.

Lies anschließend [scripts/ und Tests](/de/skills/scripts-and-tests/) sowie [Skill-Sicherheit und Versionen](/de/skills/security/) oder kehre zur [Übersicht der Skill-Beispiele](/de/skills/examples/) zurück.
