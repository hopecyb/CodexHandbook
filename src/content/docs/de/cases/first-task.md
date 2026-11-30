---
caseCategory: office
directoryOrder: 120
contentType: case
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Diese Seite ist eine risikoarme Einstiegsübung im Handbuch: beschränkt auf das Ändern einer einzelnen Datei, ohne Netz, mit der Anforderung, den Diff zu lesen und jedes Akzeptanzkriterium zu prüfen. Die zugehörigen Vorkapitel (Installation, Übungsprojekt, Überprüfung) wurden kreuzgeprüft; der Inhalt hängt nicht von produktspezifischen Versionsdetails ab."
  checkedAt: "2026-07-26"
title: Erste Aufgabe
description: Mit einem klaren Prompt eine kleine Änderung abschließen und das Ergebnis prüfen lernen.
locale: de
source_locale: zh-CN
source_revision: '5d823cf'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
---


Das folgende Beispiel geht standardmäßig von der **Desktop-App** aus; CLI und IDE können denselben Prompt verwenden.

## Metadaten

| Feld | Inhalt |
|---|---|
| Zielgruppe | Einsteiger |
| Client | Desktop-App (empfohlen) |
| Geschätzte Dauer | 15–20 Minuten |

## 1. Ziel und Kontext

**Ziel:** In einem Übungsprojekt eine sichere Dateiänderung durchführen.

**Erfolgskriterien:** Nur die angegebene Datei wird geändert, das Ergebnis entspricht der Akzeptanzbeschreibung, und du kannst den Diff lesen.

## 2. Vorbereitung

- Client installiert und angemeldet
- Öffne einen entbehrlichen Übungsordner und prüfe, ob `hello.md` darin liegt. Nur diese Datei darf Codex ändern.

## 3. Empfohlener Prompt

```text
Ziel: Am Ende von hello.md einen Abschnitt «Heutige Übung» mit einer Liste aus drei Stichpunkten anhängen.
Einschränkungen: Nur hello.md ändern; vorhandenen Inhalt nicht löschen; keine Netzwerkanfragen ausführen.
Akzeptanz: Am Dateiende erscheinen die Überschrift und genau drei Listeneinträge.
Wenn Informationen fehlen, frag mich zuerst; rate nicht.
```

## 4. Ausführung und Prüfung

1. Prüfe vor dem Absenden das Arbeitsverzeichnis und den Dateinamen. Bewahre den ursprünglichen Text zum Vergleich auf.
2. Ein gewöhnlicher Schreibvorgang kann ohne Rückfrage erfolgen. Erscheint eine Anfrage, prüfe, ob sie sich auf diese Übung beschränkt. Die verschiedenen Modi erklärt [Freigabe und Sandbox](/de/guide/cli/approvals-and-sandbox/).
3. Vergleiche die beiden Stände: Nur `hello.md` darf sich geändert haben. Der ursprüngliche Text bleibt erhalten; am Ende stehen die gewünschte Überschrift und genau drei Listenpunkte.

## 5. Nächste Schritte

- [Prompt-Grundlagen](/de/prompts/basics/)
- [Überprüfung](/de/guide/quality/)
- [Hier starten](/de/guide/start-here/)
