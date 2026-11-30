---
title: "Beispiel: Vor einem Abhängigkeits-Upgrade Auswirkungen und Rollback-Punkte erfassen"
description: Zerlege „auf diese Version aktualisieren“ in eine überprüfbare Auswirkungsliste, Prüfschritte und Rollback-Punkte, damit ein Plan nicht mit einem abgeschlossenen Upgrade verwechselt wird.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Das Standardbibliotheksskript und acht Regressionstests mit temporären Kopien wurden tatsächlich ausgeführt; Auslösungsbeispiele sind entworfene Erwartungen. Automatisches Routing, End-to-End-Modellleistung und Erfolgsquote bei Lesenden wurden nicht getestet.
  environment: Python 3.12.11 / Darwin arm64; lokale synthetische Materialien, ohne Netzwerk oder Drittanbieter-Abhängigkeiten.
  evidence:
    - label: Tatsächlich ausgeführte Befehle, Ergebnisse und nicht getesteter Umfang dieser Seite
      href: /skills/examples/dependency-upgrade-planner/#怎么测试
assets:
  - path: /downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip
    purpose: Skill für schreibgeschützte Upgrade-Planung, Positiv- und Negativbeispiele, Skripte und Testprotokolle
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: '44c359e'
translation_status: draft
translated_at: 2026-11-30
---
Zerlege „auf diese Version aktualisieren“ in eine überprüfbare Auswirkungsliste, Prüfschritte und Rollback-Punkte, damit ein Plan nicht mit einem abgeschlossenen Upgrade verwechselt wird. Nach der Lektüre kannst du anhand einer Eingabe, eines nur lesenden Skripts und einiger Gegenbeispiele zwischen „Skriptprüfung abgeschlossen“ und „Aufgabenergebnis vertrauenswürdig“ unterscheiden.

Die Materialien im Repository liegen unter `examples/skills/dependency-upgrade-planner/`. Sie enthalten README, SKILL.md, fixtures, scripts, references, solution, validation und die CC0-Lizenz. Alle Daten sind synthetisch. [Vollständiges Skill-Paket v1.0.0 herunterladen (ZIP)](/downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip) · [SKILL.md ansehen](/downloads/skills/dependency-upgrade-planner/SKILL.md).

![Ein Assistent folgt den Verbindungen zwischen Abhängigkeitsbausteinen, prüft betroffene Stellen und bewahrt vor dem Verschieben eine Kopie am ursprünglichen Platz auf.](/illustrations/de/f-dependency-upgrade-plan.webp)

## Wann verwenden, wann nicht

| Anfrage | Erwartete Behandlung |
|---|---|
| Liste vor dem Upgrade von sample-kit Referenzstellen, Prüfschritte und Rollback-Punkte auf, ohne etwas zu installieren. | Auslösen, auf lesende Analyse und Bericht begrenzt |
| Ergänze auf der Listenseite einen Filterbutton. | Nicht von diesem Skill ausführen lassen |
| Hilf mir mit den Abhängigkeiten. | Zuerst Gegenstand, Umfang und Ergebnisse klären |

`fixtures/trigger-cases.json` enthält außerdem explizite Aufrufe und sachfremde Anfragen. Dies sind vom Autor entworfene Routing-Erwartungen, keine gemessenen Auslösungsraten. Konzepte und Aufrufmöglichkeiten beschreibt [Einen Skill verwenden](/de/skills/use-a-skill/).

## Minimalbeispiel

Wechsle nach `examples/skills/dependency-upgrade-planner/` und führe zunächst das Lernskript separat aus:

```sh
python3 scripts/inspect.py
```

Das Positivbeispiel findet Treffer in `src/app.js` und `tests/app.test.js` und kennzeichnet sie als `major-change`. `negative.json` fordert eine nicht im Manifest vorhandene Abhängigkeit an; erwartet wird Exitcode 2 statt einer stillschweigenden Erfindung.

Das Skript schreibt in die Standardausgabe, installiert keinen Skill und verändert keine Eingaben. Exitcode 0 bedeutet abgeschlossene Prüfung, Exitcode 2 einen Eingabe- oder Ausführungsfehler; lies anschließend unbedingt den Bericht. Exitcode 0 darf nicht als „keine Probleme“ wiedergegeben werden.

## Vollständige Übung

Lies im Paket `README.md`, `SKILL.md` und `references/format.md`, bestätige in einer unterstützten Umgebung die Verfügbarkeit des Skills und gib dann folgenden Auftrag:

```text
$dependency-upgrade-planner Lies fixtures/positive.json und erstelle für sample-kit einen Upgrade-Plan von ^1.2.0 auf 2.0.0. Analysiere nur den gegebenen Snapshot, ohne Netzwerkzugriff oder Installation.
Schreibe nur den Bericht und ungeklärte Punkte nach my-output/report.md; lasse Eingaben, Referenzlösung und Prüfskripte unverändert.
Unterscheide tatsächliche Ausführungsergebnisse von empfohlenen Schritten; stelle synthetische Materialien nicht als echte Projektaufzeichnungen dar.
```

Lies Abhängigkeitsmanifest, Zielversion, Lockdatei und zugehörige Referenzen; wenn nur ein Snapshot vorliegt, benenne den Umfang und behandle ihn nicht als vollständiges Repository. Liste direkte Referenzen, Tests, Konfigurationen und fehlende Materialien auf. Ein Wechsel der Hauptversion ist nur ein Prüfsignal; die Versionsnummer allein belegt keine Kompatibilität.

Liefere je Abhängigkeit aktuelle Version und Zielversion, betroffene Stellen, zu prüfende Migrationspunkte, empfohlene Prüfbefehle, Erfolgskriterien und Rollback-Punkte. Liegt keine Migrationsdokumentation vor, kennzeichne sie als noch zu prüfen; erfinde kein Verhalten der neuen Version. Texttreffer des Skripts sind kein Importgraph; weise weiterhin darauf hin, dass dynamische Importe und transitive Abhängigkeiten übersehen werden können.

`solution/expected.json` ist eine vom lokalen Skript erzeugte Beispielreferenz, kein Codex-Dialog. Bearbeite die Aufgabe erst selbstständig und vergleiche dann Punkt für Punkt; identische Formulierungen sind nicht nötig, Belege, Umfang und Status müssen jedoch erhalten bleiben.

## Fehlerbeispiel und Überarbeitung

**Entworfenes Gegenbeispiel**: „Die Hauptversion ist gleich, also direkt aktualisieren; bei Fehlern das Manifest zurücksetzen.“ Das verwechselt ein Versionssignal mit einer Kompatibilitätsgarantie und vergisst die Lockdatei.

Überarbeitet:

```text
Behalte das Hauptversionssignal bei, kennzeichne die Kompatibilität aber als unbestätigt; liste noch zu prüfende Migrationsunterlagen und vorhandene Tests auf. Sichere zuerst Manifest und Lockdatei auf derselben Baseline und beschreibe im Plan die gemeinsame Wiederherstellung bei Fehlern; führe sie jetzt nicht aus.
```

Prüfe einzeln Referenzstellen, tatsächlich gelesene Migrationsunterlagen, beobachtbare Erfolgskriterien der Tests und die Abdeckung von Manifest und Lockdatei durch die Wiederherstellung. Dokumentiere die Herkunft der Versionskennzeichnungen; stelle noch auszuführende Befehle nicht als „bestanden“ dar.

## Berechtigungsgrenzen und Wiederherstellung bei Fehlern

Führe weder Installationen, Lebenszyklusskripte des Paketmanagers, Builds, Commits noch Dateiwiederherstellungen aus. Befehle im Upgrade-Plan sind Empfehlungen; ihre Ausführung erfordert einen eigenen ausdrücklichen Auftrag. Für die Wiederherstellung müssen Manifest und Lockdatei auf derselben Baseline gesichert sein; nur package.json zurückzusetzen reicht nicht.

Fehlen Dateien, schlägt das Parsen fehl oder ist der Umfang unklar, stelle zuerst die Originalmaterialien wieder her oder vervollständige die Vereinbarungen und führe die Prüfung auf deiner eigenen Kopie erneut aus; ändere nicht den Prüfer, um das Ergebnis passend zu machen. Trenne gemeldete Probleme von fehlgeschlagenen Prüfungen und bewahre die Originaleingaben auf. Entferne beim Zurücksetzen der Übung nur das selbst erstellte `my-output/`.

<span id="怎么测试"></span>

## So testest du

Führe im selben Paketverzeichnis aus:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Tatsächlich am 2026-11-30 mit Python 3.12.11 / Darwin arm64 ausgeführt: Standardskript abgeschlossen, Exitcode 0; Regressionstests `Ran 8 tests`, `OK`, Exitcode 0. Unterprozesse prüfen temporäre Kopien mit Python `-O` und bestätigen unveränderte Eingabebytes vor und nach der Ausführung sowie identische aufeinanderfolgende Berichte. Im Paket speichert `validation/run-output.json` die tatsächlichen Werte für stdout, stderr, Exitcodes und Eingabehashes; `record.md` erläutert den abgedeckten Umfang.

Die Regressionstests decken Hauptversionswechsel, gleiche Hauptversion, unbekannte Versionsformate, unbekannte Abhängigkeiten, fehlende Eingaben und reine Lesezugriffe ab; sie belegen weder die Existenz der Zielversion noch Upgrade-Kompatibilität oder erfolgreiche automatische Auslösung.

Lies anschließend [scripts/ und Tests](/de/skills/scripts-and-tests/) sowie [Skill-Sicherheit und Versionen](/de/skills/security/) oder kehre zur [Übersicht der Skill-Beispiele](/de/skills/examples/) zurück.
