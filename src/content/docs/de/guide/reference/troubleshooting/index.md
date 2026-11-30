---
title: Index zur Fehlerbehebung
description: Wähle anhand von Symptomen, Fehlerphase und beobachtbaren Belegen den passenden Diagnoseweg.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Die handbuchinternen Seiten zur Fehlerbehebung bei CLI, Authentifizierung, Berechtigungen, Cloud und MCP wurden gegengelesen; diese Seite dient der Symptomnavigation und behauptet keine reproduzierten Konto- oder Clientfehler.
  evidence:
    - label: CLI-Fehlerbehebung
      href: /guide/cli/troubleshooting/
    - label: Anmeldung und Authentifizierung
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Cloud-Fehlerbehebung
      href: /guide/web-and-cloud/troubleshooting/
    - label: MCP-Fehlerbehebung
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 110
locale: de
source_locale: zh-CN
source_revision: '2532231'
translation_status: draft
translated_at: 2026-11-30
---

Wenn du nicht weißt, ob du in App, CLI, IDE oder Cloud suchen sollst, wähle mit dieser Tabelle die nächste Seite. Finde zuerst die **früheste Fehlerphase**: Installation, Anmeldung, Start, Ausführung oder Abnahme. Installiere nicht gleichzeitig neu, ändere Konfigurationen und wechsle das Modell.

## Symptom → passende Seite

| Symptom | Zuerst zu bestätigende Belege | Passende Seite | Vorerst vermeiden |
|---|---|---|---|
| Installation scheitert oder Befehl fehlt | Client, System, Installationsweg; zeigt die CLI Hilfe an? | [CLI installieren](/de/guide/getting-started/install-cli/) · [Desktop-Fehlerbehebung](/de/guide/desktop-app/troubleshooting/) · [IDE-Fehlerbehebung](/de/guide/ide/troubleshooting/) | Alle Clients zugleich neu installieren |
| Anmeldung oder Authentifizierung scheitert | Aktuelle Identität, Arbeitsbereich, bereinigter Fehler und Phase | [Anmeldung und Authentifizierung](/de/guide/getting-started/sign-in-and-authentication/) | Anmeldedateien oder Schlüssel einfügen |
| Angemeldet, aber Modell oder Funktion fehlt | Kontozugriff, Tarif, Rolle, Nutzung und Administratorrichtlinien | [Konto und Zugriff](/de/guide/getting-started/account-plans-and-access/) · [Modellwahl](/de/guide/reference/model-selection/) | Zugriffsbeschränkungen als Installationsfehler behandeln |
| CLI-Start oder Konfiguration fehlerhaft | Version, Hilfeausgabe, letzte einzelne Konfigurationsänderung | [CLI-Fehlerbehebung](/de/guide/cli/troubleshooting/) · [Konfigurationsgrundlagen](/de/guide/customization/configuration/config-basics/) | Sämtliche Konfigurationen löschen |
| Dateien fehlen oder falsches Verzeichnis geändert | Tatsächliches Arbeitsverzeichnis und relativer Eingabepfad | [CLI-Fehlerbehebung](/de/guide/cli/troubleshooting/) | Den Agent fehlende Eingaben neu erstellen lassen |
| Schreiben oder Werkzeugaktion verweigert | Abgelehntes Ziel, Aktion und Berechtigungseinstellungen | [Berechtigungen und Freigaben](/de/guide/foundations/permissions-and-approvals/) · [CLI-Freigaben und Sandbox](/de/guide/cli/approvals-and-sandbox/) | Alle Berechtigungen öffnen, um die Meldung zu beseitigen |
| Lesen und Schreiben möglich, Netzwerkzugriff scheitert | Benötigte Domain, Ausführungsort und Fehlerphase | [Sandbox und Netzwerk](/de/guide/foundations/sandbox-and-network/) · [Cloud-Internetzugriff](/de/guide/web-and-cloud/internet-access/) | Aus Dateirechten Netzwerkrechte ableiten |
| Cloud-Klonen oder Umgebungsvorbereitung scheitert | Repository-Autorisierung und Vorbereitungsprotokoll | [GitHub verbinden](/de/guide/web-and-cloud/connect-github/) · [Cloud-Fehlerbehebung](/de/guide/web-and-cloud/troubleshooting/) | Direkt Anwendungscode ändern |
| Cloud-Variable fehlt oder PR scheitert | Variablenname und Geltungsbereich, Zielbranch und Originalmeldung | [Secrets und Variablen](/de/guide/web-and-cloud/secrets-and-variables/) · [PR erstellen](/de/guide/web-and-cloud/create-pull-requests/) | Secrets ausgeben oder Branch-Schutz aufheben |
| MCP startet nicht, Werkzeuge fehlen oder Zeitüberschreitung | Fehler getrennt nach Konfiguration, Start, Authentifizierung und Aufruf lokalisieren | [MCP-Fehlerbehebung](/de/skills/mcp/debugging-mcp/) | Alle Server zugleich aktualisieren |
| Lange Aufgabe vergisst Vorgaben, Kontext wird unklar | Aktuelles Ziel, notwendige Dateien, widersprüchliche oder doppelte Anweisungen | [Fokus behalten](/de/guide/context/keep-context-focused/) · [Kontext komprimieren](/de/guide/context/compaction/) | Weitere vollständige alte Chats hinzufügen |
| Lauf beendet, Ergebnis falsch oder exec scheitert | Tatsächlicher Diff, Exit-Status, Artefakte und unabhängige Prüfung | [Ergebnis prüfen](/de/guide/getting-started/review-the-result/) · [Nicht-interaktiver Modus](/de/guide/cli/non-interactive-mode/) · [Prompt-Fehlerbehebung](/de/prompts/prompt-debugging/) | Ergebnis nur wegen „Fertig“ akzeptieren |
| Dateien beschädigt oder außerhalb des Umfangs geändert | Vorheriger Zustand, vorhandene Arbeit und aktueller Diff | [Rückgängig machen und wiederherstellen](/de/guide/getting-started/undo-and-recover/) | Gesamten Arbeitsbereich zurücksetzen |
| Regeln oder Berechtigungen nach Migration verändert | Quell- und Zielregeln, Geltungsbereich und Migrationsdifferenzen | [Von anderen Werkzeugen migrieren](/de/guide/reference/migrate-from-other-tools/) | Vollständige Kompatibilität durch Umbenennen annehmen |
| Zugang oder Abrechnung unklar | Arbeitsort, Anmelde- und Abrechnungsweg | [Client auswählen](/de/guide/choose-your-client/) · [Häufige Fragen](/de/guide/reference/faq/) | Werkzeugwahl als Fehlerbehebung betrachten |

## Vom Minimalprotokoll zur Prüfung einer einzelnen Änderung

Minimalbeispiel: „Die CLI zeigt Hilfe an; beim Lesen von `README.md` aus der Übungskopie wird die Datei nicht gefunden.“ Prüfe zuerst das Verzeichnis, statt dich sofort neu anzumelden.

Für ein vollständiges Protokoll kannst du diese Vorlage kopieren; entferne zuerst private Informationen:

```text
Client und Version:
System und Arbeitsverzeichnis:
Eingabedateien und erlaubter Änderungsumfang:
Tatsächlicher Befehl oder kürzeste Bedienfolge:
Erwartetes Ergebnis:
Tatsächliches Ergebnis, Exit-Status und bereinigtes Protokoll:
Früheste Fehlerphase:
Einzige Änderung dieses Durchlaufs:
Ergebnis der Nachprüfung und ungeprüfte Punkte:
```

Schlechtes Beispiel: „Es funktioniert nicht; Modell, Netzwerk und Konfiguration wurden schon gewechselt.“ Besser: „Originalfehler bewahren; Modell, Eingabe und Netzwerk konstant halten, nur das Startverzeichnis korrigieren und erneut versuchen.“

Vergleiche bei der Überprüfung die Ergebnisse derselben minimalen Eingabe vor und nach der Änderung. Hilft sie nicht, nimm nur diese einzelne Änderung zurück und bewahre Belege; überschreibe keine vorhandene Arbeit. Konkrete Schritte stehen unter [Fehler und Meldungen](/de/guide/reference/error-reference/), kurze Antworten in den [FAQ](/de/guide/reference/faq/).

## Mit Protokollen nacharbeiten

[Fünf protokollierte Fehlerbehebungen](/de/guide/reference/troubleshooting/failure-recovery-lab/) bietet Eingaben zum Herunterladen und echte Befehlsprotokolle. Du übst versehentliche Quellenänderungen, Referenznummern, Bindung vorgeschlagener Eingaben, Verzeichnisgrenzen und beschädigten Zustand. Jeder Fall enthält eine einzelne Korrektur und ein Wiederherstellungsprotokoll. Es sind lokal entworfene Übungen, keine Anmelde- oder Netzwerkstörungen eines Clients.

## Wenn die Ursache weiter offen bleibt

Nutze die oben beschriebene bereinigte Aufzeichnung für die [offiziellen Ressourcen](/de/guide/reference/official-resources/). Bezeichne unbekannte Ursachen nicht als bestätigten Produktfehler und nicht ausgeführte Wiederherstellungsschritte nicht als Erfolg.
