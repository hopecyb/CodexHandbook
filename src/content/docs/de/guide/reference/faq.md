---
title: Häufige Fragen
description: Finde den nächsten Schritt zu Installation, Anmeldung, Ausführung, Ergebnissen, Berechtigungen, Kosten und Datenschutz in 30 kurzen Antworten.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Die Handbuchseiten zu Installation, Authentifizierung, Konten, Berechtigungen und Überprüfung wurden gegengelesen; diese Fragenübersicht nennt weder feste Preise noch Standardberechtigungen. Konten, Installation und Clientoberflächen wurden nicht praktisch getestet.
  evidence:
    - label: CLI installieren
      href: /guide/getting-started/install-cli/
    - label: Anmeldung und Authentifizierung
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Konten, Tarife und Zugriff
      href: /guide/getting-started/account-plans-and-access/
    - label: Überprüfung und menschliche Kontrolle
      href: /guide/foundations/verification-and-human-review/
sidebar:
  order: 20
locale: de
source_locale: zh-CN
source_revision: 'ad6a8ea'
translation_status: draft
translated_at: 2026-11-30
---

Diese Seite führt einzelne Fragen zur passenden maßgeblichen Seite und ersetzt keine vollständige Anleitung. Suche zunächst dein Symptom und folge dem Link in der Kurzantwort. Bei vollständiger Fehlermeldung gehe direkt zu [Fehler und Meldungen](/de/guide/reference/error-reference/).

![Ein Bündel Fehlersignale wird auf Werkzeugkasten, Schlüsselloch und Lupe verteilt; nur der jeweils passende Kanal leuchtet](/illustrations/de/e-faq-routing.webp)

## Installation scheitert

**1. Welchen Client soll ich zuerst installieren?**

Wähle nach Arbeitsort: Aufgaben am Desktop verwalten, Befehle im Terminal ausführen, im Editor zusammenarbeiten oder Repository-Aufgaben in der Cloud bearbeiten. Siehe [Client auswählen](/de/guide/choose-your-client/). Du musst nicht alle Zugänge installieren.

**2. Das Terminal meldet `command not found: codex`. Soll ich mich neu anmelden?**

Prüfe zuerst Installation und `PATH` der aktuellen Shell. Solange der Befehl fehlt, ist Authentifizierung nicht der erste Prüfpunkt. Siehe [CLI installieren](/de/guide/getting-started/install-cli/).

**3. Kann ich einen Installationsbefehl aus dem Internet für alle Systeme verwenden?**

Übernimm ihn nicht systemübergreifend. Wähle den offiziellen Installationsweg passend zu System und Paketverwaltung und prüfe anschließend die Version. Siehe [CLI installieren](/de/guide/getting-started/install-cli/).

**4. Ist eine nicht startende IDE-Erweiterung dasselbe wie eine gescheiterte CLI-Installation?**

Prüfe zuerst Editor, Erweiterung und Anmeldung für den tatsächlich verwendeten Zugang, statt alle Clients neu zu installieren. Siehe [IDE-Fehlerbehebung](/de/guide/ide/troubleshooting/); bei Desktopproblemen [Desktop-Fehlerbehebung](/de/guide/desktop-app/troubleshooting/).

## Anmeldung scheitert

**5. Kann ich ChatGPT-Anmeldung und Anmeldung per API key gleichsetzen?**

Abrechnung und Verwaltungsgrenzen unterscheiden sich. Bestätige zuerst Identität und Zugang und prüfe dann die Kontoseite. Siehe [Anmeldung und Authentifizierung](/de/guide/getting-started/sign-in-and-authentication/).

**6. Warum ist eine Funktion trotz vorhandenem Konto nicht zugänglich?**

Anmeldung bedeutet nicht vollständigen Zugriff. Prüfe Tarif, Arbeitsbereich, Sitzplatz, Rolle und Administratorrichtlinien. Siehe [Konten, Tarife und Zugriff](/de/guide/getting-started/account-plans-and-access/).

**7. Die Anmeldung klappt, aber es wirkt wie ein anderes Konto. Wo beginne ich?**

Prüfe aktives Konto, Arbeitsbereich oder API organization. Persönlicher und Team-Arbeitsbereich derselben E-Mail-Adresse sind nicht gleichzusetzen. Siehe [Anmeldung und Authentifizierung](/de/guide/getting-started/sign-in-and-authentication/).

**8. Mein API key funktioniert lokal, aber nicht in Cloud. Ist das ein Fehler?**

Nicht unbedingt. Laut Authentifizierungsseite dieses Handbuchs erfordert Cloud eine ChatGPT-Anmeldung; auch Tarif und Arbeitsbereichsrechte sind zu prüfen. Maßgeblich sind die aktuellen offiziellen Anforderungen. Siehe [Konto und Zugriff](/de/guide/getting-started/account-plans-and-access/).

## Ausführung stockt

**9. Der Start klappt, aber Dateien fehlen ständig. Soll ich zuerst den Prompt ändern?**

Bestätige zuerst tatsächliches Arbeitsverzeichnis, relative Pfade und vorhandene Eingabedateien. Lasse den Agent fehlende Inhalte nicht erraten. Siehe [CLI-Fehlerbehebung](/de/guide/cli/troubleshooting/).

**10. Was tun, wenn lange Aufgaben langsamer werden und frühere Bedingungen vergessen?**

Fasse Ziel, bestätigte Erkenntnisse und verbleibende Schritte in einer kurzen Übergabe zusammen und verkleinere die nächste Eingabe. Siehe [Kontext fokussiert halten](/de/guide/context/keep-context-focused/) und [Kontext komprimieren](/de/guide/context/compaction/).

**11. Wo prüfe ich eine Cloud-Aufgabe, die bei der Umgebungsvorbereitung hängt?**

Lies zuerst die Protokolle dieser Phase und unterscheide Abhängigkeiten, Repository-Zugriff und Ausführungsprobleme. Siehe [Cloud-Fehlerbehebung](/de/guide/web-and-cloud/troubleshooting/), statt sofort einen Modellfehler anzunehmen.

**12. Eine Modelloption fehlt. Soll ich den Client wechseln?**

Prüfe zuerst Kontozugriff, Zugang und Modellbeschreibung. Leite Unterstützung nicht aus Namen ab. Siehe [Modellwahl](/de/guide/reference/model-selection/); maßgeblich sind offizielle Dokumentation und Kontoseite.

**13. Kann ich eine interaktive Aufgabe direkt in CI übernehmen?**

Formuliere zuerst Eingaben, erlaubten Umfang, Ausgaben und Fehlerbedingungen vollständig und entwirf dann Berechtigungen für unbeaufsichtigte Ausführung. Siehe [Nicht-interaktiver Modus](/de/guide/cli/non-interactive-mode/). Übernimm keinen vollständigen Chat unverändert.

## Ergebnis stimmt nicht

**14. Bedeutet „Fertig“ von Codex, dass die Tests bestanden sind?**

Nein. Prüfe tatsächliche Befehle, Exit-Status, Ausgaben und Diff; nicht ausgeführte Prüfungen gehören in eine eigene Liste. Siehe [Überprüfung und menschliche Kontrolle](/de/guide/foundations/verification-and-human-review/).

**15. Wie stelle ich Dateien wieder her, die nicht geändert werden sollten?**

Stoppe zunächst weitere Änderungen, bewahre den Diff und trenne vorhandene Arbeit von den aktuellen Änderungen. Nimm diese dann gezielt zurück. Siehe [Rückgängig machen und wiederherstellen](/de/guide/getting-started/undo-and-recover/). Leere nicht den ganzen Arbeitsbereich.

**16. Wie verbessere ich einen zu allgemeinen Prompt mit minimalem Aufwand?**

Ersetze „Repariere das“ durch „Lies die angegebenen Dateien, ändere nur den festgelegten Bereich, prüfe mit den festgelegten Befehlen und melde ungeprüfte Punkte“. Siehe [Aufbau einer guten Aufgabe](/de/prompts/task-anatomy/) und [Prompt-Fehlerbehebung](/de/prompts/prompt-debugging/).

**17. `AGENTS.md` greift nicht. Hilft wiederholtes Einfügen des ganzen Texts?**

Prüfe zuerst Startverzeichnis, anwendbare Dateien, Überschreibungsregeln und Konflikte. Bestätige nach Änderungen die Quelle in einer neuen Sitzung. Siehe [Geltungsbereich und Priorität](/de/guide/customization/agents-md/scope-and-precedence/).

**18. Warum ändern sich Ergebnisse nach der Übernahme von Regeln aus einem anderen Werkzeug?**

Regelinhalte lassen sich migrieren, aber Ladeverfahren, Berechtigungen und Sitzungszustand sind nicht automatisch gleichwertig. Siehe [Von anderen Werkzeugen migrieren](/de/guide/reference/migrate-from-other-tools/). Übernimm zuerst eine Regel und führe einen Smoke-Test durch.

## Berechtigungen blockieren

**19. Sind Freigaben und Sandbox dasselbe?**

Nein. Freigaben bestimmen, wann nachgefragt wird; die Sandbox begrenzt die Ausführung. Umgebung und Organisationsrichtlinien gelten ebenfalls. Siehe [Berechtigungen und Freigaben](/de/guide/foundations/permissions-and-approvals/) sowie [Sandbox und Netzwerk](/de/guide/foundations/sandbox-and-network/).

**20. Verhindert „Alle Aktionen erlauben“ weitere Blockaden?**

Projektanweisungen ersetzen keine tatsächlichen Berechtigungseinstellungen und heben keine verwalteten Einschränkungen auf. Siehe [Was ist AGENTS.md?](/de/guide/customization/agents-md/what-is-agents-md/).

**21. Ist es ungewöhnlich, dass Dateien beschreibbar sind, Netzwerkzugriff aber verweigert wird?**

Datei- und Netzwerkzugriff haben unterschiedliche Grenzen. Kläre zuerst, welcher Schritt Internetzugriff benötigt und auf welche Domain. Siehe [Sandbox und Netzwerk](/de/guide/foundations/sandbox-and-network/), für Cloud zusätzlich [Internetzugriff](/de/guide/web-and-cloud/internet-access/).

**22. MCP-Werkzeuge fehlen. Löst voller Zugriff das Problem?**

Prüfe getrennt Konfiguration, Start, Authentifizierung und Werkzeugaufruf. Verbindungen über das Model Context Protocol (MCP) hängen auch von Rechten externer Dienste ab. Siehe [MCP-Fehlerbehebung](/de/skills/mcp/debugging-mcp/).

## Nutzung und Kosten

**23. Entspricht ein ChatGPT-Abonnement einem API-Kontingent?**

Behandle die beiden Abrechnungen nicht als gemeinsamen Kontingentpool. Kläre zuerst Anmeldung und Abrechnungsweg dieses Laufs; konkrete Leistungen stehen auf der Kontoseite. Siehe [Konten, Tarife und Zugriff](/de/guide/getting-started/account-plans-and-access/).

**24. Was kostet es derzeit monatlich und wie oft kann ich es nutzen?**

Diese Seite schreibt Preise und Kontingente nicht fest. Lies [Tarifwahl und Preisquellen](/chatgpt-pricing/) und prüfe die [aktuelle offizielle Preisseite](https://learn.chatgpt.com/docs/pricing) sowie deine Kontoseite.

**25. Hilft Neuinstallation bei einem Nutzungslimit?**

Prüfe zuerst Identität, Nutzung und Limitzeitfenster. Behandle Kontingentprobleme nicht als Installationsfehler. Siehe [Konto und Zugriff](/de/guide/getting-started/account-plans-and-access/); maßgeblich ist der angezeigte Wiederherstellungszeitpunkt im Konto.

**26. Wie vermeide ich unnötigen Verbrauch?**

Verkleinere Aufgaben, bestätige zuerst Eingaben und Abnahmekriterien und wähle das Modell nach Aufgabe. Eine feste Einsparquote wird nicht zugesagt. Siehe [Nutzung, Zeitaufwand und Modellwahl](/de/guide/quality/usage-time-and-model-choice/).

## Daten und Datenschutz

**27. Bleiben bei lokaler Ausführung alle Daten auf meinem Rechner?**

Der Ausführungsort allein beschreibt nicht den gesamten Datenfluss. Prüfe auch Modelldienst, Netzwerkzugriff und externe Werkzeuge. Siehe [Sandbox und Netzwerk](/de/guide/foundations/sandbox-and-network/) sowie [Teamsicherheit](/de/guide/team-enterprise/security/).

**28. Darf ich Anmeldedateien oder API key in ein Ticket einfügen?**

Übermittle keine Zugangsdaten und füge sie nicht ein. Bereinige Protokolle und belasse nur Fehler und Phase. Siehe [Schutz von Zugangsdaten bei Anmeldung und Authentifizierung](/de/guide/getting-started/sign-in-and-authentication/).

**29. Werden Projektdaten für Training genutzt und wie lange gespeichert?**

Leite das nicht aus dem Clientnamen ab. Prüfe Anmeldeweg, Dateneinstellungen des Kontos und Organisationsrichtlinien; maßgeblich sind offizielle Dokumentation und Kontoseite. Siehe [Offizieller Einstieg zu Authentifizierung und Datenrichtlinien](https://learn.chatgpt.com/docs/auth) und [Richtlinie zur akzeptablen Nutzung im Team](/de/guide/team-enterprise/governance/acceptable-use/).

**30. Muss ich nach dem Anschluss von Plugins oder MCP noch Datenziele prüfen?**

Ja. Prüfe Verbindungsherkunft, Autorisierungsumfang und externe Aktionen einzeln. Installiert bedeutet nicht geprüft. Siehe [Plugin- und MCP-Risiken](/de/guide/team-enterprise/security/plugin-and-mcp-risk/).

## So fragst du weiter, wenn das Problem bleibt

Minimalbeispiel: „Die CLI zeigt Hilfe an, findet aber die Eingabedatei nicht. Das aktuelle Verzeichnis ist die Übungskopie, der relative Eingabepfad lautet `starter/input.md`.“ Ergänze für ein vollständiges Protokoll Clientversion, System, bereinigten Befehl und Logs, erwartetes und tatsächliches Ergebnis sowie die eine bereits versuchte Änderung.

Schlechtes Beispiel: „Alles kaputt, neu installieren.“ Besser: „Aktuelle Konfiguration erhalten und zuerst klären, ob Installation, Authentifizierung oder Ausführung scheitert. Nur eine Variable ändern, das Ergebnis prüfen und erst dann fortfahren.“

Prüfe tatsächliche Ergebnisse nach der jeweiligen Fachseite, nicht nach dem Tonfall der Antwort. Bewahre bei Fehlschlägen Originalbelege, nimm wirkungslose Versuche zurück und wähle im [Index zur Fehlerbehebung](/de/guide/reference/troubleshooting/) den nächsten Weg.
