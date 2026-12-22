---
legacyVerification:
  status: "verified"
  products: "Cloud"
  checkedAt: "2026-11-19"
title: Secrets und Umgebungsvariablen
description: Unterscheide direkte Umgebungsvariablen und network secrets in Cloud und verstehe Sichtbarkeit des echten Werts, Ersetzung durch den Proxy und Netzwerkgrenzen.
sidebar:
  order: 30
locale: de
source_locale: zh-CN
source_revision: 'dbcba7c'
translation_status: draft
translated_at: '2026-12-22'
---

Cloud unterscheidet derzeit zwischen direkter environment variable und network secret. Entscheidend ist nicht mehr „nach dem Setup wird alles gelöscht“, sondern ob Programme in der Aufgabe den echten Wert lesen können, wann der Proxy ihn einsetzt und wohin die Anfrage gehen darf.

| Typ | Was Agent/Programm sieht | Phase | Geeignete Inhalte |
|---|---|---|---|
| Environment variable | Programme in der Umgebung können den echten Wert lesen | Setup- und Aufgabenphase, je nach Umgebungskonfiguration | Nicht vertrauliche Konfiguration; oder temporäre Zugangsdaten mit kleinen Rechten, deren echter Wert wirklich gelesen werden muss |
| Network secret | Der Agent sieht einen Platzhalter; der Netzwerkproxy setzt in passenden Anfragen den echten Wert ein | Setup- und Aufgabenphase nutzbar | HTTPS-Authentifizierung gegenüber ausdrücklich erlaubten Domains |

Ein network secret ist weder „in der Aufgabenphase nicht vorhanden“ noch eine Variable, deren echten Wert beliebige Programme direkt lesen. Der Proxy ersetzt den Platzhalter nur bei HTTPS-Anfragen an erlaubte Ziele; Domains, Ports, Methoden und Berechtigungen der Zugangsdaten sollten weiterhin minimal sein.

## Beispiel: Zugriff auf ein privates Paket-Repository

Prüfe zuerst ein network secret: Erlaube nur die Domain der privaten Registry und lass den Proxy den Platzhalter ersetzen, wenn der Paketmanager Anfragen an dieses HTTPS-Ziel sendet. Gib die Variable nicht in Protokollen aus und öffne keine sachfremden Domains.

Nur wenn ein Werkzeug den echten Token-Wert im Prozess lesen muss und das nicht über den Netzwerkproxy geht, kommt eine direct environment variable infrage, mit nur lesenden, kurzlebigen Zugangsdaten kleinsten Umfangs. Dann gilt ausdrücklich: Programme und Unterprozesse der Aufgabe können mit dem echten Wert in Berührung kommen; beschreibe ihn nicht als etwas, das vor dem Agent automatisch verschwindet.

## Falsches Beispiel

```text
Den Produktionswert API_KEY als normale Umgebungsvariable konfigurieren
und den Agent mit curl echte Bestellungen über eine externe Schnittstelle prüfen lassen.
```

So können Programme der Aufgabe den vertraulichen Wert lesen, und bei geöffnetem Netzwerk entsteht ein Risiko für Abfluss oder Fehlbedienung. Verwende stattdessen Test-Fixtures, Mocks oder temporäre Zugangsdaten mit minimalen Rechten; ist nur eine Authentifizierung gegenüber einem festen HTTPS-Dienst nötig, nimm vorrangig ein network secret mit Domainbeschränkung.

## Konfiguration prüfen

1. Liste auf, welche Werte Setup- und Aufgabenphase jeweils wirklich brauchen.
2. Ist nur eine Authentifizierung gegenüber einem festen HTTPS-Ziel nötig, nimm vorrangig ein network secret.
3. Nutze eine direct environment variable nur, wenn ein Programm den echten Wert lesen muss, und verkleinere die Rechte der Zugangsdaten.
4. Schreibe Werte nicht in Prompt, Issue, PR, Repository oder `AGENTS.md`.
5. Führe einen Secret-Scanner aus und prüfe die Setup-Protokolle.
6. Rotiere Zugangsdaten regelmäßig und lösche nicht mehr benötigte.

Das Setup läuft in einer eigenen Bash-Sitzung; ein temporäres `export` im Skript wird nicht automatisch Teil der Umgebungskonfiguration. Werte, die spätere Aufgaben brauchen, deklarierst du in der Umgebungskonfiguration, statt dich auf den temporären Zustand einer Setup-Shell zu verlassen.

## Beziehung zu CI

GitHub Actions Secrets und Codex Cloud Secrets sind getrennte Speichersysteme und werden nicht automatisch synchronisiert. Gleiche Variablen**namen** können die Dokumentation vereinfachen. Kopiere aber nicht dasselbe Produktionstoken mit weitergehenden Berechtigungen, als die Aufgabe braucht.

## Vorgehen nach einer Offenlegung

Widerrufe oder rotiere die Zugangsdaten sofort und entferne offengelegte Inhalte anschließend aus Protokollen, Chats, Issues und Git-Historie. Das Löschen der aktuellen Datei widerruft ein bereits verbreitetes Secret nicht.

## Offizielle Grundlage

- [Cloud environments: variables and secrets](https://learn.chatgpt.com/docs/environments/cloud-environments)
