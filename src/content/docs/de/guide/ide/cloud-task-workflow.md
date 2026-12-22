---
legacyVerification:
  status: "verified"
  products: "IDE, Cloud"
  checkedAt: "2026-11-19"
title: Cloud-Aufgaben in der IDE
description: Delegiere Langzeitaufgaben aus der IDE an Codex Cloud und kehre zu einem prüfbaren Ergebnis zurück.
sidebar:
  order: 60
locale: de
source_locale: zh-CN
source_revision: '2f19726'
translation_status: draft
translated_at: '2026-12-22'
---

Die IDE kann schnelle Iterationen lokal ausführen und zugleich eine Verbindung zu Codex im Web herstellen, um längere Aufgaben an Cloud zu delegieren. Der Einstieg bleibt im Editor, Ausführungsumgebung, Repository-Zustand und Netzwerkgrenzen liegen danach jedoch in der Cloud.

## Wann delegieren?

| Lokal bleiben | An Cloud delegieren |
|---|---|
| Die aktuelle Auswahl muss schnell und wiederholt angepasst werden | Die Aufgabe umfasst viele Schritte und läuft lange |
| Du musst sofort lokal prüfen und willst die aktuellen Änderungen nicht hochladen | Die Eingaben liegen bereits im Remote-Repository oder dürfen nachweislich mit dem IDE-Handoff hochgeladen werden |
| Lokale Spezialwerkzeuge sind erforderlich | Abhängigkeiten und Verifikation lassen sich in der Cloud-Umgebung reproduzieren |
| Du musst den Prozess in Echtzeit bedienen | Du möchtest lokal währenddessen an etwas anderem arbeiten |

Unterscheide zuerst den Einstieg: Eine direkt im Web bzw. aus einem Remote-Repository erstellte Aufgabe geht vom gewählten Repository, Branch oder Commit aus und liest keine lokalen Dateien automatisch. Nutzt du den Cloud-Handoff aus der IDE, wird der aktuelle Gesprächskontext mit übergeben, **der lokale Quellcodeänderungen enthalten kann**. Laufende lokale Prozesse wandern nicht mit. Prüfe vor der Delegation Diff, nicht versionierte Dateien und Kontext und bestätige, was hochgeladen werden darf; Zugangsdaten gehören weder in Dateien noch in Diffs oder Prompts.

## Checkliste vor der Delegation

- [ ] Du bist mit einem ChatGPT-Konto angemeldet; Codex Cloud akzeptiert keine API-Key-Anmeldung
- [ ] GitHub ist verbunden oder du verwendest die derzeit unterstützte GitLab-Beta-Integration
- [ ] Die Cloud-Umgebung kann Installations- und Verifikationsskripte ausführen
- [ ] Erforderliche Variablen und Secrets sind in der Umgebung konfiguriert und stehen nicht im Prompt
- [ ] Lokaler Diff, nicht versionierte Dateien und Gesprächskontext sind geprüft, und der mit dem Handoff hochladbare Inhalt ist freigegeben
- [ ] Ziel, erlaubte Pfade, Verbote und Abnahmebefehle sind eindeutig beschrieben

## End-to-End-Beispiel

```text
Ziel: Behebe im Wiederholungsmodul den Fehler, durch den nach Erreichen des Limits noch einmal gewartet wird.
Ausgangspunkt: Repository acme/retry-service, Branch fix/retry-limit.
Umfang: Ändere nur src/retry.ts und die zugehörigen Tests.
Einschränkungen: Keine Abhängigkeiten aktualisieren, öffentliche API nicht ändern und nicht nach main pushen.
Abnahme: Führe pnpm test -- retry und pnpm typecheck aus; zeige Diff und Befehlsergebnisse.
```

Empfohlener Ablauf:

1. Füge in der IDE relevante Dateien oder eine Auswahl hinzu und bestätige zunächst die Problemgrenzen.
2. Wähle Cloud, um die längere Aufgabe fortzusetzen.
3. Prüfe Plan, Fortschritt und Verifikationsergebnisse in Cloud.
4. Kehre zur IDE oder ins Web zurück und prüfe das reviewfähige Ergebnis.
5. Rufe den Branch ab oder übernimm die Änderungen über einen PR.
6. Teste erneut in einer vertrauenswürdigen lokalen Umgebung und führe vor dem Zusammenführen ein manuelles Review durch.

„Abgeschlossen“ in Cloud bedeutet nur, dass die Remote-Ausführung beendet ist. Es bedeutet nicht, dass der Code zusammengeführt werden kann. Unterschiede bei Abhängigkeiten, Betriebssystem oder Zugangsdaten zwischen Remote, lokal und CI können weiterhin Probleme aufdecken.

## Konflikte und Sicherheit

- Lass lokale und Cloud-Ausführung nach der Delegation nicht dieselbe Datei gleichzeitig ändern.
- Füge keine Produktionszugangsdaten in Prompts ein; verwende Secrets der Umgebung.
- Behandle Netzwerkzugriff in Cloud nicht als Standardfunktion; konfiguriere die Allowlist der Umgebung.
- Push, PR-Erstellung und Zusammenführung sind getrennte Aktionen. Die Zusammenführung benötigt weiterhin ein menschliches oder CI-Gate.

Lies als Nächstes [Cloud-Umgebungen](/de/guide/web-and-cloud/cloud-environments/) und [Pull Requests erstellen](/de/guide/web-and-cloud/create-pull-requests/).

## Offizielle Grundlage

- [Codex IDE](https://learn.chatgpt.com/docs/codex/ide)
- [Codex Cloud](https://learn.chatgpt.com/docs/cloud)
- [Prompting: Kontextübergabe von der IDE an die Cloud](https://learn.chatgpt.com/docs/prompting)
