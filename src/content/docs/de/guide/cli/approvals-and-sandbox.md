---
title: Freigabe und Sandbox
description: Freigabestrategien für Shell, Schreibzugriff und Netz in der CLI — und wie die Sandbox Agent-Verhalten begrenzt.
locale: de
source_locale: zh-CN
source_revision: 'c5fe36a'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
legacyVerification:
  status: verified
  products: "CLI"
  basis: Die aktuelle CLI-Einstiegsdokumentation im OpenAI Help Center unterscheidet weiterhin über approval modes zwischen Lesen/Schreiben, Befehlsausführung und Sandbox-/Netzwerkgrenzen; diese Seite konzentriert sich auf die Konzepte von Freigabe und Sandbox, die Interaktion und die Risikounterschiede im unbeaufsichtigten Betrieb und schreibt keine konkreten Buttontexte oder Modusnamen als feste Fakten fest.
  checkedAt: '2026-11-19'
---

In der CLI kann der Agent **Dateien lesen und schreiben, Shell-Befehle ausführen und gegebenenfalls auf das Netzwerk zugreifen** – Freigabe und Sandbox sind das Sicherheitsventil zwischen dir und der Automatisierung. Eine falsche Konfiguration führt zu ständigen Popups im interaktiven Betrieb oder zu unkontrolliertem Risiko in unbeaufsichtigtem CI.

## Inhalt dieser Seite

- Was Freigabedialoge fragen und wie du wählst
- Wie die Sandbox-Stufen Dateien und Netzwerk beeinflussen
- Wie Teams ihre Strategie zwischen CLI und `AGENTS.md` angleichen

## Was Freigabe und Sandbox jeweils steuern

So kannst du es dir merken:

- Die **Freigabe** fragt dich: „Soll dieser Schritt ausgeführt werden?“
- Die **Sandbox** begrenzt ihn: „Selbst wenn er ausgeführt wird, wie weit darf er höchstens reichen?“

Beides wirkt zusammen und bestimmt direkt, ob sich die CLI eher vorsichtig verhält oder die Grenzen zu weit offen sind.

Grundlagen: [Berechtigungen und Freigaben](/de/guide/foundations/permissions-and-approvals/) · [Sandbox und Netzwerk](/de/guide/foundations/sandbox-and-network/)

## Die aktuelle Standardkombination verstehen

Die übliche Auto-Kombination ist `workspace-write + on-request`: Normales Lesen und Schreiben im Arbeitsbereich und lokale Befehle können automatisch ausgeführt werden. Erst beim Verlassen des Arbeitsbereichs, beim Netzwerkzugriff oder bei anderen eingeschränkten Fähigkeiten wird je nach Richtlinie eine Freigabe angefragt. Von der Organisation verwaltete Richtlinien, nicht vertrauenswürdige Projekte und ein von dir ausdrücklich gewählter Modus können strenger sein.

| Preset / Kombination | Lesen, Schreiben und übliche Befehle im Arbeitsbereich | Eingeschränkte Aktionen außerhalb, im Netzwerk usw. |
|---|---|---|
| Auto (üblicherweise `workspace-write + on-request`) | Werden meist automatisch ausgeführt | Freigabeanfrage oder Ablehnung laut Richtlinie |
| Read-only | Nur lesende Aktionen sind möglich; Schreiben ist blockiert | Anfrage nach weiteren Rechten oder Ablehnung |
| Full access | Grenzen für Dateien, Befehle und Netzwerk stark gelockert | Meist keine schrittweise Freigabe mehr; nur in vertrauenswürdigen Umgebungen verwenden |
| Von der Organisation verwaltete Konfiguration | Maßgeblich sind die Admin-Einstellungen, die strenger als oben sein können | Nutzer können die Untergrenze der Organisation nicht umgehen |

Die Optionen eines Freigabedialogs und ihre Geltungsdauer ändern sich mit Version, Regeln und Organisationsrichtlinien. **Erlaube unverstandene Befehle oder zu breite Präfixe nicht dauerhaft.** Aktionen, die in der aktuellen Sandbox bereits erlaubt sind, lösen meist keinen weiteren Dialog aus. „Kein Popup“ bedeutet daher nicht „keine Nebenwirkungen“.

## Sandbox-Stufen (Konzept)

| Absicht der Stufe | Geeignet für |
|---|---|
| `read-only` | Prüfung nicht vertrauenswürdigen Codes, rein lesende Kontrollen |
| `workspace-write` | Alltägliche Entwicklungs-Repositorys; Schreiben auf den Arbeitsbereich begrenzt |
| Full access / danger-full-access | Nur vertrauenswürdige Umgebungen und Aufgaben mit klarem Bedarf, im Einklang mit den Unternehmensrichtlinien |

Die Sandbox kann begrenzen:

- den Umfang beschreibbarer Verzeichnisse
- ob auf andere Projekte unter `$HOME` zugegriffen werden darf
- Unterprozesse und Netzwerkfähigkeiten

Konfiguration: [CLI-Konfiguration](/de/guide/cli/configuration/) · Matrix: [Berechtigungsmatrix](/de/guide/reference/permission-matrix/)

## Interaktiv vs. nicht interaktiv

| Modus | Art der Freigabe |
|---|---|
| Interaktiv `codex` | Ein Mensch ist dabei und entscheidet Fall für Fall |
| Nicht interaktiv `exec` | Du bist nicht dabei; Sandbox vorher eng setzen und Prompt festlegen |

Pflichtlektüre für CI: [Nicht interaktiver Modus](/de/guide/cli/non-interactive-mode/) · [Muster für menschliche Genehmigungen](/de/cases/workflows/human-approval-patterns/)

Empfohlene CI-Prinzipien:

- nur lesen oder Schreibpfade begrenzen
- kein beliebiges `curl`, das Repository-Inhalte hochlädt
- bei Fehlschlag mit Exitcode ungleich null beenden und Protokolle aufbewahren

## Zusammenspiel mit Allow/Deny-Regeln

Die experimentellen Rules können unter [Allow- und Deny-Regeln](/de/guide/customization/rules/allow-and-deny-patterns/) steuern, ob ein Befehl beim Verlassen der Sandbox auf allow, prompt oder forbidden fällt. Rules sind nicht für alle Berechtigungen rund um Pfade, Netzwerk oder MCP zuständig und ersetzen auch die Sandbox nicht.

## Häufige Fehler

- Auf dem eigenen Rechner global „alle Shell-Befehle automatisch freigeben“ und dann Kunden-Repositorys bearbeiten
- Befehle der Art `sudo`, Datenbank löschen oder `~/.ssh` ändern versehentlich durchwinken
- In CI dieselbe gelockerte Konfiguration wie auf dem Entwicklerrechner verwenden
- Glauben, die Sandbox ersetze das Code-Review: Sie schützt vor Fehlbedienung, nicht vor bösartiger Prompt-Injection

## Häufige Missverständnisse

### Viele Popups bedeuten nicht unbedingt eine falsche Einstellung

Wenn du die CLI gerade lernst, sind mehr Freigaben oft sogar sicherer, weil sie dich zwingen, jeden Schritt zu verstehen.

Wirklich aufpassen musst du, wenn du anfängst, ohne Lesen durchzuklicken, nicht wenn zu oft gefragt wird.

### Einmal gelockert heißt nicht dauerhaft sicher

Manche lockern die Regeln beim ersten Mal aus Bequemlichkeit und übernehmen dieselbe Einstellung dann in anderen Repositorys und Aufgaben.

Das Problem: Sicherheitsgrenzen sollten dem Risiko der Aufgabe folgen. Nur weil es letztes Mal bequem war, ist es diesmal nicht automatisch unbedenklich.

## Abnahmeliste

- [ ] Du kannst erklären, was die letzte Freigabeanfrage getan hätte
- [ ] Du weißt, wo du die Sandbox-Stufe änderst und eine neue Sitzung startest
- [ ] Die Teamdokumentation nennt, welche Befehle verboten sind und welche erwartbar automatisch durchlaufen

Am Anfang ist es meist stabiler, Freigabe und Sandbox der CLI eher vorsichtig einzustellen. Erst wenn du wirklich weißt, was du freigibst, lockerst du Schritt für Schritt.

## Quellen
- [OpenAI: Sandboxing](https://learn.chatgpt.com/docs/sandboxing)
- [OpenAI: Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)
