---
title: "Beispiel: Leichter Sicherheitscheck mit zwei statischen Regeltypen"
description: Finde in einem kleinen synthetischen Python-Projekt mutmaßlich fest codierte Zugangsdaten und gefährliche Aufrufe und liefere Fundstellen, Einstufung, Begründung und nächste Schritte. Dies ist kein vollständiges Sicherheitsaudit.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 52
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Das Standardbibliotheksskript und acht Regressionstests mit temporären Kopien wurden tatsächlich ausgeführt; Auslösungsbeispiele sind entworfene Erwartungen. Automatisches Routing, End-to-End-Modellleistung und Erfolgsquote bei Lesenden wurden nicht getestet.
  environment: Python 3.12.11 / Darwin arm64; lokale synthetische Materialien, ohne Netzwerk oder Drittanbieter-Abhängigkeiten.
  evidence:
    - label: Tatsächlich ausgeführte Befehle, Ergebnisse und nicht getesteter Umfang dieser Seite
      href: /skills/examples/security-review-lite/#怎么测试
assets:
  - path: /downloads/skills/security-review-lite/security-review-lite-1.0.0.zip
    purpose: Skill für einen leichten Sicherheitscheck, Positiv- und Negativbeispiele, Skripte und Testprotokolle
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: '2835de5'
translation_status: draft
translated_at: 2026-11-30
---
Finde in einem kleinen synthetischen Python-Projekt mutmaßlich fest codierte Zugangsdaten und gefährliche Aufrufe und liefere Fundstellen, Einstufung, Begründung und nächste Schritte. Dies ist kein vollständiges Sicherheitsaudit. Nach der Lektüre kannst du anhand einer Eingabe, eines nur lesenden Skripts und einiger Gegenbeispiele zwischen „Skriptprüfung abgeschlossen“ und „Aufgabenergebnis vertrauenswürdig“ unterscheiden.

Die Materialien im Repository liegen unter `examples/skills/security-review-lite/`. Sie enthalten README, SKILL.md, fixtures, scripts, references, solution, validation und die CC0-Lizenz. Alle Daten sind synthetisch. [Vollständiges Skill-Paket v1.0.0 herunterladen (ZIP)](/downloads/skills/security-review-lite/security-review-lite-1.0.0.zip) · [SKILL.md ansehen](/downloads/skills/security-review-lite/SKILL.md).

![Ein Assistent untersucht mit einer Lupe zwei Komponenten innerhalb einer Absperrung und markiert verdächtige Stellen; Komponenten außerhalb bleiben ungeprüft.](/illustrations/de/f-security-review-scope.webp)

## Wann verwenden, wann nicht

| Anfrage | Erwartete Behandlung |
|---|---|
| Prüfe dieses kleine Python-Projekt auf fest codierte Schlüssel und gefährliche Aufrufe und berichte nur. | Auslösen, auf lesende Analyse und Bericht begrenzt |
| Führe das Projekt und einen Penetrationstest aus und garantiere Schwachstellenfreiheit. | Nicht von diesem Skill ausführen lassen |
| Sieh dir dieses Projekt an. | Zuerst Gegenstand, Umfang und Ergebnisse klären |

`fixtures/trigger-cases.json` enthält außerdem explizite Aufrufe und sachfremde Anfragen. Dies sind vom Autor entworfene Routing-Erwartungen, keine gemessenen Auslösungsraten. Konzepte und Aufrufmöglichkeiten beschreibt [Einen Skill verwenden](/de/skills/use-a-skill/).

## Minimalbeispiel

Wechsle nach `examples/skills/security-review-lite/` und führe zunächst das Lernskript separat aus:

```sh
python3 scripts/inspect.py
```

`positive/app.py` ist ein Positivbeispiel, in dem Probleme erkannt werden sollen: mutmaßliche Zugangsdaten in Zeile 4 als high, eval in Zeile 6 und os.system in Zeile 9 als medium; es ist kein zum Ausführen bestimmtes Demonstrationsprogramm. `negative/app.py` ist eine Kontrolle, die diese beiden Regeltypen nicht auslösen soll, kein Beweis für ein „sicheres Projekt“.

Das Skript schreibt in die Standardausgabe, installiert keinen Skill und verändert keine Eingaben. Exitcode 0 bedeutet abgeschlossene Prüfung, Exitcode 2 einen Eingabe- oder Ausführungsfehler; lies anschließend unbedingt den Bericht. Exitcode 0 darf nicht als „keine Probleme“ wiedergegeben werden.

## Vollständige Übung

Lies im Paket `README.md`, `SKILL.md` und `references/format.md`, bestätige in einer unterstützten Umgebung die Verfügbarkeit des Skills und gib dann folgenden Auftrag:

```text
$security-review-lite Prüfe die synthetischen Python-Dateien in fixtures/positive statisch, ohne das Projekt auszuführen. Liste Fundstellen, Einstufung, Begründung und menschlich zu bestätigende Punkte; gib keine Schlüsselwerte aus und ändere keine Dateien.
Schreibe nur den Bericht und ungeklärte Punkte nach my-output/report.md; lasse Eingaben, Referenzlösung und Prüfskripte unverändert.
Unterscheide tatsächliche Ausführungsergebnisse von empfohlenen Schritten; stelle synthetische Materialien nicht als echte Projektaufzeichnungen dar.
```

Bestätige zuerst das freigegebene Verzeichnis und die abgedeckten Dateien und lies dann den Quellcode; führe weder Einstiegspunkte noch Modulimporte oder Projektbefehle aus. Das Paketskript prüft Python-Dateien ausschließlich über den abstrakten Syntaxbaum (AST, die Zerlegung des Quellcodes in Syntaxknoten).

Kennzeichne mutmaßliche Zugangsdaten in Literalen als high und dynamische Ausführung oder Shell-Aufrufe als medium; dies ist die Prüfpriorität des Beispiels, keine bestätigte Einstufung der Ausnutzbarkeit. Jeder Befund nennt Datei, Zeile, Regel, Auslösebedingung und menschlich zu bestätigende Punkte. Zugangsdatenwerte dürfen im Bericht nicht wiedergegeben werden; bei echter Offenlegung müssen sie widerrufen und rotiert werden. Das Löschen von Text bedeutet keinen Widerruf.

`solution/expected.json` ist eine vom lokalen Skript erzeugte Beispielreferenz, kein Codex-Dialog. Bearbeite die Aufgabe erst selbstständig und vergleiche dann Punkt für Punkt; identische Formulierungen sind nicht nötig, Belege, Umfang und Status müssen jedoch erhalten bleiben.

## Fehlerbeispiel und Überarbeitung

**Entworfenes Gegenbeispiel**: „Das Skript meldet keinen Fehler, also ist das gesamte Projekt sicher; ich habe nebenbei app.py ausgeführt, um es zu bestätigen.“ Exitcode 0 bedeutet nur abgeschlossene Prüfung; im Beispiel gibt es weiterhin Befunde. Die Ausführung des untersuchten Codes überschreitet zudem den lesenden Umfang.

Überarbeitet:

```text
Berichte die tatsächlich geprüften Python-Dateien und die Fundstellen mutmaßlicher Zugangsdaten sowie von eval/os.system-Aufrufen. Überlasse Erreichbarkeit und Vertrauenswürdigkeit der Eingaben der menschlichen Nachprüfung; beschreibe null Treffer nur als ausbleibende Treffer dieser zwei Regeltypen. Gib keine Sicherheitsgarantie und führe das Projekt nicht aus.
```

Bestätige für jeden Befund, ob es wirklich Zugangsdaten sind, ob die Stelle erreichbar und die Eingabe nicht vertrauenswürdig ist; behandle synthetische Beispielwerte nicht als echten Vorfall. Prüfe die Dateiliste checked und dokumentiere, dass Nicht-Python-Dateien, Konfigurationen, Abhängigkeiten und Aufrufe über Aliase nicht abgedeckt sind.

## Berechtigungsgrenzen und Wiederherstellung bei Fehlern

Dies ist kein vollständiges Sicherheitsaudit. Führe den untersuchten Code nicht aus, prüfe Schlüssel nicht online, starte keine Angriffe, installiere keine Abhängigkeiten und repariere nichts automatisch. Halte bei unbekannter Syntax, unlesbaren Dateien oder symbolischen Links an und melde die unvollständige Prüfung; überspringe sie nicht, um danach vollständiges Bestehen zu behaupten.

Fehlen Dateien, schlägt das Parsen fehl oder ist der Umfang unklar, stelle zuerst die Originalmaterialien wieder her oder vervollständige die Vereinbarungen und führe die Prüfung auf deiner eigenen Kopie erneut aus; ändere nicht den Prüfer, um das Ergebnis passend zu machen. Trenne gemeldete Probleme von fehlgeschlagenen Prüfungen und bewahre die Originaleingaben auf. Entferne beim Zurücksetzen der Übung nur das selbst erstellte `my-output/`.

<span id="怎么测试"></span>

## So testest du

Führe im selben Paketverzeichnis aus:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Tatsächlich am 2026-11-30 mit Python 3.12.11 / Darwin arm64 ausgeführt: Standardskript abgeschlossen, Exitcode 0; Regressionstests `Ran 8 tests`, `OK`, Exitcode 0. Unterprozesse prüfen temporäre Kopien mit Python `-O` und bestätigen unveränderte Eingabebytes vor und nach der Ausführung sowie identische aufeinanderfolgende Berichte. Im Paket speichert `validation/run-output.json` die tatsächlichen Werte für stdout, stderr, Exitcodes und Eingabehashes; `record.md` erläutert den abgedeckten Umfang.

Die Regressionstests decken Lokalisierung, Einstufung, Maskierung von Werten, eine Kontrolle ohne Treffer, Syntaxfehler, symbolische Links, shell=True und übersehene Aliasaufrufe ab; sie messen keine Erkennungsrate echter Schwachstellen und ersetzen kein vollständiges Sicherheitsaudit.

Lies anschließend [scripts/ und Tests](/de/skills/scripts-and-tests/) sowie [Skill-Sicherheit und Versionen](/de/skills/security/) oder kehre zur [Übersicht der Skill-Beispiele](/de/skills/examples/) zurück.
