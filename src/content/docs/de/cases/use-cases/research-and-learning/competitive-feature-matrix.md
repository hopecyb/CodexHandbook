---
caseCategory: creation
directoryOrder: 85
contentType: case
level: beginner
audiences: [creator, team]
outputs: [markdown]
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "Die Musterlösung wurde für jede Zelle anhand von sieben fiktiven Textstellen geprüft. Modellausgaben und der Lernerfolg unabhängiger Leser wurden nicht getestet."
assets:
  - path: /downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip
    purpose: "Drei datierte fiktive Quelldokumente, eine leere Tabelle mit sechs Zellen, die Musterlösung und Hinweise zur Prüfung."
    license: CC0-1.0
    version: 1.0.0
title: "Fall: Wettbewerbs-Feature-Matrix"
description: "Zwei fiktive Produkte anhand von Kommentaren, Versionsverlauf und Export vergleichen. Jede Zelle belegen und bestätigte Aussagen von offenen Fragen trennen."
locale: de
source_locale: zh-CN
source_revision: "f57773f"
translation_status: reviewed
translated_at: "2026-11-30"
reviewed_at: "2026-11-30"
---

Dein Team sucht eine Aufgabenverwaltung. Dürfen Gäste kommentieren? Wie viele Tage bleiben frühere Versionen erhalten? Lässt sich die Aufgabenliste direkt als CSV exportieren? Gesucht ist keine Rangliste, sondern eine **Tabelle mit zwei Produkten und drei Fragen**. Andere sollen die Antworten prüfen und erkennen können, was beim Anbieter nachzufragen ist.

[Offline-Übung herunterladen (ZIP)](/downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip) · [Quellenauszüge ansehen](/downloads/competitive-feature-matrix/starter/sources.md) · [Leere Tabelle öffnen](/downloads/competitive-feature-matrix/starter/matrix.md)

## 1. Arbeitskopie anlegen

Entpacke das Archiv, kopiere `starter/` in einen neuen Ordner `work/` und öffne nur `work/`. Er enthält `sources.md` (sieben nummerierte Auszüge aus drei Dokumenten) und `matrix.md` (die leere Tabelle). Lass die Musterlösung zunächst geschlossen. Ein Texteditor reicht; auch mit Codex lässt sich die Übung offline bearbeiten.

Die chinesischen Unterlagen haben den Stand 2026-11-30. Vergleiche ausschließlich die fiktiven Team-Editionen von **纸桥 2.0** und **页舟 3.1**. Ein neueres Datum oder die Möglichkeit, eine Datei zu konvertieren, ist ein Hinweis, aber keine Produktzusage.

## 2. Eine Zelle ausfüllen, dann dieselbe Regel auf die übrigen fünf anwenden

Q1 erlaubt Gästen Kommentare, nicht aber Änderungen am Aufgabentext. Die erste Zelle für 纸桥 könnte lauten: **„Bestätigt: Eingeladene Gäste dürfen kommentieren, aber nicht den Aufgabentext ändern [Q1].“** „Gäste dürfen Aufgaben bearbeiten“ wäre trotz richtiger Quellenkennung falsch.

| Was ist belegt? | Eintrag in der Zelle |
|---|---|
| Eine Passage beantwortet die Frage für diese Version und Rolle ausdrücklich | „Bestätigt“, dazu Ja, Nein oder Zahlenwert, Quellenkennung und geltende Einschränkungen. |
| Zwei Quellen widersprechen sich bei derselben Frage | „Widersprüchliche Quellen – zu klären“; beide Aussagen und Kennungen nennen. Nicht anhand des Datums entscheiden. |
| Eine verwandte Funktion wird erwähnt, die Frage bleibt offen | „Unzureichende Angaben – zu klären“; die fehlende Information benennen und die nächstliegende Passage angeben. |

Beispielauftrag in `work/`:

```text
Lies nur sources.md und fülle nur matrix.md aus. Vergleiche die Team-Editionen von 纸桥 2.0 und 页舟 3.1. Bleibe offline und öffne die Musterlösung nicht.
Notiere für jede Zelle Status, Antwort oder Lücke und Quellenkennung. Behalte Einschränkungen wie Gast, Administrator und direkter Export bei.
Zitiere bei Widersprüchen beide Aussagen mit ihren Kennungen. Erfinde keine Aufbewahrungsdauer.
Formuliere unter der Tabelle für jeden offenen Punkt eine konkrete Frage an den Anbieter.
```

## 3. Vor der Übergabe jede Angabe zur Quelle zurückverfolgen

Suche für jede der sechs Zellen die Originalstelle in `sources.md`. Belegt die Wiederherstellung alter Versionen auch eine Anzahl von Tagen? Ist „nur XLSX“ dasselbe wie „CSV wird nicht erwähnt“? Sind bei widersprüchlichen Angaben zur selben Version beide Aussagen erhalten geblieben?

Öffne erst jetzt die [Musterlösung mit Erläuterungen](/downloads/competitive-feature-matrix/solution/matrix.md). Erwartet werden **4 bestätigte Antworten, 1 Widerspruch und 1 unzureichend belegte Antwort**. Das richtige Verhältnis allein reicht nicht: Jede Aussage braucht einen passenden Beleg, jeder der beiden offenen Punkte eine konkrete Rückfrage. Hast du aus „nicht angegeben“ ein „nicht unterstützt“ gemacht, korrigiere diese Zelle und notiere, was die Quelle tatsächlich belegt.

Gib deine eigene `work/matrix.md` ab, nicht die Musterlösung. Geprüft werden Zitate und Schlussfolgerungen, nicht der Testsieger.

## Optional: Mit echten Produkten arbeiten

Halte Version, Tarif, Rolle und Abrufdatum fest. Ersetze die fiktiven Auszüge durch offizielle Quellen und notiere zu jeder Stelle URL und Abschnitt. Trenne interne Testbeobachtungen von der öffentlichen Dokumentation. Lass ungeklärte Angaben offen, bis der Anbieter antwortet. Für eine wiederverwendbare Belegtabelle siehe den [Skill für quellenbasierte Recherche](/de/skills/examples/research-skill/) und die [Anleitung zur Quellenprüfung](/de/guide/quality/validate-sources/).
