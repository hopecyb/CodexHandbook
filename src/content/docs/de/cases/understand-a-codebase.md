---
caseCategory: development
directoryOrder: 60
contentType: case
title: Eine Codebasis verstehen – den Hauptpfad einer Anfrage nachvollziehbar abbilden
description: Erkunde ein synthetisches Python-Projekt mit 20 Dateien ohne Änderungen und überprüfe die Karte von Anfrage zu Antwort anhand von Dateizeilen, Ein- und Ausgaben sowie korrigierenden Gegenbeispielen.
audiences: [developer, beginner]
task: codebase-tour
casePreparation: repository
level: beginner
estimatedMinutes: 60
outputs: [markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Das synthetische Projekt mit 20 Dateien, die Referenzkarte, 3 erforderliche Verweise und 8 Anfragetests wurden lokal geprüft; reale Repositories, Netzwerkbereitstellung und die Erfolgsquote des Modellverständnisses wurden nicht überprüft.
  environment: Darwin / arm64, Python 3.12.11; Offline-Anfragesimulation mit Standardbibliothek, ohne Drittanbieterabhängigkeiten.
  evidence:
    - label: Tatsächliches Ausführungsprotokoll dieser Seite ansehen
      href: "#实际运行记录"
prev:
  link: /de/cases/
  label: Praxisaufgabe auswählen
next:
  link: /de/cases/workflows/explore-plan-execute-verify/
  label: Erkunden – planen – ausführen – überprüfen
assets:
  - path: /downloads/codebase-tour/codebase-tour-1.0.0.zip
    purpose: Synthetisches Projekt mit 20 Dateien, Referenzkarte der Anfragepfade, Skript zur Verweisprüfung und Gegenbeispiele
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: '30b5b78'
translation_status: draft
translated_at: 2026-11-30
---

Wenn du ein Projekt erstmals übernimmst, zeigt dir der Verzeichnisbaum, welche Dateien existieren. Er beweist aber nicht, welche Dateien eine Anfrage durchläuft. An einem synthetischen kleinen Projekt mit 20 Dateien übst du eine Nur-Lese-Erkundung und lieferst eine Karte des Hauptpfads von Anfrage zu Antwort. Andere sollen sie am Code nachprüfen können, statt einer plausibel klingenden Architekturbeschreibung vertrauen zu müssen.

Die Zielgruppe sind Entwicklerinnen und Entwickler, die etwas Python lesen können, das Projekt aber noch nicht kennen. Die 45–75 Minuten sind redaktionell geschätzt und wurden nicht mit Lesenden gemessen. Für die Referenzbefehle brauchst du Python 3.10+. Es werden weder Abhängigkeiten installiert noch Netzwerkverbindungen aufgebaut; du musst auch nicht vorab alle Dateien verstehen.

![Eine Lupe verfolgt den Weg einer kleinen Kugel durch verbundene Module; unverbundene Module daneben bleiben dunkel](/illustrations/de/a1-codebase-path.webp)

## Kleinstes Beispiel

Öffne `examples/complete-workflows/developer/codebase-tour/starter/mini-service/` und führe dort aus:

```sh
printf '%s\n' '{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}' | PYTHONDONTWRITEBYTECODE=1 python3 -m app
```

Dieser Befehl simuliert eine Aufgabenabfrage. Die Eingabe kommt von der Standardeingabe, die Ausgabe ist eine JSON-Zeile. Ihr Inhalt sollte `T01` „Leuchtturm prüfen“ und `T04` „Index ordnen“ enthalten; der fachliche Status `status` ist `200`, der Prozess endet mit `0`. Es werden weder Browser noch lauschender Port oder echter HTTP-Dienst gestartet.

`PYTHONDONTWRITEBYTECODE=1` verhindert, dass Python Bytecode-Caches in das Eingabeprojekt schreibt. „Nur lesen“ bedeutet hier nicht nur, Funktionen unverändert zu lassen, sondern auch keine Konfigurationen zu ergänzen, Abhängigkeiten zu installieren oder temporäre Dateien im Originalprojekt zu erzeugen. Deine Karte kommt nach `my-output/` im Übungspaket, nicht zurück nach `starter/`.

Die kleinste Frage dieser Übung lautet: Warum erhält `team-a` T01 und T04, aber nicht T02 und T03? „Weil die Serviceschicht zuständig ist“ reicht nicht, um eine Änderung anzuleiten. Eine brauchbare Antwort nennt Filterausdruck, Datenquelle, Aufrufer und Ausgabestelle.

## Materialien und Liefervereinbarung

[README der Materialien ansehen](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/developer/codebase-tour/README.md). Du kannst auch das [vollständige Übungspaket v1.0.0 herunterladen (ZIP)](/downloads/codebase-tour/codebase-tour-1.0.0.zip). Anfragen, Aufgabentitel und Module sind synthetische Lehrbeispiele; die Lizenz steht in `LICENSE.md` der Materialien.

```text
codebase-tour/
├── README.md、LICENSE.md、brief.md
├── starter/mini-service/       # Genau 20 Projektdateien
│   ├── app/                   # Einstieg, Routing, Handler, Geschäftslogik, Datenzugriff
│   ├── data/tasks.json
│   ├── tests/test_flow.py
│   └── README.md
├── prompts/01-explore.md、02-map.md、03-verify.md、04-correct.md
├── solution/map.md、wrong-map.md
└── validation/check.py、anchors.json、input-manifest.json、record.md
```

Die Grenze des unbekannten Repositories ist `starter/mini-service/`; verwechsle `solution/` des Lehrmaterials nicht mit der Projektimplementierung. Erstelle zuerst deine eigene Karte und lies erst danach die Referenzlösung. Prüfe vor Befehlen das aktuelle Verzeichnis: Projektbefehle und Prüfbefehle in der Wurzel des Übungspakets unterscheiden sich.

Liefere `my-output/map.md` mit Einstieg, etwa sieben Schritten des Hauptpfads, Dateizeilen, Datenfilterung, Fehlerzweigen, Nebenpfaden und offenen Fragen. Zeilenangaben beziehen sich auf `starter/mini-service/`, etwa `app/router.py:10`. Zeilennummern sind keine Dekoration: Jeder wichtige Übergang muss zu einem tatsächlichen Aufruf oder Import führen.

## Vollständige Übung

### 1. Den Einstieg aus dem Startbefehl ermitteln, nicht aus Verzeichnisnamen erraten

Gib Codex `prompts/01-explore.md` oder diesen kurzen Prompt:

```text
Lies nur starter/mini-service, nicht solution; liste zuerst die 20 Dateien auf.
Ermittle anhand python3 -m app im README den tatsächlichen Einstieg und verfolge die vorgegebene Anfrage bis zur JSON-Antwort.
Nenne zuerst die Lesereihenfolge, dann den Hauptpfad in höchstens 8 Schritten; füge jeder Aufrufkante Datei:Zeile und einen kurzen Codeausschnitt bei.
Ohne sichtbaren Aufruf als offen markieren; keine Verbindungen anhand der Namen handler, memory oder audit ergänzen.
Ändere keinen Quellcode, installiere keine Abhängigkeiten und starte keinen Netzwerkdienst; schreibe die Karte nur nach my-output.
```

Der Startbefehl lautet hier `python3 -m app`. Der Moduleinstieg `app/__main__.py:1` importiert `cli.main`; Zeile 3 führt `raise SystemExit(main())` aus. Dieser Befund bestimmt den Start der Erkundung zuverlässiger als die bloße Existenz einer Datei namens handler.

Lies anschließend `app/cli.py`: Es liest JSON von der Standardeingabe, ruft `parse_request`, dann `dispatch` auf und serialisiert schließlich die Antwort. Eine Funktionsdefinition allein bestätigt keinen Hauptpfad. Prüfe am Aufruf Argumente und Rückgabewerte; sonst verbindet die Karte möglicherweise auch alten Code im selben Verzeichnis.

Verzeichnisse helfen bei der Orientierung, aber du musst nicht schon im ersten Durchgang jede Datei zusammenfassen. Begrenze die Frage auf die vorgegebene Eingabe, verfolge zunächst den tatsächlich ausgeführten Pfad und ergänze dann Fehlerzweige. So verwechselst du seltener „künftig eventuell verwendete Komponenten“ mit „aktuell ausgeführten Komponenten“.

### 2. Eine Karte liefern, deren Kanten einzeln prüfbar sind

Verwende anschließend `prompts/02-map.md`:

```text
Schreibe den Hauptpfad der vorgegebenen Anfrage nach my-output/map.md, ohne das Eingabeprojekt zu ändern.
Decke Einstieg, Parsing, Dispatch, owner-Prüfung, fachliche Filterung, Datenlesen, Antwortverpackung und Serialisierung ab.
Nenne für jede Aufrufkante Datei:Zeile, kurzen Ausschnitt, Eingabe und Ausgabe; höchstens 8 Schritte im Hauptpfad.
Erkläre, warum T01/T04 erhalten und T02/T03 ausgeschlossen werden; beschreibe mindestens zwei Fehlerzweige.
Trenne gelesene Fakten, Schlussfolgerungen und offene Fragen; prüfe, ob legacy_handler und audit tatsächlich aufgerufen werden.
```

Der Referenzhauptpfad umfasst sieben Schritte. Die Tabelle beschreibt keine Verzeichniszuständigkeiten, sondern die Stellen, die diese Anfrage tatsächlich durchläuft:

| Schritt | Belegstelle | Änderung von Eingabe oder Zustand |
|---|---|---|
| Einstieg | `app/__main__.py:3` | Ruft `main()` auf und gibt letztlich den Prozess-Exitcode zurück |
| Parsing | `app/cli.py:11`, `app/http.py:12` | JSON-Text wird zum `Request`-Objekt |
| Dispatch | `app/cli.py:15`, `app/router.py:10` | Nach Pfad- und Methodenprüfung weiter zu `list_tasks` |
| Feldprüfung | `app/handlers/tasks.py:8`, `app/validation.py:5` | owner in query wird auf zwei bekannte Werte begrenzt |
| Datenlesen | `app/services/task_service.py:5`, `app/repositories/memory.py:7` | Aufgabenliste aus der konfigurierten lokalen JSON-Datei lesen |
| Filterung und Projektion | `app/services/task_service.py:6`, `:7` | Andere owner und archivierte Einträge ausschließen, nach ID sortieren und nur id/title behalten |
| Ausgabe | `app/responses.py:2`, `app/cli.py:16` | Status und Inhalt in ein Dictionary verpacken, dann zur Standardausgabe serialisieren |

Trenne insbesondere zwei Rückgabeebenen: `responses.response` gibt ein Python-Dictionary zurück; erst `cli.main` macht daraus eine JSON-Zeichenfolge. „Dictionary zurückgegeben“ als „Netzwerkantwort gesendet“ zu beschreiben würde den tatsächlichen Implementierungsumfang übertreiben.

Die vollständige Referenzkarte `solution/map.md` ergänzt für jeden Schritt Aufrufausschnitte und Quellen. Sie soll nicht wörtlich kopiert werden, sondern die erforderliche Belegdichte zeigen: Andere sollen Argumenten durch die Karte folgen können, statt sich Verbindungen zwischen Modulnamen selbst zusammenzureimen.

### 3. Geschäftsregeln anhand konkreter Datensätze erklären

`data/tasks.json` enthält vier synthetische Aufgaben: T01 und T04 gehören zu `team-a` und sind nicht archiviert; T02 gehört ebenfalls zu `team-a`, ist aber archiviert; T03 gehört zu `team-b` und ist nicht archiviert.

Der entscheidende Ausdruck des Hauptpfads steht in `app/services/task_service.py:6`:

```python
visible = [task for task in tasks if task["owner"] == owner and not task["archived"]]
```

Für diese Anfrage ist `owner` gleich `team-a`. T02 entfällt deshalb wegen Archivierung, T03 wegen des anderen owner. Die nächste Zeile sortiert nach ID und projiziert das Ergebnis auf id/title. „Projektion“ bedeutet hier, nur die für den Aufrufer bestimmten Felder zu behalten, statt alle Originalfelder zurückzugeben.

Obwohl das Datenzugriffsmodul `memory.py` heißt, liest es JSON jedes Mal mit `DATA_FILE.read_text`. `app/config.py:3` bestimmt den Dateipfad. Ein Name ohne Datenbankbezug beweist keine fehlende Datenbank; memory im Namen beweist keinen Cache. Lies die tatsächliche Implementierung.

### 4. Fehlerzweige ergänzen, die den Pfad verändern

Eine reine Erfolgskarte ist ein Anfang, erklärt aber noch keine Ansatzpunkte zur Fehlersuche. In diesem Projekt sind mindestens folgende Fälle zu unterscheiden:

| Eingabe | Entscheidungsstelle im Code | Fachlicher Status / Prozess-Exitcode |
|---|---|---|
| JSON nicht parsebar oder query ist kein Objekt | Ausnahmezweig in `app/cli.py:12` | `400` / `2` |
| owner fehlt oder hat ungültigen Wert | Ausnahmezweig in `app/handlers/tasks.py:9` | `400` / `0` |
| Pfad ist nicht `/tasks` | `app/router.py:6–7` | `404` / `0` |
| `/tasks` verwendet eine andere Methode als GET | `app/router.py:8–9` | `405` / `0` |

Der fachliche Status beschreibt das Anfrageergebnis. Der Prozess-Exitcode beschreibt, ob der Simulator den Befehl entsprechend der Eingabestruktur regulär verarbeitet hat. Behaupte nicht, jede `400` führe zum Exitcode `2`. Auch deshalb beweist „ohne Fehlermeldung ausgeführt“ keinen fachlichen Erfolg.

Fehler beim Datenlesen werden bislang nicht benutzerfreundlich abgefangen. Bei beschädigter Datendatei kann die aktuelle Implementierung mit einer Ausnahme enden. Die Referenzkarte führt das als offene Robustheitsfrage auf, statt einen nicht vorhandenen `500`-Antwort-Handler zu erfinden. Eine beim Verstehen entdeckte Lücke wird dokumentiert, nicht nebenbei in dieser Aufgabe refaktoriert.

## Fehlerbeispiel und bessere Formulierung

`solution/wrong-map.md` ist ein vom Autor entworfenes Gegenbeispiel, kein tatsächlicher Modelldialog:

> Der Befehl geht zuerst in legacy_handler und schreibt dann über audit Protokolle; memory liest Aufgaben aus der Datenbank, router gibt Aufgaben aller owner zurück.

Das Problem ist nicht mangelnde Ausführlichkeit, sondern fehlende Quellcodebelege für die zentralen Verbindungen. `legacy_handler.py` definiert einen alten Handler, doch `router.py` importiert `handlers.tasks.list_tasks`. `audit.py` enthält eine Formatierungsfunktion, ist aber nicht in den aktuellen Hauptpfad eingebunden. Auch eine Datenbankverbindung ist im Quellcode nicht zu finden.

| Falsche Aussage | Zu prüfender Beleg | Korrektur |
|---|---|---|
| legacy_handler ist der Einstieg | Imports und Aufrufe in `__main__.py` und `cli.py` | Der Einstieg ruft `cli.main` auf |
| Jede Anfrage erzeugt ein Audit-Protokoll | Definition von audit und Verweise im Projekt | Datei existiert, wird im aktuellen Hauptpfad aber nicht aufgerufen |
| memory liest eine Datenbank | `repositories/memory.py:7` und `config.py:3` | Tatsächlich wird lokales JSON gelesen |
| Aufgaben aller owner werden zurückgegeben | `services/task_service.py:6` | Gleichzeitig nach owner und archived filtern |

Der Korrekturprompt steht in `prompts/04-correct.md`. Entscheidend ist die Rückkehr zu Aufrufbelegen, nicht eine weitere freie Modellinterpretation:

```text
Diese Karte verwechselt Dateinamen mit Ausführungsbeziehungen. Verfolge ab app/__main__.py erneut die tatsächlichen Aufrufe.
Suche einzeln Belege für die vier Behauptungen legacy_handler, audit, Datenbank und „alle owner“.
Gib „alte Aussage / Datei:Zeile und kurzer Ausschnitt / Korrektur“ aus; ziehe unbelegte Aussagen zurück oder markiere sie als offen.
Schreibe nur my-output/map.md neu; ergänze keinen Quellcode, um die alte Karte wahr zu machen, und behalte das Fehlerbeispiel.
```

„Unnütze Dateien“ zu löschen wäre eine eigene Änderungsaufgabe. Hier sollst du lediglich erklären, dass dieser Pfad sie nicht durchläuft. Aus einem fehlenden Aufruf bei einer Anfrage folgt nicht, dass sie für alle künftigen Zwecke bedeutungslos sind.

## Überprüfung

Prüfe zuerst drei konkrete Zeilenstellen, statt Codex allgemein zu fragen: „Stimmt diese Karte?“

1. Öffne `app/__main__.py:3`, prüfe `raise SystemExit(main())` und bestätige darüber den Import von main aus `cli`. Das prüft Einstieg und Ursprung des Prozess-Exitcodes.
2. Öffne `app/router.py:10`, prüfe `return list_tasks(request)` und bestätige als Importziel `handlers.tasks`. Das prüft eine tatsächliche Aufrufkante der Karte.
3. Öffne `app/services/task_service.py:6`, prüfe die vollständige verknüpfte Bedingung, die Datenquelle in Zeile 5 und die Rückgabeprojektion in Zeile 7. Das prüft die Filterregel, nicht bloß Funktionsnamen.

Verwende `prompts/03-verify.md` und führe in `starter/mini-service/` aus:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Die 8 Tests decken den Erfolgspfad für team-a, team-b, fehlenden owner, unbekannten owner, zusätzliche Abfragefelder, Routing- und Methodenfehler, ungültiges JSON und ungültige Anfragestruktur ab. Routing und Methode werden in einem Test mit je einer Anfrage geprüft; Testanzahl und Anfrageanzahl sind nicht identisch.

Kehre zur Wurzel des Übungspakets zurück und führe aus:

```sh
python3 validation/check.py
python3 validation/check.py --map my-output/map.md
```

Der erste Befehl prüft die Referenzkarte. Der zweite prüft, ob deine Karte drei erforderliche Anker und Codeausschnitte enthält und alle erkannten Zeilenverweise innerhalb der Dateien liegen. Außerdem führt er feste Anfrage und Tests erneut aus und prüft die Hashes von 20 Dateien.

Dieser Prüfer beurteilt kein natürlichsprachliches Verständnis. Er beweist nicht, dass ein Pfeil zwischen zwei korrekten Verweisen richtig ist, und entdeckt nicht jede falsche Aussage ohne Verweis. Auch bei Erfolg musst du Aufrufstellen Kante für Kante manuell lesen und unbelegte Aussagen über „Cache, Authentifizierung, Bereitstellung“ in den offenen Teil verschieben.

## Wiederherstellung bei Fehlern

| Symptom | Zuerst prüfen | Nächster Schritt |
|---|---|---|
| `No module named app` | Bist du in `starter/mini-service/`? | Arbeitsverzeichnis korrigieren, nicht zuerst Drittanbieterpakete installieren |
| `400`, aber Exitcode `0` | Fachlicher Feldfehler oder JSON-Strukturfehler? | Handler-Zweige vergleichen, Exitcodes nicht eigenmächtig ändern |
| Zeilenangaben passen nicht | Andere Version oder gleichnamige Datei in anderem Verzeichnis gelesen? | Mitgelieferten Quellcode neu lokalisieren und eigene Karte aktualisieren |
| Eingabehashes geändert | Quellcode geändert, Dateien ergänzt oder Caches erzeugt? | Diff vergleichen, selbst erzeugte Dateien aus der Übungskopie entfernen und Originalmaterialien erneut lesen |
| Falsche Karte fällt durch Prüfung | Fehlen Einstieg-, Routing- oder Filteranker? | Mit Korrekturprompt erneut verfolgen, nicht mechanisch drei Codeblöcke in die Antwort kopieren |
| Ausnahme nach Beschädigung der Datendatei | Gibt es tatsächlich eine Ausnahmebehandlung? | Als unbehandelten Zweig dokumentieren, keinen Wiederherstellungsmechanismus erfinden |

Ist die Karte selbst falsch, bewahre vorige Version und Korrekturprotokoll auf und zeichne sie als neues Ergebnis neu; das Quellprojekt bleibt unverändert. Wurde es versehentlich geändert, prüfe zunächst den Diff und stelle die Übungsdateien aus einer sauberen Materialkopie wieder her. Verwende keinen repositoryweiten Reset, der andere Arbeit betreffen könnte.

<span id="实际运行记录"></span>

## Tatsächliches Ausführungsprotokoll

Am 2026-11-30 wurden unter Darwin / arm64 und Python 3.12.11 eine gültige Anfrage, 8 unittest-Tests und die unabhängige Prüfung tatsächlich ausgeführt. Die Referenzprüfung gab aus:

```text
result: PASS (20 files; 3 anchors; 32 citations in range; 8 tests; source hashes unchanged)
```

Der Prozess endete mit `0`. Die gültige Anfrage lieferte T01 und T04; die Hashes der 20 Eingabeprojektdateien waren vor und nach dem Lauf identisch. Ausführungsprotokoll und maschinell erfasste Ausgaben stehen in `validation/record.md` und `validation/run-output.json` der Materialien.

Die drei Schlüsselzeilen der Referenzkarte und benachbarte Aufrufe wurden mit dem Quellcode abgeglichen. Das Gegenbeispiel dient der didaktischen Korrektur und stellt keinen tatsächlichen Modellfehler dar. Netzwerkserver, Datenbanken, Nebenläufigkeit, reale Identitätsprüfung und Abschlussquote gewöhnlicher Lesender wurden nicht getestet. Ein erfolgreicher Skriptlauf ersetzt diese Aussagen nicht.

## Abschlusskriterien und nächste Schritte

- Die Karte beginnt am tatsächlichen Ausführungseinstieg; jede wichtige Aufrufkante hat eine nachprüfbare Position.
- Zwei beibehaltene und zwei ausgeschlossene Datensätze sind erklärbar; fachlicher Status und Prozess-Exitcode bleiben getrennt.
- Nebenpfade sind ausdrücklich als nicht durchlaufen markiert; Dateinamen gelten nicht als Ausführungsbelege.
- Drei Verweise, eine erfolgreiche Anfrage und Fehlerzweige wurden geprüft; Eingabehashes sind unverändert.
- Gelesene Fakten, tatsächliche Ausführungen, Schlussfolgerungen und offene Fragen sind getrennt; Systemfähigkeiten werden nicht erfunden.

Bewahre dein `map.md` auf. Aktualisiere vor der nächsten Änderung die betroffenen Pfade und grenze dann eine überprüfbare Änderung ein. Lies weiter unter [Verstehensvorlage](/de/prompts/templates/understand/) oder [Erkunden – planen – ausführen – überprüfen](/de/cases/workflows/explore-plan-execute-verify/). Die Karte dient als Planungsbeleg, nicht als Vorwand, die Erkundung zu überspringen und direkt Code zu ändern.
