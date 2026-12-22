---
legacyVerification:
  status: "verified"
  products: "ChatGPT Web / mobile App / Desktop-App; CLI und IDE nur für Vorbereitung und Tests, ohne Verwaltungsoberfläche"
  checkedAt: "2026-11-19"
title: Automations und Scheduled tasks
description: Führe bereits verifizierte Aufgaben in ChatGPT zeitgesteuert oder durch unterstützte App-Ereignisse aus.
locale: de
source_locale: zh-CN
source_revision: 'f31f352'
translation_status: draft
translated_at: '2026-12-22'
---

Automations können nach Zeitplan laufen und in berechtigten Konten auch durch unterstützte App-Ereignisse ausgelöst werden. Sie eignen sich für regelmäßige Berichte, fortlaufende Nachverfolgung und begrenzte Ereignisströme; sie sind weiterhin nicht gleichbedeutend mit beliebigen Webhooks oder allgemeiner CI-Automatisierung.

![Illustration: ein Förderband im Kreis unter einer großen Uhr und einem Kalender – eine geprüfte Aufgabe läuft planmäßig und erzeugt einen Bericht, den ein menschlicher Prüfer abnickt und jederzeit pausieren kann](/illustrations/de/automations-schedule.webp)

## Zuerst die Eignung prüfen

| Geeignet | Nicht geeignet |
|---|---|
| Stabile Eingabequellen und prüfbare Ausgaben | Problem muss bei jedem Lauf neu definiert werden |
| Zeit-/intervallgesteuert oder Ereignisse unterstützter Apps | Beliebige eigene Webhooks, nicht unterstützte Repository-Ereignisse |
| Schreibgeschützte Prüfung, Zusammenfassung oder Entwurf | Unbeaufsichtigte Zusammenführung in den Haupt-Branch oder Massenlöschung |
| Eindeutiger Zustand „keine Änderung“ und Abbruchbedingungen | Unbegrenzte Wiederholung nach einem Fehler |

## Aktuelle Verwaltungsoberflächen

- Erstellt und verwaltet werden sie über die derzeit verfügbaren Einstiege in ChatGPT Web, mobil oder in der Desktop-App; welcher Einstieg verfügbar ist, hängt von Konto, Tarif und Einführungsstand ab.
- Codex CLI und IDE-Erweiterung besitzen keine Verwaltungsoberfläche für Scheduled. Dort kannst du Prompt, Skill oder Skript zunächst testen.
- In der Desktop-App kann eine Aufgabe ein lokales Projekt oder einen isolierten Worktree verwenden. Dafür müssen Rechner und App laufen und das Projekt weiterhin auf dem Datenträger vorhanden sein.
- Scheduled tasks im Web können hochgeladenen Kontext, verbundene Werkzeuge, Skills und Plugins verwenden, aber nicht direkt auf lokale Ordner zugreifen.

## Drei Auslösergrenzen

| Typ | Beispiel | Passender Einstieg |
|---|---|---|
| Zeitgesteuert | Jeden Montag einen Bericht erzeugen | Scheduled task |
| Ereignis einer unterstützten App | GitHub PR review, comment, commit update, merge; unterstützte Ereignisse wie bei Gmail/Slack | Automation / Team Task, maßgeblich ist das aktuelle Konnektormenü |
| Beliebige Repository-/Systemereignisse | Eigene Webhooks, beliebige push-Pipelines | CI, GitHub Actions, Webhook oder SDK |

## Seiten dieser Gruppe

- [Vollständige Anleitung zu Scheduled tasks](/de/skills/automations/scheduled-tasks/): Ausführungsart wählen, beständigen Prompt schreiben und Berechtigungen sowie Abnahme konfigurieren

## Offizielle Quellen

- [OpenAI: Scheduled tasks](https://learn.chatgpt.com/docs/automations)
- [OpenAI: What’s new](https://learn.chatgpt.com/docs/whats-new)
