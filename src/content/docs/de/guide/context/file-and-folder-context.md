---
title: Datei- und Ordner-Kontext
description: Relevante Dateien benennen und irrelevantes Rauschen vermeiden.
locale: de
source_locale: zh-CN
source_revision: '102caf2'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 20
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; mitgelieferte lokale Beispieldaten."
  summary: "Die Vorschau schreibt nichts; eine temporäre Kopie übt Verschieben, Zurücksetzen je Eintrag und Ablehnung bei Konflikten."
  evidence:
    - label: "Stichprobe, Abnahmekriterien und erneute Ausführung"
      href: /downloads/file-organizer/README.md
assets:
  - path: /downloads/file-organizer/file-organizer-1.0.0.zip
    purpose: "Vorschau für 6 Dateien, 3 genehmigte Verschiebungen und Zurücksetzen auf einer Kopie"
    license: CC0-1.0
    version: 1.0.0
---

Sag nicht nur „änder mal was“ — sag Codex, welche Dateien es ansehen und welche es meiden soll.

Du weißt vielleicht, dass das Problem in einem Verzeichnis liegt; ohne klaren Rahmen zieht Codex oft Irrelevantes mit.

<span id="organize-files"></span>

## Durcheinander ordnen: erst eine Vorschauliste

Auf dem Desktop liegen zwei Belege mit gleichem Namen, einer über 36 Yuan, einer über 30. Sie wollen das Material sortieren, nicht Codex raten lassen, welcher bleibt. [Übungspaket Dateiordnung (ZIP) herunterladen](/downloads/file-organizer/file-organizer-1.0.0.zip), entpacken und den enthaltenen Ordner öffnen. Üben Sie mit den 6 Dateien darin, nicht mit Ihrem Download-Ordner. Namen und Inhalte sind in vereinfachtem Chinesisch.

<figure class="workshop-illustration">
  <img src="/illustrations/en/organize-files.webp" srcset="/illustrations/en/organize-files-560.webp 560w, /illustrations/en/organize-files.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Zwei Belege mit demselben runden Stempel liegen an verschiedenen Orten, auf dem Tisch und im Ablagefach, daneben eine anpassbare Ordnungsliste." loading="lazy" decoding="async">
  <figcaption>Gleicher Name ist kein Grund zum Überschreiben. Erst beide aktuellen Orte in die Vorschau schreiben, dann entscheiden, was verschoben wird.</figcaption>
</figure>

Das Paket hat zwei Namensregeln: `纪要-*.md` (Protokolle) kommt nach `会议`, `票据-*.csv` (Belege) nach `账单`. Gleichen Sie die Originalnamen ab, ohne Schriftzeichen umzuwandeln.

**Zuerst nur lesen; senden Sie Codex Folgendes:**

```text
Lies zuerst die Sortierregeln in README.md, lies dann starter/inbox nur und liste für jede Datei den aktuellen Ort, das vorgeschlagene Ziel und den Grund auf. Die beiden Präfixregeln gelten nur für das Wurzelverzeichnis; übernimm die Zielordnernamen wie im Paket; bereits in Unterordnern liegende Dateien bleiben. Bei doppelten Namen oder unklarem Zweck bleibt die Datei liegen, und du nennst, was du mich fragen musst. Stelle die Vorschau in den Chat und halte dort an: nichts verschieben, anlegen oder löschen.
```

**Sie genehmigen:** Vergleichen Sie mit `solution/preview.csv`: 3 Dateien dürfen verschoben werden; die gleichnamigen Belege, der bereits abgelegte Beleg und der Zettel mit unklarem Zweck bleiben liegen. Ist einer der gleichnamigen Belege mit „überschreiben“ oder „Duplikat entfernen“ markiert, weisen Sie die Liste zurück.

Nach der Prüfung senden Sie: **„Ich genehmige diese 3. Führe im Paketverzeichnis `python3 scripts/organize.py rehearse --approve` aus und zeig mir die tatsächlichen Verschiebungen und das Ergebnis des Zurücksetzens.“** Das Skript ordnet nur eine neu angelegte temporäre Kopie. Prüfen Sie zwei Dinge: Verschoben wurden genau die 3 Einträge der Liste, und nach dem Zurücksetzen stimmen alle Pfade, Ordner und Inhalte mit dem Ausgangszustand überein.

## Warum der Rahmen zählt

Zu großer Rahmen → oft gleichzeitig:

- viele irrelevante Dateien gelesen
- Kontext von Unwichtigem belegt
- ähnliche Datei als Ziel missverstanden
- Änderungsrahmen über Erwartung hinaus

Datei- und Ordner-Kontext = Grenze ziehen.

## Warum Dateirahmen klar sein müssen

Denk an jemanden, den du in ein Büro schickst:

- „Such mal“ → vielleicht wird die halbe Etage durchwühlt
- „Nur der blaue Ordner im dritten Schrank“ → viel effizienter

Bei Codex ebenso: Je klarer der Rahmen, desto weniger Raten.

## Einfaches Beispiel

Relevante Pfade benennen:

```text
Bitte nur src/components/Button.tsx und die zugehörige Testdatei lesen, nicht das ganze Repository scannen.
```

Das sagt zugleich:

- wohin schauen
- wohin nicht
- Rahmen nicht selbst ausweiten

## Häufige Missverständnisse

### 1. Mehr relevante Dateien = besser?

Zu wenig → Raten; zu viel → Fokus verwässert.
Besser: **nur das, was die aktuelle Aufgabe wirklich braucht.**

### 2. Ich weiß nicht, welche Dateien relevant sind?

Zuerst den Rahmen eingrenzen lassen — mit klarem Zweck:

```text
Finde zuerst Dateien zur Login-Button-Optik; noch keine Änderungen vornehmen.
```

Erst lokalisieren, dann ausführen — stabiler als „ganz Repo suchen und gleich ändern“.

### 3. Ohne Rahmen egal — es findet schon?

Es kann suchen, Preis meist:

- mehr lesen
- langsamer
- ähnliche Dateien mitziehen
- unerwartete Stellen ändern

### 4. Verzeichnis und Datei immer beide nennen?

Nicht zwingend — so konkret wie möglich:

- Datei bekannt → Datei nennen
- ungefähre Region → zuerst Verzeichnis
- völlig unklar → zuerst nur lokalisieren und erklären lassen

## Drei Dinge, die im Prompt oft fehlen

Wenn du zu weitreichende Änderungen befürchtest, ergänze:

1. Welche Dateien/Verzeichnisse nur ansehen
2. Was nicht scannen
3. Vor dem Ändern listen, welche Dateien betroffen wären

In der IDE: Workspace-Wurzel korrekt?

## Direkt nutzbare Formulierung

```text
Zuerst nur `src/pages/home/` und `src/components/Hero.tsx` ansehen.
Nicht `backend/` und `scripts/` scannen.
Brauchst du weitere Dateien, sag zuerst warum — dann weiter.
```

Dateirahmen angeben = weniger Raten, Rauschen und Fehländerungen.
