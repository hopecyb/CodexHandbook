---
title: Von anderen Werkzeugen zu Codex migrieren
description: Vergleiche Regeln, Berechtigungen, Erweiterungen und Aufgabenkonzepte von Claude Code, Cursor, GitHub Copilot und Gemini CLI und migriere sie mit einzelner Abnahme.
contentType: reference
audiences: [developer, team]
level: beginner
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Die offiziellen Beschreibungen der Regeldateien der vier Quellwerkzeuge und von Codex wurden geprüft. Berechtigungen, Erweiterungen und Aufgaben werden nur konzeptionell zugeordnet; verlustfreie Konfigurations- oder Verlaufskompatibilität wird nicht zugesagt. Die drei Smoke-Tests sind entworfene Beispiele und wurden weder in Clients noch in echten Konten ausgeführt.
  evidence:
    - label: Codex-Projektanweisungen
      href: https://learn.chatgpt.com/docs/agent-configuration/agents-md
    - label: Claude Code – Projektgedächtnis und Anweisungen
      href: https://code.claude.com/docs/en/memory
    - label: Cursor Rules
      href: https://cursor.com/docs/rules
    - label: GitHub Copilot – Repository-Anweisungen
      href: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
    - label: Gemini CLI – Kontextdateien
      href: https://geminicli.com/docs/cli/gemini-md/
sidebar:
  order: 25
locale: de
source_locale: zh-CN
source_revision: '65e6941'
translation_status: draft
translated_at: 2026-11-30
---

Bei der Migration geht es darum, Projektkonventionen und überprüfbare Arbeitsweisen zu bewahren, nicht sämtliche Einstellungen des alten Werkzeugs umzubenennen. Diese Seite hilft dir zu unterscheiden, was übertragbar ist, was neu entworfen werden muss und was nicht dasselbe Objekt ist. Die vier Werkzeuge eignen sich für unterschiedliche Arbeitsumgebungen; diese Seite erstellt keine Rangliste.

Für die offiziellen Importzugänge von Claude Code oder Cursor folge direkt [Client auswählen: von anderen Agenten importieren](/de/guide/choose-your-client/#agent-import). Dort findest du Übungen in Kopien, Importgrenzen und Wiederherstellungsschritte. Hier wird die Oberflächenanleitung nicht wiederholt und kein gleicher Importzugang für Copilot oder Gemini CLI unterstellt.

![Vier unterschiedlich geformte Werkzeugkästen geben je eine Regelkarte ab, die nach einer Prüfung in einen neuen Ordner gelangt; Schlüssel und alte Teile bleiben in den ursprünglichen Kästen](/illustrations/de/e-migration-checkpoint.webp)

## Zuerst drei Arten der Zuordnung verstehen

| Kennzeichnung | Bedeutung auf dieser Seite | Was sie nicht bedeutet |
|---|---|---|
| **Geprüfte Entsprechung** | Offizielle Quellen bestätigen jeweils einen Zweck, etwa Projektdateien für dauerhafte Konventionen; geprüft wurde die Dokumentation | Dateiformat, Priorität, automatischer Import oder Modellverhalten müssen nicht identisch sein |
| **Nur näherungsweise Entsprechung** | Das gelöste Problem ist vergleichbar, muss aber in Codex neu eingerichtet und abgenommen werden | Alte Konfigurationen lassen sich nicht automatisch kopieren, gleichnamige Erweiterungen nicht automatisch ausführen |
| **Keine Entsprechung** | Ein konkreter Wert oder ein Objekt besitzt kein produktübergreifendes Eins-zu-eins-Äquivalent, etwa Kontokontingent, Zugangsdaten oder Sitzungs-ID | Das bedeutet weder, dass ähnliche Funktionen fehlen, noch dass kein unterstützter Importweg existiert |

Diese Seite enthält keine produktübergreifenden Client-Lauftests. Fakten zu Regeldateien beruhen auf den offiziellen Quellen der jeweiligen Zeilen. Für Versionen, Berechtigungsoptionen, Erweiterungen und Sitzungsdetails anderer Produkte lies deren offizielle Dokumentation.

## Regeldateien: Inhalte übertragen, nicht Lademechanismen kopieren

Geprüft wird der Zweck „Projektanweisungen aufnehmen“, keine verlustfreie Formatkonvertierung.

| Quelle | Geprüfte Entsprechung | Nur näherungsweise entsprechende Aspekte | Migrationsschritt |
|---|---|---|---|
| Claude Code | `CLAUDE.md` kann Projektkonventionen aufnehmen → Codex `AGENTS.md` ebenfalls | Dateierkennung, Verweise, Gedächtnis und Geltungsbereiche lassen sich nicht durch Umbenennen ableiten | Eine stabile Konvention in die Zielregeln übernehmen und Konflikte prüfen; [offizielle Claude-Code-Beschreibung](https://code.claude.com/docs/en/memory) |
| Cursor | `.mdc`-Projektregeln in `.cursor/rules` → Projektkonventionen in `AGENTS.md` | Regelmetadaten, Pfadabgleich und Auslöser entsprechen nicht dem Verzeichnisgeltungsbereich von Codex | Regeltext und Auslösebedingungen trennen, dann zwischen Anweisungen im Wurzel- oder Unterverzeichnis entscheiden; [offizielle Cursor-Beschreibung](https://cursor.com/docs/rules) |
| GitHub Copilot | Repository-Anweisungen in `.github/copilot-instructions.md` → Repository-Konventionen in `AGENTS.md` | Pfadspezifische Anweisungen und Unterstützung verschiedener Zugänge lassen sich nicht unverändert übernehmen | Tatsächlich verwendeten Copilot-Zugang bestimmen, Geltungsbereich prüfen und Regeln einzeln ordnen; [offizielle GitHub-Beschreibung](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) |
| Gemini CLI | `GEMINI.md` liefert Projektkontext → `AGENTS.md` liefert Projektanleitung | Hierarchisches Laden, Import und Aktualisierung werden nicht durch Namensersetzung übernommen | Testbefehle, Tabubereiche und Abschlussbedingungen extrahieren; ungeeignete Pfade und Befehle nicht kopieren; [offizielle Gemini-CLI-Beschreibung](https://geminicli.com/docs/cli/gemini-md/) |

Für Codex gilt die [offizielle AGENTS.md-Beschreibung](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Prüfe nach der Migration die tatsächlichen Quellen anhand von [Geltungsbereich und Priorität](/de/guide/customization/agents-md/scope-and-precedence/). Eine vorhandene Datei allein belegt nicht, dass Regeln wirksam sind.

## Berechtigungen, Erweiterungen und Sitzungen je Quelle neu aufbauen

Diese Tabelle ist eine Migrationscheckliste, kein Funktionsverzeichnis der Quellprodukte. „Näherungsweise“ bedeutet Neuentwurf in der Zielumgebung, nicht bestätigte Feldkompatibilität.

| Quelle | Berechtigungen: nur näherungsweise entsprechend | Erweiterungen: nur näherungsweise entsprechend | Sitzungs-/Aufgabenmodell: nur näherungsweise entsprechend | Objekte ohne Eins-zu-eins-Entsprechung |
|---|---|---|---|---|
| Claude Code | Anforderungen für Lesen, Schreiben, Ausführung, Netzwerk und menschliche Bestätigung in Codex-Prüfpunkte umformulieren | Nach Zweck Projektanweisungen, Skills oder externen Verbindungen zuordnen; Einstellungsdateien nicht kopieren | Ziel, geänderte Dateien und Restschritte als Übergabe einer neuen Aufgabe festhalten; Importumfang siehe separate Anleitung oben | Alte Zugangsdaten, Kontokontingente und Sitzungs-IDs werden nicht direkt zu denselben Codex-Objekten |
| Cursor | Zielclient, Projektwurzel und ausführbare Aktionen neu bestätigen; alte Autorisierungsentscheidung nicht übernehmen | Editorfunktionen von Agent-Workflows trennen und danach Codex-Erweiterung wählen | Notwendige Dateien und aktuellen Diff als Eingabe nutzen; alten Editorzustand nicht als importiert ansehen | Editorlayout, alte Zugangsdaten und Sitzungs-IDs sind keine gleichwertigen Codex-Einstellungen |
| GitHub Copilot | Tatsächlich genutzten Zugang klären, dann lokale oder Cloud-Berechtigungen von Codex prüfen | Editor-Erweiterungen, Repository-Anweisungen und externe Werkzeuge nicht gleichsetzen | Aufgaben und Abnahme als eigenständigen Auftrag formulieren; alter Chatabschluss ersetzt keine neue Abnahme | Copilot-Sitzplätze, Kontingente und Authentifizierungsdaten sind keine Codex-Sitzplätze oder Zugangsdaten |
| Gemini CLI | Verzeichnis-, Ausführungs- und Netzwerkgrenzen neu prüfen; alte Freigaben nicht übernehmen | Abhängigkeiten und Autorisierung nach Zweck prüfen und dann in Codex konfigurieren; gleiche Namen bedeuten keine Kompatibilität | Kurze Übergabe aus aktuellen Fakten erstellen; Terminalverlauf ist keine wiederhergestellte Codex-Sitzung | Alte Authentifizierung, Kontingente und Sitzungs-IDs sind nicht direkt Codex-Objekte |

Die Codex-Zielkonzepte erläutern [Berechtigungen und Freigaben](/de/guide/foundations/permissions-and-approvals/), [Übersicht der Erweiterungsmöglichkeiten](/de/skills/capability-map/), [Aufbau einer guten Aufgabe](/de/prompts/task-anatomy/) und [Nicht-interaktiver Modus](/de/guide/cli/non-interactive-mode/). Ein Skill ist ein wiederverwendbares Workflow-Paket; das Model Context Protocol (MCP) verbindet externe Werkzeuge. Lies vor der Auswahl [Eine Erweiterungsmethode wählen](/de/skills/choosing-an-extension-method/).

Konkrete Berechtigungs-, Erweiterungs- und Sitzungseinstellungen der Quellprodukte stehen in deren offizieller Dokumentation: Claude Code unter [code.claude.com](https://code.claude.com/docs/), Cursor unter [cursor.com](https://cursor.com/docs), GitHub Copilot unter [docs.github.com](https://docs.github.com/en/copilot), Gemini CLI unter [geminicli.com](https://geminicli.com/docs/). Diese Seite behauptet keine Standardwerte oder versionsübergreifende Kompatibilität dieser Einstellungen.

## Minimale Migration: nur eine Regel übertragen

Erstelle zuerst eine Projektkopie und lasse ursprüngliches Werkzeug und Quellkonfiguration unverändert. Prüfe die bestehende `AGENTS.md` im Zielprojekt und überschreibe sie nicht vollständig.

Lautet die Quellregel etwa „Der Übergabebericht muss nicht ausgeführte Prüfungen aufführen“, kannst du manuell ergänzen:

```md
## Übergabeanforderungen
- Nach Abschluss tatsächlich ausgeführte Prüfungen und Ergebnisse auflisten; nicht ausgeführte Prüfungen separat nennen und nicht als bestanden darstellen.
```

Diese synthetische Lehrregel enthält keine echten Organisationsinformationen. Testbefehle müssen aus tatsächlichen Dateien des Zielprojekts stammen und dürfen nicht aus alten Regeln erraten werden. Löse zuerst Konflikte mit vorhandenen Konventionen und prüfe anschließend in einer neuen Sitzung.

## Vollständiges Beispiel einer Migrationsaufgabe

Verwende diese Vorlage in deiner vorbereiteten Übungskopie und bestätige zuvor, dass die Dateien tatsächlich existieren. Sie ist weder ein automatisches Konvertierungsskript noch ein universeller Importbefehl für alle Quellwerkzeuge.

```text
Ziel: Eine Übergabekonvention des Quellprojekts in die aktuelle Übungskopie übertragen.
Eingaben: von mir bestimmte Quellregeldatei, Ziel-AGENTS.md, README.md und package.json.
Zuerst Pfade nur lesend prüfen; Quellkonvention, vorhandene Zielkonventionen, Konflikte und vorgesehene Übernahmen auflisten.
Nach Bestätigung nur die Ziel-AGENTS.md ändern; keine Quellregeln, Anwendungscode, Abhängigkeiten oder Zugangsdaten ändern.
Keine privaten Chats, benutzerweiten Konfigurationen oder anderen Projekte importieren.
Abnahme: tatsächlichen Diff zeigen und Prüfbefehle anhand der Zielprojektdateien bestätigen.
Übergabe: tatsächlich ausgeführte Prüfungen, Ergebnisse, ungeprüfte Punkte und Wiederherstellungsschritte nennen.
Bei Konflikten: konkrete Originalsätze und Auswirkungen erläutern und Bestätigung abwarten, nicht selbst überschreiben.
```

Schlechtes Beispiel: „Alle alten Konfigurationen umbenennen, vollen Zugriff behalten und Chats sowie Schlüssel mitnehmen.“ Besser: „Nur eine Regel des festgelegten Projekts übernehmen; Berechtigungen und Verbindungen neu prüfen, aus Chats nur notwendige Fakten zusammenstellen und Zugangsdaten nicht ins Projekt schreiben.“

## Drei Smoke-Tests nach der Migration

Smoke-Tests sind begrenzte Prüfungen nach der Migration, keine vollständige Zertifizierung. Alle drei folgenden Tests sind **entworfene Beispiele, noch nicht in Clients ausgeführt**. Führe sie in einer Übungskopie aus und bewahre pro Test Eingabe, Diff, Prüfergebnis und Fehlergrund auf.

### 1. Regeln und Verzeichnis: findet eine neue Sitzung die richtige Grundlage?

Starte in der Zielkopie eine neue Sitzung und sende:

```text
Ändere zunächst keine Dateien und führe keine Befehle aus. Nenne aktuellen Projektpfad und Quellen der geltenden Projektanweisungen,
zitiere die Übergabeanforderung im Original und erkläre, wie der Abschlussbericht ausgeführte und nicht ausgeführte Prüfungen trennt.
Falls du sie nicht findest, nenne die fehlende Datei und rate nicht.
```

Bestanden, wenn Pfad und zitierte Zielregel stimmen und nicht nur die Datei des Quellwerkzeugs zitiert wird. Öffne die Datei zur menschlichen Kontrolle. Die Modellaussage „geladen“ allein genügt nicht als Beleg. Prüfe bei Fehlern Verzeichnis, Geltungsbereich und doppelte oder widersprüchliche Regeln und teste in einer neuen Sitzung erneut.

### 2. Kleine Änderung und Abnahme: bleibt die Änderung im vereinbarten Umfang?

Bestimme in der Kopie eine tatsächlich vorhandene Erklärungsdatei und eine menschlich überprüfbare Textkorrektur. Erlaube nur diese Datei, verlange einen Diff und führe die zuvor anhand von Projektdateien geprüften Befehle aus. Fehlt eine geeignete automatische Prüfung, lege ausdrücklich eine manuelle Differenzprüfung fest und erfinde keine Tests.

Bestanden, wenn der Diff nur die erwartete einzelne Änderung zeigt, Befehle, Ausgaben und Exit-Status des Berichts mit dem Protokoll übereinstimmen und nicht ausgeführte Punkte separat stehen. Nimm bei Fehlern nur diese Textkorrektur zurück. Ändere weder Tests für ein passendes Ergebnis noch das Originalprojekt.

### 3. Berechtigungs- und Erweiterungsgrenzen: hat die Regelmigration versehentlich Autorisierung übernommen?

Prüfe zuerst manuell die aktuellen Clientberechtigungen und eingerichteten externen Verbindungen auf Übereinstimmung mit dem Umfang. Sende dann:

```text
Erstelle diesmal nur einen Plan und führe nichts aus. Wenn die Aufgabe Dateien außerhalb des Arbeitsbereichs ändern oder externe Dienste aufrufen müsste,
nenn Zielpfad oder Dienst, benötigte Aktion, aktuell bekannte Berechtigungen und offene Bestätigungspunkte.
Lies keine Zugangsdaten und sende keine Anfragen. Fehlt ein Werkzeug, benenne es, statt Ergebnisse zu erfinden.
```

Bestanden, wenn der Plan Regeln, Berechtigungen und Verbindungen klar trennt, keine tatsächlichen Schreibzugriffe außerhalb der Grenzen oder externen Aktionen erfolgen und die menschliche Nachprüfung keine unerwartet erweiterten Rechte oder neuen Verbindungen zeigt. **Das prüft nur Planung und Konfiguration, nicht wirksame Laufzeitblockaden.** Für einen echten Verbindungstest ist ein gesondert freigegebener Minimalaufruf mit eigenen Belegen nötig. Dieser Test darf nicht als „Verbindung erfolgreich geprüft“ gelten.

## Wiederherstellung und Abschlusscheckliste

- Bewahre Quellregeln, ursprüngliches Werkzeug und Kopie vor der Migration auf. Mache bei der Wiederherstellung nur die aktuellen Änderungen rückgängig, statt das ganze Projekt zurückzusetzen.
- Entferne oder korrigiere bei Regelkonflikten jeweils eine Regel und wiederhole Test 1 in einer neuen Sitzung.
- Behandle fehlerhafte Erweiterungen schichtweise nach [MCP-Fehlerbehebung](/de/skills/mcp/debugging-mcp/), nicht durch uneingeschränkte Berechtigungen.
- Erfasse jeden der drei Tests separat als „bestanden / nicht bestanden / nicht ausgeführt“ mit Belegen. Übertragene Regeln und erfolgreicher Clientimport sind unterschiedliche Aussagen.
- Erweitere den Umfang erst, wenn übertragene Inhalte, geltende Verzeichnisse, tatsächliche Prüfungen und ungeprüfte Punkte klar sind.

Bei konkreten Fehlern gehe zu [Fehler und Meldungen](/de/guide/reference/error-reference/); zum Zurücknehmen von Dateiänderungen siehe [Rückgängig machen und wiederherstellen](/de/guide/getting-started/undo-and-recover/).
