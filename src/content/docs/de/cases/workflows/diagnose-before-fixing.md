---
title: Zuerst diagnostizieren, dann fixen
description: "Produktionsprobleme und hartnäckige Bugs — zuerst eine Beweiskette aufbauen, dann eingreifen."
locale: de
source_locale: zh-CN
source_revision: '884f0ca'
translation_status: draft
translated_at: '2026-12-22'
legacyVerification:
  status: verified
  products: "App / CLI / IDE / Cloud"
  basis: Kreuzgeprüft gegen die bereits geprüften Kapitel zu Planung, Qualität und Fehlerwiederherstellung. Diese Seite bestätigt nur die stabile Diagnosemethode „zuerst Beweiskette, dann minimale Korrektur“
    und hängt nicht an einer konkreten Produkt-Client-Implementierung.
  checkedAt: '2026-07-26'
---

Wer einen Bug ändert, bevor die Ursache bestätigt ist, bringt leicht zugleich sachfremde Änderungen hinein und nimmt späteren Urteilen den Vergleich. Unser redaktioneller Vorschlag lautet: **Symptom → Hypothese → Evidenz → minimale Korrektur**. Diese Website führt keine Statistik zur „Nacharbeitsquote“; die Reihenfolge soll die Überprüfbarkeit erhöhen und ist keine Wirkungsgarantie.

## Wann verwenden

- Testfehlerursache unklar
- Produktionsalarme, Nutzer melden «sporadisch»
- Problem bleibt nach dem letzten Fix bestehen

## Schritte

### 1. Änderungen einfrieren

```text
Ändere vorerst keinen Geschäftscode. Auflisten: Reproduktionsschritte, relevante Logs, kürzlich verwandte Commits.
```

### 2. Umfang verkleinern

- Bisection: Welcher Commit hat es eingeführt?
- Isolation: Minimales Reproduktions-Repository oder Testfall

### 3. Hypothesen bilden

Von Codex verlangen:

```text
Hypothese A: … Überprüfungsweise: …
Hypothese B: … Überprüfungsweise: …
```

### 4. Hypothesen prüfen (bevorzugt nur lesend)

Gezielte Tests ausführen, temporäre Logs (wegwerfbarer Branch), Monitoring lesen.

### 5. Minimale Korrektur

Nur eine Root Cause pro Durchgang; «nebenbei refactoren» vermeiden.

### 6. Regressionsüberprüfung

Ursprünglich fehlgeschlagener Fall + Nachbarszenarien + Tests gegen Wiederauftreten.

## Prompt-Vorlage

```text
Nach «zuerst diagnostizieren, dann fixen»:
1. Lies @path/to/failing-test und die Implementierung, erkläre die Fehlerursache (Stack-Zeilennummern zitieren)
2. Gib 2 Hypothesen und wie sie nur lesend überprüft werden
3. Nach meiner Bestätigung der Hypothese den Fix schreiben; danach nur relevante Tests laufen lassen
```

## Verhältnis zu EPXV

Diagnose ist eine vertiefte **Erkunden**-Phase; in der Planungsphase muss auch klar sein, wie man zurückrollt, wenn die Hypothese falsch war.

## Häufige Fehler

- Code ändern, bevor reproduziert
- Ein Patch für drei Probleme zugleich → nicht reviewbar
- Temporäre Logs löschen, ohne dauerhafte Tests nachzuziehen
