---
caseCategory: team
directoryOrder: 110
contentType: case
title: Tagesberichte automatisieren – vom Offline-Snapshot zum überprüfbaren Bericht
description: Übe die Automatisierung von Tagesberichten mit synthetischen Commit-, CI- und PR-Snapshots, Referenzimplementierung, leeren Daten, beschädigten Zeitstempeln, unabhängiger Prüfung und Wiederherstellung.
audiences: [team, developer]
task: daily-report
casePreparation: repository
level: beginner
estimatedMinutes: 75
outputs: [markdown, python]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Python-Referenzimplementierung und unabhängige Prüfung wurden tatsächlich ausgeführt, einschließlich 19 CLI-Fällen und Eingabehashes; geprüft wurden nur synthetische Offline-Materialien, nicht reale Plattformanbindung, zeitgesteuerte Ausführung oder die Bedienung durch gewöhnliche Lesende.
  environment: Darwin / arm64, Python 3.12.11; nur Standardbibliothek, ohne Netzwerk und Drittanbieterabhängigkeiten.
  evidence:
    - label: Tatsächliches Ausführungsprotokoll dieser Seite ansehen
      href: "#实际运行记录"
prev:
  link: /de/cases/
  label: Praxisaufgabe auswählen
next:
  link: /de/skills/examples/automation-skill/
  label: Einen Automatisierungs-Skill daraus entwickeln
assets:
  - path: /downloads/daily-report/daily-report-1.0.0.zip
    purpose: Offline-Snapshot, Referenzskript für Tagesberichte, Prüfskript und Fehlerbeispiele
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: '93c71a3'
translation_status: draft
translated_at: 2026-11-30
---

Diese Seite behandelt wiederkehrende Arbeit: täglich aus Commits, kontinuierlicher Integration (CI, automatisch ausgeführten Prüfabläufen) und Pull Requests (PR) einen Bericht erstellen, ohne „keine Datensätze“ als „alles in Ordnung“ auszugeben. Danach kannst du einen Markdown-Tagesbericht mit Quellen- und Auswertungsgrundlage liefern und dasselbe Skript bei fehlerhaften Eingaben eindeutig anhalten lassen.

Die Übung verwendet das fiktive Repository `sample-lantern`, liest nicht das aktuelle Handbuch-Repository und benötigt kein reales Plattformkonto. Die geschätzten 60–90 Minuten sind eine redaktionelle Angabe und wurden nicht mit Lesenden gemessen. Wer Terminalbefehle ausführen kann, kann beginnen; die Referenzimplementierung benötigt Python 3.10+, aber keine Drittanbieterpakete.

![Drei Gruppen von Datensätzen fließen durch einen Trichter mit Kontrolltor zu einem Bericht; auffällige Datensätze warten außerhalb auf Prüfung](/illustrations/de/a1-daily-report-gate.webp)

## Kleinstes Beispiel

Betrachte zuerst den Zusammenhang zwischen vollständiger Eingabe und Ausgabe, bevor du einen täglichen Lauf einrichtest. Öffne `examples/complete-workflows/team/daily-report/` im Repository; alle folgenden Befehle werden dort ausgeführt:

```sh
python3 scripts/generate-daily.py starter/snapshot.json
```

Der Befehl schreibt Markdown auf die Standardausgabe, also dorthin, wo das Terminal Ergebnisse anzeigt. Er speichert keine Datei automatisch. Die entscheidenden Zeilen der regulären Ausgabe lauten:

```text
提交数：2
运行数：2；成功：1；失败：1；待定：0
开放数：2
```

Hier ist ein CI-Lauf fehlgeschlagen, der Generator endet trotzdem mit Exitcode `0`: Er hat den Fehlerstatus erfolgreich gemeldet. Das bedeutet nicht, dass alle Tests bestanden haben. Eingabe, Berichtserzeugung und Projektprüfungen sind drei verschiedene Ebenen; fasse sie nicht unter einem gemeinsamen „Erfolg“ zusammen.

Ein Live-Datensammler gehört noch nicht zur Übung. Ein „Repository-Snapshot“ ist hier eine JSON-Datei mit den zu einem festen Zeitpunkt sichtbaren Commits, CI-Läufen und PR-Zuständen. Sie wird synthetisch per Skript erzeugt und ist kein Ergebnis von `git log`. So lassen sich dieselben Grenzfälle mit jeder Kopie derselben Materialversion reproduzieren.

## Materialien und Liefervereinbarung

[README der Materialien ansehen](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/team/daily-report/README.md). Du kannst auch das [vollständige Übungspaket v1.0.0 herunterladen (ZIP)](/downloads/daily-report/daily-report-1.0.0.zip). Verwechsle die folgenden Repository-Pfade nicht mit internen Seiten im Browser.

```text
daily-report/
├── README.md、LICENSE.md、brief.md
├── starter/
│   ├── snapshot.json、data-dictionary.md
│   └── failures/empty.json、bad-timestamp.json
├── prompts/01-explore.md、02-implement.md、03-accept.md
├── scripts/make-fixtures.py、generate-daily.py
├── solution/daily.md、empty.md
└── validation/check.py、input-manifest.json、record.md
```

`brief.md` ist die Aufgabenbeschreibung, `starter/` enthält die Originaleingaben. `prompts/` trennt Erkundung, Implementierung und Abnahme; `solution/` enthält statische Referenzausgaben, `validation/` die unabhängige Prüfung und tatsächliche Belege. Das Verzeichnis bewahrt auch Diffs vor und nach der Bearbeitung sowie Rollback-Selbstprüfmaterialien auf; siehe README. Diese sind keine Laufzeitabhängigkeiten des Tagesberichts.

Schreibe während der Übung eigene Implementierung und Berichte ausschließlich nach `my-output/`; die Referenzmaterialien bleiben unverändert. Alle Demonstrationseingaben sind synthetisch; die Lizenz steht in `LICENSE.md`. Echte Repository-Historien, Arbeitsprotokolle oder Plattform-Zugangsdaten brauchst du nicht hineinzukopieren.

## Vollständige Übung

### 1. Zuerst die Eingaben erkunden und klären, was der Tagesbericht zählt

Gib Codex diesen Prompt und lass es zunächst die Materialien lesen, statt sofort Code zu schreiben:

```text
Lies brief.md, starter/data-dictionary.md und starter/snapshot.json.
Sieh scripts und solution zunächst nicht an. Liste Eingabepfade, Felder, Zeitfenster und eingeschlossene/ausgeschlossene IDs auf.
Unterscheide zeitliche Filterung für Commits und CI von der Snapshot-Grundlage für PRs.
Erkläre die Behandlung leerer Arrays, fehlender Dateien und ungültiger Zeitstempel.
Nenne Ausgabeabschnitte und Exitcodes; errate keine im Snapshot fehlenden Ursachen von CI-Fehlern.
```

Das Snapshot-Zeitfenster reicht von `2026-11-29T09:00:00+08:00` bis `2026-11-30T09:00:00+08:00` in Pekinger Zeit. Es ist links geschlossen und rechts offen: Der Startzeitpunkt gehört dazu, der Endzeitpunkt nicht. Bei aufeinanderfolgenden Berichten wird ein Commit an der oberen Grenze so nicht doppelt gezählt.

| Daten | Aufnahmebedingung | Ergebnis des festen Beispiels |
|---|---|---|
| Commits | Commitzeit liegt im Fenster | `a100001`, `a100002`, insgesamt 2 |
| CI | Laufzeitpunkt liegt im Fenster; jeden Lauf einzeln zählen | `ci-101` erfolgreich, `ci-102` fehlgeschlagen |
| PR | Beim Snapshot `state=open`, einschließlich Entwürfen | 21 wartet auf Review, 22 ist Entwurf, insgesamt 2 |

`a100003` liegt eine Sekunde vor dem Start; `a100004` liegt genau am Ende. Beide werden ausgeschlossen. `ci-100` liegt vor dem Fenster; sein Erfolg darf den Fehler innerhalb des Fensters nicht ersetzen. PR 20 ist geschlossen und erscheint nicht in der offenen Liste.

PRs besitzen kein Erstellungszeitfeld. Der Bericht darf deshalb nur „aktuell offen“ sagen, nicht „heute zwei neue PRs“. Ebenso enthält der CI-Snapshot weder Logs noch Dauer oder Commit-Zuordnung; Aussagen wie „Codequalitätsprobleme verursachten den Fehlschlag“ oder „dieser Commit hat die Tests bestanden“ sind nicht zulässig. Datenlücken bleiben sichtbar, statt sie mit flüssiger Erzählung zu füllen.

### 2. Auswertungsregeln in ein wiederholbar ausführbares Programm überführen

Verwende nach Bestätigung der Regeln `prompts/02-implement.md`. Die Kernanforderungen kannst du so kopieren:

```text
Implementiere mit ausschließlich der Python-Standardbibliothek einen Tagesberichtsgenerator in my-output/generate-daily.py.
Schnittstelle: python3 my-output/generate-daily.py starter/snapshot.json.
Prüfe zuerst sämtliche Felder, Typen, eindeutigen IDs und Zeiten mit Zeitzone; filtere dann im links geschlossenen, rechts offenen Fenster.
stdout liefert Markdown mit festen Abschnitten, stderr Diagnosen; bei Formatfehlern keinen halben Bericht ausgeben.
Exitcode 0: Erfolg, auch leere Arrays; 1: Eingabe fehlt oder ist unlesbar; 2: Kodierungs-/JSON-/Struktur-/Zeitfehler.
Sortiere stabil und bewahre CI failure, PR-Entwürfe und Angaben zur Datenquelle.
Ändere weder Eingaben noch Referenzantwort oder Prüfer; führe git nicht aus, greife nicht aufs Netzwerk zu und sende keine Nachrichten.
```

Die Referenzimplementierung steht in `scripts/generate-daily.py`. Nicht das Modell interpretiert täglich die Daten neu; deterministischer Code übernimmt bereits bestätigte Regeln. Bei identischer Eingabe sollten die Ausgabebytes identisch sein, damit Vergleiche und unerwartete Änderungen leicht erkennbar bleiben.

Die Validierung erfolgt vor der Filterung. Auch ein beschädigter Zeitstempel außerhalb des Fensters führt zu einem Formatfehler. Er darf nicht zuerst verworfen werden, um dann Vollständigkeit vorzutäuschen. Zeiten müssen eine Zeitzone und Sekundenpräzision haben; auch das Datum selbst muss gültig sein. Das Programm akzeptiert eine äquivalente UTC-Schreibweise, errät aber kein „gestern um neun“ ohne Zeitzone.

Textfelder müssen nicht leer und einzeilig sein. Markdown-Sonderzeichen werden maskiert, damit Überschriften nicht versehentlich zu Links oder Tabellen werden. Felder der obersten Ebene und jeder Zeile müssen genau dem Wörterbuch entsprechen. Bei einer Weiterentwicklung der Felder sind zuerst Version und Tests anzupassen, statt neue Felder stillschweigend wegzulassen.

### 3. Den Referenzbericht vergleichen, nicht nur eine Gesamtzahl

Die Referenzantwort `solution/daily.md` enthält fünf Teile: Quelle und Zeitfenster, Änderungen, CI, offene PRs und offene Aufgaben. Letztere verlangen nur, die Logs von `ci-102` manuell zu prüfen, und halten fest, dass der Snapshot die Fehlerursache nicht enthält. Sie behaupten weder eine Eingrenzung noch eine Behebung.

Speichere deine Ausgabe in einem getrennten Verzeichnis:

```sh
mkdir -p my-output
python3 my-output/generate-daily.py starter/snapshot.json > my-output/daily.md
```

Möchtest du zuerst die Referenzimplementierung nachvollziehen, ersetze das Programm im zweiten Befehl durch `scripts/generate-daily.py`. Überschreibe `solution/daily.md` nicht: Sonst vermischst du eigenes Ergebnis und Referenzantwort und verlierst die Vergleichsbasis.

Beachte: `>` im Terminal erstellt oder leert die Ausgabedatei zuerst. Obwohl der Generator keinen halben Text ausgibt, kann ein fehlgeschlagener Befehl eine leere Datei zurücklassen. Diese Umleitung eignet sich daher für das Übungsverzeichnis, nicht zum direkten Überschreiben eines veröffentlichten Tagesberichts. Im produktiven Ablauf prüfst du zuerst temporäres Ergebnis und Exitcode und bestätigst dann manuell, ob die veröffentlichte Version ersetzt werden soll.

## Fehlerbeispiele und bessere Formulierungen

### Gegenbeispiel 1: Leere Daten werden zu „Heute alle Tests bestanden“

`starter/failures/empty.json` behält Repository-Name und gültiges Zeitfenster bei, enthält aber drei leere Arrays. Das ist ein didaktisch entworfener Fehlerfall, kein tatsächlicher Modelldialog. Die Eingabe ist gültig; der Generator sollte mit `0` enden, alle drei Anzahlen als null melden und festhalten: „Keine CI-Datensätze; daraus folgt kein Bestehen der Tests.“

```sh
python3 scripts/generate-daily.py starter/failures/empty.json
```

Falsch wäre Exitcode `1` oder das Kopieren gestriger Commits und Testaussagen, damit der Bericht gefüllt aussieht. Ersteres verwechselt fehlende Aktivität mit fehlender Eingabe, Letzteres erzeugt nicht existierende Arbeitsnachweise.

Korrekturprompt:

```text
Leere Arrays zeigen nur, dass der aktuelle Snapshot keine Datensätze enthält; sie beweisen weder bestandene Tests noch einen ordnungsgemäßen Dienst.
Behalte das ursprüngliche Fenster, gib Nullzählungen und den Hinweis auf fehlende Datensätze aus; verwende keine Einträge der Vorperiode.
Führe die Vollständigkeit der Eingabe als manuell zu bestätigenden Punkt auf und ergänze keine unbelegten Fortschritte.
```

Prüfe zur Wiederherstellung zuerst, ob der Export tatsächlich keine Aktivität erfasst hat. Fehlen Quelldaten, muss die Erfassung die Datei neu bereitstellen; der Generator ergänzt nichts aus dem Nichts. Ersetze `empty.json` nicht einfach durch einen Snapshot eines anderen Datums, nur um den Bericht zu füllen.

### Gegenbeispiel 2: Ein beschädigter Zeitstempel wird als heutiger Vormittag erraten

`starter/failures/bad-timestamp.json` ändert eine Zeitangabe in `昨日九点�`. Erwartet werden Exitcode `2`, leere Standardausgabe und `ERROR format: invalid snapshot` auf der Standardfehlerausgabe.

```sh
python3 scripts/generate-daily.py starter/failures/bad-timestamp.json
```

Falsch wäre, den beschädigten Datensatz zu löschen und weiterzuberichten oder anhand der aktuellen Computerzeitzone eine Zeit zu erraten. So könnte ein Commit eine Fenstergrenze überschreiten, ohne dass Lesende die stillschweigende Datenreparatur erkennen.

Korrekturprompt:

```text
Errate und lösche keine ungültigen Zeitstempel; nenne das fehlerhafte Feld und stoppe die Erzeugung.
Prüfe an der Datenquelle Kodierung, Originalzeit und Zeitzone und stelle dann eine neue Snapshot-Datei bereit.
Bewahre Fehlerbeispiele und Originalmaterialien im Übungsverzeichnis auf; gib ein geändertes Beispiel nicht als Originaleingabe aus.
```

Für die Wiederaufnahme der Übung kannst du den gültigen `starter/snapshot.json` erneut wählen. Zur Reproduktion der Materialerzeugung führe `python3 scripts/make-fixtures.py --output my-output/regenerated` in einem temporären Verzeichnis aus. Der Befehl erzeugt drei Dateien und ruft Git nicht auf. Nutze das Neuerzeugen von Fehlerfällen nicht, um tatsächliche Erfassungsfehler zu verdecken.

## Überprüfung

Gib Codex `prompts/03-accept.md` und führe die unabhängige Prüfung tatsächlich aus:

```sh
python3 validation/check.py
python3 validation/check.py --program my-output/generate-daily.py --report my-output/daily.md
```

Der erste Befehl prüft die mitgelieferte Referenzimplementierung und ihre Ergebnisse, der zweite deine Implementierung. Bei Erfolg erscheint `result: PASS (19 CLI cases; fixture regeneration; input hashes unchanged)`, Exitcode `0`. Lies bei Fehlern die Diagnose und repariere nur deine Implementierung, statt Originaleingaben oder Referenzantwort an die Prüfung anzupassen.

Der Prüfer importiert keine Statistikfunktionen des Generators: Er prüft anhand der ID-Liste des festen fixture unabhängig, welche Einträge einbezogen werden, und vergleicht vollständiges Markdown, Exitcodes, Standardfehlerausgabe und Eingabehashes. Die 19 Kommandozeilenfälle umfassen reguläre und leere Daten, fehlende Datei, beschädigte Zeichen, ungültiges JSON, falsche Kodierung, doppelte IDs, ungültigen CI-Status, falschen Entwurfstyp, ungültiges Fenster, äquivalente UTC-Untergrenze und Textmaskierung.

Prüfe weiterhin drei Punkte manuell: Die Untergrenze `a100001` ist tatsächlich enthalten, die Obergrenze `a100004` tatsächlich ausgeschlossen und PR 22 ein offener Entwurf, nicht zusammengeführt. Prüfe den Bericht anschließend Satz für Satz auf erfundene Arbeitsbewertungen, Fehlerursachen oder Zuständigkeiten. Eine bestandene Prüfung des festen Beispiels bedeutet nicht, dass der Generator beliebige Unternehmensexportformate unterstützt.

## Wiederherstellung bei Fehlern

| Symptom | Zuerst prüfen | Wiederherstellung |
|---|---|---|
| Exitcode `1` | Übungswurzel als aktuelles Verzeichnis, Eingabe lesbar? | Originaldatei finden und Pfad korrigieren; Modell keine „ähnlichen“ Daten rekonstruieren lassen |
| Exitcode `2` | JSON, Kodierung, Feldtypen, Zeitformat | Fehlerdatei bewahren, Problem in Kopie eingrenzen, an der Quelle neu exportieren |
| Leere Arrays, Exitcode `0` | Tatsächlich keine Datensätze, Erfassung vollständig? | Nullzählungen und offene Vollständigkeitsprüfung behalten, kein pauschales Alles-grün-Urteil |
| Ein Eintrag zu viel | Wurde die obere Grenze eingeschlossen? | Filter gemäß Wörterbuch korrigieren und Grenzfälle erneut ausführen |
| PR als heute neu bezeichnet | Snapshot-Grundlage ignoriert? | In „zum Snapshot-Zeitpunkt offen“ ändern, keine Zeitfelder erfinden |
| Prüfbericht fehlt oder ist inkonsistent | Hat ein fehlgeschlagener Befehl eine leere Datei hinterlassen? | Zuerst Exitcode prüfen, dann eigene Ausgabe neu erzeugen |

Bewahre beim Zurücksetzen eines Tagesberichts die vorige bereits geprüfte Fassung auf; ersetze sie nicht durch eine leere Datei oder ein unfertiges Ergebnis. Der Referenzgenerator enthält keine Veröffentlichungs-, Sende- oder Löschschritte. Wiederherstellung betrifft in dieser Übung deshalb hauptsächlich deine Ausgaben, kein Geschäftssystem.

<span id="实际运行记录"></span>

## Tatsächliches Ausführungsprotokoll

Am 2026-11-30 unter Darwin / arm64 und Python 3.12.11 tatsächlich ausgeführt:

| Befehl (Übungsverzeichnis) | Ergebnis |
|---|---|
| `python3 scripts/make-fixtures.py` | `fixtures: 3 written`, Exitcode `0` |
| `python3 scripts/generate-daily.py starter/snapshot.json` | Identisch mit `solution/daily.md`, 2 / 2 / 2, Exitcode `0` |
| `python3 scripts/generate-daily.py starter/failures/empty.json` | Identisch mit `solution/empty.md`, Nullzählungen, Exitcode `0` |
| `python3 validation/check.py` | 19 Fälle bestanden, Eingabehashes unverändert, Exitcode `0` |

Vollständige Befehle, Standardausgabe und Fehlerausgabe stehen in `validation/record.md` und `validation/run-output.json` der Materialien. Das sind lokale Selbstprüfungen der Skripte durch den Autor, keine Bewertung der Genauigkeit von Codex-Antworten. Reale Plattformen, Nachrichtenversand, Scheduler und Zeitaufwand von Lesenden wurden ebenfalls nicht praktisch getestet.

## Abschlusskriterien und nächste Schritte

- Original-Snapshot-Hashes unverändert; Ausgabe enthält Fenster, Quellen und die drei Auswertungsgrundlagen.
- Reguläre, leere und beschädigte Beispiele enden wie vereinbart, ohne Daten zu erraten oder zu ergänzen.
- Vollständiger Bericht stimmt mit unabhängiger Prüfung überein; drei Grenzfakten manuell stichprobenartig geprüft.
- Tatsächliche Ausführung und ungeprüfte Teile getrennt dokumentiert; erfolgreiche Berichtserzeugung wird nicht als vollständig grünes Projekt dargestellt.

Sobald der Ablauf stabil ist, nutze das [Beispiel für einen Automatisierungs-Skill](/de/skills/examples/automation-skill/), um Eingabevertrag, Skripteinstieg, Prüfbefehl und Wiederherstellung festzuhalten. Ein Skill ist hier eine wiederverwendbare Arbeitsanweisung; er macht fehlende Daten nicht von selbst richtig.

Wenn du zeitgesteuert ausführen möchtest, lies [Zeitgesteuerte Aufgaben](/de/skills/automations/scheduled-tasks/) und bestätige tatsächliche Laufzeitumgebung, Datenquellen, Zeitzone, Fehlerbehandlung und menschliche Prüfung erneut. Dieses Beispiel richtet keine zeitgesteuerten Aufgaben ein. Beweise zuerst einen zuverlässigen manuellen Lauf und entscheide dann über Erfassung, Speicherung und Veröffentlichung, damit derselbe Fehler nicht täglich automatisch wiederholt wird.
