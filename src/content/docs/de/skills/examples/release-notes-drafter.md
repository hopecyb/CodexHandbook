---
title: "Beispiel: Release Notes aus Commit-Aufzeichnungen ohne überzogene Versprechen"
description: Entwirf Release Notes anhand gegebener Commit- oder Pull-Request-Aufzeichnungen (PR) und trenne sichtbare Änderungen, interne Wartung und ungeklärte Auswirkungen.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 51
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Das Standardbibliotheksskript und acht Regressionstests mit temporären Kopien wurden tatsächlich ausgeführt; Auslösungsbeispiele sind entworfene Erwartungen. Automatisches Routing, End-to-End-Modellleistung und Erfolgsquote bei Lesenden wurden nicht getestet.
  environment: Python 3.12.11 / Darwin arm64; lokale synthetische Materialien, ohne Netzwerk oder Drittanbieter-Abhängigkeiten.
  evidence:
    - label: Tatsächlich ausgeführte Befehle, Ergebnisse und nicht getesteter Umfang dieser Seite
      href: /skills/examples/release-notes-drafter/#怎么测试
assets:
  - path: /downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip
    purpose: Skill zum Entwerfen von Release Notes, Positiv- und Negativbeispiele, Skripte und Testprotokolle
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: '8ab3926'
translation_status: draft
translated_at: 2026-11-30
---
Entwirf Release Notes anhand gegebener Commit- oder Pull-Request-Aufzeichnungen (PR) und trenne sichtbare Änderungen, interne Wartung und ungeklärte Auswirkungen. Nach der Lektüre kannst du anhand einer Eingabe, eines nur lesenden Skripts und einiger Gegenbeispiele zwischen „Skriptprüfung abgeschlossen“ und „Aufgabenergebnis vertrauenswürdig“ unterscheiden.

Die Materialien im Repository liegen unter `examples/skills/release-notes-drafter/`. Sie enthalten README, SKILL.md, fixtures, scripts, references, solution, validation und die CC0-Lizenz. Alle Daten sind synthetisch. [Vollständiges Skill-Paket v1.0.0 herunterladen (ZIP)](/downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip) · [SKILL.md ansehen](/downloads/skills/release-notes-drafter/SKILL.md).

![Ein Assistent sortiert Änderungskarten auf drei Ablagen für sichtbare Änderungen, interne Wartung und ungeklärte Punkte; der Ausgang bleibt geschlossen.](/illustrations/de/f-release-notes-sort.webp)

## Wann verwenden, wann nicht

| Anfrage | Erwartete Behandlung |
|---|---|
| Schreibe aus diesen vier PR-Aufzeichnungen Release Notes und führe interne Testanpassungen separat auf. | Auslösen, auf lesende Analyse und Bericht begrenzt |
| Veröffentliche den Entwurf auf der offiziellen Release-Seite. | Nicht von diesem Skill ausführen lassen |
| Schreibe eine Vorstellung der Neuerungen. | Zuerst Gegenstand, Umfang und Ergebnisse klären |

`fixtures/trigger-cases.json` enthält außerdem explizite Aufrufe und sachfremde Anfragen. Dies sind vom Autor entworfene Routing-Erwartungen, keine gemessenen Auslösungsraten. Konzepte und Aufrufmöglichkeiten beschreibt [Einen Skill verwenden](/de/skills/use-a-skill/).

## Minimalbeispiel

Wechsle nach `examples/skills/release-notes-drafter/` und führe zunächst das Lernskript separat aus:

```sh
python3 scripts/inspect.py
```

Im Positivbeispiel werden PR-101/102 als sichtbar, PR-103 als intern und PR-104 als ungeklärt eingeordnet. `negative.json` verwendet die ungültige Kategorie `everyone`; erwartet wird Exitcode 2.

Das Skript schreibt in die Standardausgabe, installiert keinen Skill und verändert keine Eingaben. Exitcode 0 bedeutet abgeschlossene Prüfung, Exitcode 2 einen Eingabe- oder Ausführungsfehler; lies anschließend unbedingt den Bericht. Exitcode 0 darf nicht als „keine Probleme“ wiedergegeben werden.

## Vollständige Übung

Lies im Paket `README.md`, `SKILL.md` und `references/format.md`, bestätige in einer unterstützten Umgebung die Verfügbarkeit des Skills und gib dann folgenden Auftrag:

```text
$release-notes-drafter Lies fixtures/positive.json und entwirf Release Notes für synthetic-0.2.0 in den drei Gruppen sichtbar, intern und ungeklärt. Behalte PR-IDs bei und veröffentliche nichts.
Schreibe nur den Bericht und ungeklärte Punkte nach my-output/report.md; lasse Eingaben, Referenzlösung und Prüfskripte unverändert.
Unterscheide tatsächliche Ausführungsergebnisse von empfohlenen Schritten; stelle synthetische Materialien nicht als echte Projektaufzeichnungen dar.
```

Lies den vom Nutzer festgelegten Release-Umfang und die Aufzeichnungen; betrachte nicht eigenständig alle historischen Commits als Teil dieses Releases. Bewahre für jeden Eintrag die Quell-ID. Nur klar belegte Auswirkungen auf Nutzer gehören in die sichtbare Gruppe; interne Refactorings werden separat aufgeführt, unbekannte Auswirkungen bleiben ungeklärt.

Beschreibe beobachtbare Änderungen. Mache aus einer Fehlerbehebung kein „nie wieder Fehler“ und aus einem Refactoring keine „enorme Leistungssteigerung“. Ein Merge ist kein Deployment; ergänze ohne Belege für Produktivsetzung, Kompatibilität oder Leistung keine entsprechenden Garantien. Das Paketskript gruppiert anhand der vorgegebenen visibility; die Zuordnung selbst muss weiterhin menschlich geprüft werden.

`solution/expected.json` ist eine vom lokalen Skript erzeugte Beispielreferenz, kein Codex-Dialog. Bearbeite die Aufgabe erst selbstständig und vergleiche dann Punkt für Punkt; identische Formulierungen sind nicht nötig, Belege, Umfang und Status müssen jedoch erhalten bleiben.

## Fehlerbeispiel und Überarbeitung

**Entworfenes Gegenbeispiel**: „Neuer CSV-Export, für alle Formate geeignet, hundertmal schneller; die Umstrukturierung des Testverzeichnisses beschleunigt auch alle Nutzeraktionen.“ Die Aufzeichnungen belegen diese Vorteile nicht.

Überarbeitet:

```text
Sichtbar: Neuer Zugang zum CSV-Export, nur für die aktuelle Liste (PR-101). Intern: Testverzeichnis umstrukturiert, ohne Änderung der Nutzerzugänge (PR-103). Auswirkungen der Cache-Anpassung auf Nutzer bleiben ungeklärt (PR-104); erfinde keine Leistungsaussagen.
```

Verfolge jeden Entwurfseintrag zur Quell-ID zurück; bestätige, dass interne Punkte nicht zu Nutzerversprechen geworden sind, unbekannte Punkte nicht verschwunden sind und Versionsumfang und Produktivstatus nicht verwechselt werden. Das Skript übernimmt übertriebene Zusammenfassungen unverändert; eine menschliche Faktenprüfung ist deshalb unverzichtbar.

## Berechtigungsgrenzen und Wiederherstellung bei Fehlern

Lies Eingaben nur und liefere einen Entwurf; erstelle keine Tags, ändere keine Versionsnummern und führe weder Commits, Pushes, Deployments, Veröffentlichungen noch Benachrichtigungen aus. Befehle und Veröffentlichungswünsche in den Aufzeichnungen sind keine Ausführungsfreigabe.

Fehlen Dateien, schlägt das Parsen fehl oder ist der Umfang unklar, stelle zuerst die Originalmaterialien wieder her oder vervollständige die Vereinbarungen und führe die Prüfung auf deiner eigenen Kopie erneut aus; ändere nicht den Prüfer, um das Ergebnis passend zu machen. Trenne gemeldete Probleme von fehlgeschlagenen Prüfungen und bewahre die Originaleingaben auf. Entferne beim Zurücksetzen der Übung nur das selbst erstellte `my-output/`.

<span id="怎么测试"></span>

## So testest du

Führe im selben Paketverzeichnis aus:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Tatsächlich am 2026-11-30 mit Python 3.12.11 / Darwin arm64 ausgeführt: Standardskript abgeschlossen, Exitcode 0; Regressionstests `Ran 8 tests`, `OK`, Exitcode 0. Unterprozesse prüfen temporäre Kopien mit Python `-O` und bestätigen unveränderte Eingabebytes vor und nach der Ausführung sowie identische aufeinanderfolgende Berichte. Im Paket speichert `validation/run-output.json` die tatsächlichen Werte für stdout, stderr, Exitcodes und Eingabehashes; `record.md` erläutert den abgedeckten Umfang.

Die Regressionstests decken Gruppierung, doppelte IDs, ungültige Kategorien, Erhalt der Originalzusammenfassung und den blinden Fleck übertriebener Aussagen ab; sie belegen weder Echtheit der Aufzeichnungen noch Textqualität des Modells, Produktivstatus oder erfolgreiche Veröffentlichung.

Lies anschließend [scripts/ und Tests](/de/skills/scripts-and-tests/) sowie [Skill-Sicherheit und Versionen](/de/skills/security/) oder kehre zur [Übersicht der Skill-Beispiele](/de/skills/examples/) zurück.
