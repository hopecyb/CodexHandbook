---
title: Fehler und Meldungen als Referenz
description: Grenze häufige Fehler mit Minimalreproduktion, Diagnosebelegen und einer einzelnen Korrektur ein, statt unbestätigte Fehlercodetabellen zu führen.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Die internen Diagnoseartikel wurden gelesen und lokal codex --help, codex exec --help und codex --version (0.162.1) ausgeführt. Authentifizierungs-, Netzwerk-, Cloud- oder MCP-Störungen wurden nicht reproduziert; Symptomnamen gelten nicht als fester Fehlerwortlaut.
  evidence:
    - label: CLI-Fehlerbehebung
      href: /guide/cli/troubleshooting/
    - label: Nicht-interaktiver Modus
      href: /guide/cli/non-interactive-mode/
    - label: MCP-Fehlerbehebung
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 100
locale: de
source_locale: zh-CN
source_revision: 'a2ed8d4'
translation_status: draft
translated_at: 2026-11-30
---

Diese Seite hilft dir, aus Fehlerprotokollen den nächsten Prüfpunkt zu wählen. Abgesehen von ausdrücklich gekennzeichneten Terminalmeldungen enthalten die Tabellen **Symptomkategorien, keinen garantiert auftretenden Fehlerwortlaut**. Leite daraus keine festen Exit-Codes oder Bedeutungen serverseitiger Fehler ab.

## Zuerst eine Minimalreproduktion sichern

Erfasse Client, Version, System, Arbeitsverzeichnis, Eingabe, unveränderte Fehlermeldung und erwartetes Ergebnis. Behalte nur die kleinste Aufgabe, die den Fehler auslöst; entferne Zugangsdaten und private Inhalte aus Logs.

Lokal kannst du zunächst die Hilfe ohne Modellaufruf prüfen:

```sh
codex --version
codex --help
codex exec --help
```

Bei dieser Bearbeitung wurden alle drei Befehle tatsächlich ausgeführt: Die Versionsausgabe lautete `codex-cli 0.162.1`, beide Hilfen zeigten die Verwendung an, alle Exit-Codes waren 0. Die Sandbox meldete außerdem, dass PATH aliases nicht erstellt werden konnten. Erfolgreiche Hilfe beweist nicht, dass Installation, Anmeldung und Modellaufgaben insgesamt funktionieren. Die folgenden Reproduktionen sind **vorgeschlagene Prüfungen; in echten Konten wurden keine Störungen ausgelöst**.

## Installation, Verzeichnisse, Parameter und Konfiguration

| Meldung oder Symptom | Minimalreproduktion / Prüfeingabe | Diagnosegrundlage | Korrektur und Nachprüfung |
|---|---|---|---|
| `command not found: codex` | Neues Terminal öffnen und `codex --help` ausführen | Die Shell findet den Befehl noch nicht; keine fehlgeschlagene Modellaufgabe | Nach [CLI installieren](/de/guide/getting-started/install-cli/) Installationsweg und `PATH` prüfen, dann denselben Hilfebefehl erneut ausführen |
| Hilfe funktioniert, aber Dateien fehlen oder falsches Projekt geändert | In einer Übungskopie aktuelles Verzeichnis und relativen Pfad einer bekannten Datei prüfen | Ist das Startverzeichnis wirklich das Zielprojekt; existiert die Datei? | Richtiges Verzeichnis öffnen; lokale Hilfe bestätigt `-C` / `--cd <DIR>` für das Arbeitswurzelverzeichnis. Siehe [CLI-Fehlerbehebung](/de/guide/cli/troubleshooting/) |
| Parameter unbekannt | Originalbefehl mit `codex --help` und `codex exec --help` vergleichen | Zu welchem Zugang gehört der Parameter; führt die lokale Version ihn auf? | Nur lokal aufgeführte Parameter behalten, nicht aus anderen Werkzeugen oder Versionen übernehmen. Siehe [Nicht-interaktiver Modus](/de/guide/cli/non-interactive-mode/) |
| Start- oder Ladefehler nach Konfigurationsänderung | Vorherige Kopie aufbewahren und nur die letzte einzelne Änderung vergleichen | Stimmen Dateihierarchie, Syntax und Unterstützung der aktuellen Version überein? | Einzeländerung zurücknehmen und nach [Konfigurationsgrundlagen](/de/guide/customization/configuration/config-basics/) schrittweise ergänzen; nicht das gesamte Konfigurationsverzeichnis löschen |

Das folgende minimale Befehlsschema wurde durch die lokale Hilfe bestätigt; **geprüft wurden nur Parameter, die folgende Modellaufgabe wurde nicht ausgeführt**. Verwende es erst, nachdem du die Übungskopie als aktuelles Verzeichnis bestätigt hast:

```sh
codex exec --cd . --sandbox read-only "Lies README.md, fasse den Zweck zusammen und zitiere Originalsätze; ändere keine Dateien und nutze kein Internet."
```

Die natürliche Anweisung „nicht ändern“ ist eine Aufgabenbedingung, `--sandbox read-only` eine Ausführungsgrenze. Beides unterbindet nicht sämtliche Kommunikation mit dem Modelldienst. Netzwerkgrenzen erläutert [Sandbox und Netzwerk](/de/guide/foundations/sandbox-and-network/).

## Authentifizierung, Nutzung und Berechtigungen

| Meldung oder Symptom | Minimalreproduktion / Prüfeingabe | Diagnosegrundlage | Korrektur und Nachprüfung |
|---|---|---|---|
| Anmeldung oder Authentifizierung scheitert | Nach der Authentifizierungsseite `codex login status` prüfen und bereinigte Meldung erfassen | Ist der Befehl installiert; passen Identität und Zielzugang zusammen? | Nach [Anmeldung und Authentifizierung](/de/guide/getting-started/sign-in-and-authentication/) vorgehen; keine Token in Logs aufnehmen |
| Trotz Anmeldung kein Zugriff oder Nutzungslimit | Aktuelles Konto, Arbeitsbereich, Tarif und Nutzungsmeldungen prüfen | Geht es um Zugriff oder Kontingent statt Installation? | Kontoseite und Administratorrichtlinien sind maßgeblich; siehe [Konto und Zugriff](/de/guide/getting-started/account-plans-and-access/). Nicht fortlaufend neu installieren |
| Schreiben oder Werkzeugaufruf verweigert | In einer Kopie abgelehnten Schritt, Zielpfad und aktuelle Berechtigungsangaben sichern; Testumfang nicht erweitern | Dateigrenze, verweigerte Freigabe oder Organisationsrichtlinie? | Auf erlaubte Pfade begrenzen oder Aktion stoppen; siehe [Berechtigungen und Freigaben](/de/guide/foundations/permissions-and-approvals/) und [CLI-Freigaben und Sandbox](/de/guide/cli/approvals-and-sandbox/) |
| Netzwerkzugriff scheitert | Benötigte Domain und Fehlerphase erfassen, keine unbeteiligten Websites testen | Schreibbare Dateien bedeuten keinen erlaubten Netzwerkzugriff; lokal, Cloud und externe Dienste unterscheiden | [Sandbox und Netzwerk](/de/guide/foundations/sandbox-and-network/) oder [Cloud-Internetzugriff](/de/guide/web-and-cloud/internet-access/) prüfen; nicht alle Grenzen abschalten |

Die Grundlage für `codex login status` ist die interne Authentifizierungsseite. Der Befehl wurde hier nicht ausgeführt und Zugangsdaten wurden nicht gelesen. Prüfe Dienststatuscodes zusammen mit dem Antworttext anhand offizieller Erläuterungen; diese Seite erklärt eine Zahl nicht zur einzigen Ursache.

## Cloud, Erweiterungen und Aufgabenergebnisse

| Meldung oder Symptom | Minimalreproduktion / Prüfeingabe | Diagnosegrundlage | Korrektur und Nachprüfung |
|---|---|---|---|
| Cloud erreicht Repository nicht | Ein Ziel mit erwarteter Berechtigung wählen und bereinigte Logs der Repository-Autorisierung sichern | Scheitert Repository-Verbindung oder Umgebungsvorbereitung? | Nach [GitHub verbinden](/de/guide/web-and-cloud/connect-github/) Autorisierung prüfen, dann [Cloud-Fehlerbehebung](/de/guide/web-and-cloud/troubleshooting/) lesen |
| Cloud-Variable oder Abhängigkeit fehlt | Benötigte Variablennamen, Einrichtungsphase und Logs vergleichen, keine Werte ausgeben | Sind Namen, Geltungsbereich oder Umgebungsvorbereitung inkonsistent? | Nach [Secrets und Variablen](/de/guide/web-and-cloud/secrets-and-variables/) eine Sache korrigieren und dieselbe Aufgabe wiederholen |
| PR-Erstellung oder Push scheitert | Zielbranch und ursprüngliche Ablehnung bewahren, nicht wiederholt pushen | Repository-Rechte, Branch-Schutz oder Prozessvorgaben kommen infrage | Nach [Pull Request erstellen](/de/guide/web-and-cloud/create-pull-requests/) prüfen; Schutzregeln nicht zur Fehlerbeseitigung ändern |
| MCP startet nicht, Werkzeuge fehlen oder Zeitüberschreitung | Jeweils nur einen Server untersuchen; Befehlspfad, Startlogs und Verbindungsphase erfassen | Konfiguration, Transport, Authentifizierung und Werkzeugausführung unterscheiden | Nach [MCP-Fehlerbehebung](/de/skills/mcp/debugging-mcp/) schichtweise prüfen; fehlende Abhängigkeiten und Werkzeug-Timeout sind verschiedene Fehler |
| Kontext unklar oder Vorgaben vergessen | Aufgabe mit einer Eingabe und einem klaren Ziel neu beginnen | Scheitert auch die neue Aufgabe; enthält der alte Kontext Konflikte? | Kurze Übergabe erstellen; siehe [Fokus behalten](/de/guide/context/keep-context-focused/) und [Komprimierung](/de/guide/context/compaction/) |
| exec endet mit Fehlerstatus oder meldet Erfolg bei unzureichendem Ergebnis | Befehl, Exit-Status, Logs und tatsächliche Artefakte sichern; unabhängig prüfen | Prozessfehler von nicht bestandener Inhaltsabnahme unterscheiden; letzte Antwort reicht nicht | Siehe [Nicht-interaktiver Modus](/de/guide/cli/non-interactive-mode/) und [Überprüfung und menschliche Kontrolle](/de/guide/foundations/verification-and-human-review/); nur den belegten Einzelpunkt korrigieren |

## Vollständige Protokollvorlage und bessere Formulierung

Dies ist eine synthetische Berichtsvorlage, kein Protokoll eines tatsächlichen Vorfalls dieser Bearbeitung:

```text
Zugang und Version: CLI; tatsächliche Ausgabe von codex --version eintragen
System und Verzeichnis: System eintragen; aktuelles Verzeichnis ist Übungskopie
Minimale Eingabe: README.md; nur Zweck zusammenfassen, keine Dateien schreiben
Befehl: tatsächlich ausgeführten Befehl ohne Zugangsdaten einfügen
Erwartung: Originalsätze aus README.md zitieren
Tatsächlich: Fehlerwortlaut, Exit-Status und Phase einfügen; falls nicht gestartet, so angeben
Letzte Änderung: nur Startverzeichnis geändert
Nachprüfung: richtige Kopie öffnen und erneut versuchen; Ergebnis notieren, nicht „sollte bestehen“
```

Schlechtes Beispiel: „Bei Berechtigungsfehlern vollen Zugriff wählen, Modell wechseln, neu installieren und Konfiguration löschen.“ Besser: „Fehler bewahren, zuerst abgelehntes Ziel und wirksame Richtlinie bestätigen; nur den Aufgabenumfang anpassen und dieselbe minimale Eingabe erneut versuchen.“

## Abnahme und Wiederherstellung nach der Korrektur

1. Wiederhole die ursprüngliche minimale Eingabe unter denselben Bedingungen und prüfe das erwartete Ergebnis, nicht nur das Verschwinden der Meldung.
2. Erfasse die einzige Änderung, Befehl, Exit-Status, Artefakte und ungeprüfte Punkte. Kennzeichne nicht ausgeführte Prüfungen als „nicht ausgeführt“.
3. Hilft die Änderung nicht, stelle die gerade geänderte Konfiguration oder Übungskopie wieder her, ohne vorhandene Arbeit zu überschreiben. Zur Dateiwiederherstellung siehe [Rückgängig machen und wiederherstellen](/de/guide/getting-started/undo-and-recover/).
4. Bleibt die Ursache offen, nutze bereinigte Aufzeichnungen bei den [offiziellen Ressourcen](/de/guide/reference/official-resources/) oder gehe zur [Symptomübersicht](/de/guide/reference/troubleshooting/) zurück.
