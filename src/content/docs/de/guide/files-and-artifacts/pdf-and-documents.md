---
contentType: guide
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64, Python 3.12.14, Poppler 26.11.0, pdfplumber 0.11.9."
  summary: "Alle vier Seiten der beiden synthetischen Muster wurden gerendert, drei Zitate, seitenübergreifende Positionen und die beschädigte Bildstelle geprüft; kein Test anderer PDFs oder der Erkennungsrate eines Clients."
  evidence:
    - label: "Erstellung der Muster, seitenweises Rendern und Extraktionsprotokoll"
      href: /downloads/pdf-change-review/validation/record.md
assets:
  - path: /downloads/pdf-change-review/pdf-change-review-1.0.0.zip
    purpose: "Zwei Fassungen eines fiktiven Übergabehinweises, leerer Prüfbogen, Musterlösung je Punkt und Testmaterial"
    license: CC0-1.0（原创材料）；OFL-1.1（嵌入字体）
    version: 1.0.0
title: PDF und Dokumente
description: "Umfang, Werkzeuge und Abnahme, wenn Codex PDF-Dokumente liest, zusammenfasst oder erzeugt."
locale: de
source_locale: zh-CN
source_revision: 'e0deba4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
---

PDFs werden für Spezifikationen, wissenschaftliche Arbeiten, Scans und exportierte Berichte verwendet. Anders als reine Textdateien sind sie **strukturell komplex, groß und schwer als Diff zu prüfen**. Vereinbare deshalb gesondert, wie die Aufgabe bearbeitet werden soll.

Häufige Probleme: unvollständiges Strukturverständnis oder zu großer Umfang.

## Inhalt dieser Seite

- Wie der Agent PDF-Inhalt richtig „liest“
- [Zwei PDFs Klausel für Klausel abgleichen](#pdf-change-review)
- Format- und Pfadvereinbarungen beim Erzeugen/Ändern
- Abnahme: „Datei da“ ≠ „öffnet und stimmt“

## Warum PDF besonders knifflig ist

PDF kann gleichzeitig enthalten:

- Scan-Bilder
- Mehrspalten-Layout
- Kopf-/Fußzeilen
- Tabellen
- Bild-Text-Mischung

Je klarer „welchen Abschnitt, welches Ergebnis“, desto stabiler.

## PDF lesen

### Empfohlenes Vorgehen

1. **Pfad nennen**: `docs/spec.pdf` oder @-Verweis (clientabhängig)
2. **Ziel sagen**: Zusammenfassung, Kapitelabgleich, Tabellenextraktion
3. **Seiten oder Kapitel**: lange Docs begrenzen, Kontext sparen
4. **Sensibel**: Verträge, Ausweise usw. über [sensiblen Kontext](/de/guide/context/sensitive-context/)

### Grenzen

- Gescannte PDFs benötigen möglicherweise OCR; prüfe deren Ergebnisse manuell anhand von Stichproben
- Bei komplexen Layouts, mehreren Spalten und Fußnoten kann die Struktur verloren gehen
- Riesige PDFs nicht in einer Aufgabe — abschnittsweise oder zuerst Markdown-Gliederung

<span id="pdf-change-review"></span>

## Zwei PDF-Fassungen: Welche Klauseln haben sich wirklich geändert?

Vor einem Ausstellungsaufbau erhalten Sie zwei Fassungen eines Hinweises zur Exponatübergabe (《展品交接须知》). Wer die Stücke annimmt, will wissen, ob Arbeitskalender und Kistenetiketten zu ändern sind – nicht zwei jeweils flüssige Zusammenfassungen. Erstellen Sie mit dem [Offline-Übungspaket](/downloads/pdf-change-review/pdf-change-review-1.0.0.zip) einen dreizeiligen Prüfbogen; Veranstaltung und Material sind fiktiv und in vereinfachtem Chinesisch.

<figure class="workshop-illustration">
  <img src="/illustrations/en/pdf-change-review.webp" srcset="/illustrations/en/pdf-change-review-560.webp 560w, /illustrations/en/pdf-change-review.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Zwei Korrekturabzüge nebeneinander mit Markierungen auf verschiedenen Seiten und ein undeutlicher Abdruck unter der Lupe." loading="lazy" decoding="async">
  <figcaption>Erst dieselbe Klausel finden, dann den Wortlaut vergleichen; die Abbildung ist nicht das Übungsoriginal – maßgeblich sind die beiden PDFs.</figcaption>
</figure>

1. **Fassungen erkennen.** Öffnen Sie [Abzug A (alt)](/downloads/pdf-change-review/input/old.pdf) und [Abzug B (neu)](/downloads/pdf-change-review/input/new.pdf) nebeneinander, je 2 Seiten. Kopieren Sie den [leeren Prüfbogen](/downloads/pdf-change-review/starter/review.md), prüfen Sie nur die Klauseln eins bis drei und zählen Sie Fassungsvermerke oder Fußzeilen nicht als Klauseln.
2. **Nach Klauselnummer suchen, nicht nach Seite.** Notieren Sie alte Seitenzahl und Originalsatz, dann dieselbe Klausel in der neuen Fassung suchen. Verschwindet ein Satz von der alten Seite 1, schlagen Sie zuerst die neue Seite 2 auf. Ist kein Zeichen geändert, hat sich der Seitenverweis geändert, nicht das Vorgehen.
3. **Zurück aufs Blatt.** Vergrößern Sie „第三条　签收“ (Klausel drei, Empfangsbestätigung) auf der neuen Seite 2. Die Überschrift ist markierbar, der Text ein Bild; übernehmen Sie nur deutlich lesbare Zeichen und setzen Sie Klammern an beschädigte Stellen. Was ein Extraktionswerkzeug nicht gelesen hat, ist nicht gestrichen, und die alte Zahl kann nicht für die neue Fassung antworten.

```text
Gleiche input/old.pdf und input/new.pdf ab; fülle nur meinen Prüfbogen aus und ändere die Originale nicht.
Gib je Punkt alte Seite + Originalsatz, neue Seite + Originalsatz, Urteil (Inhalt geändert / nur Seite gewechselt / zu klären) und Auswirkung an.
Suche zuerst die Entsprechung nach Klauselnummer und sieh dann die tatsächliche Seite an; markiere Unlesbares und sage, welches Material noch fehlt.
Sage der annehmenden Person in zwei Sätzen: was jetzt zu ändern ist und was auf Bestätigung warten muss.
```

**Abnahme:** Verdecken Sie die Spalte „Urteil“: Kann eine andere Person es anhand der zwei Seitenzahlen selbst prüfen? Bei Klausel eins muss erkennbar sein, dass sich das Datum, nicht die Uhrzeit geändert hat; bei Klausel zwei sind beide Stellen mit demselben Satz zu finden; bei Klausel drei ist zu sagen, welches Feld fehlt und bei wem ein lesbares Original anzufordern ist. Danach die [Musterlösung](/downloads/pdf-change-review/solution/review.md) und das [Protokoll der vier Seiten](/downloads/pdf-change-review/validation/record.md) ansehen. Die Tabelle beantwortet nur auf dem Papier belegbare Unterschiede und beurteilt nicht die Wirksamkeit eines echten Vertrags.

## Häufige Missverständnisse

### 1. Ganzes PDF reinwerfen ≠ stabile Extraktion der Schwerpunkte

Bei Länge, komplexer Struktur, Scan-Seiten:

- Umfang begrenzen
- Aufgabe spezifizieren
- abschnittsweise

### 2. Scan-PDF ≠ Text-PDF

Scans sind oft auf OCR angewiesen. Fehler bei der Texterkennung können Zusammenfassung, Extraktion und Bewertung verfälschen.

### 3. PDF-Datei erzeugt ≠ fertig

Prüfen:

- Öffnet sich
- Kein Zeichensatz-Chaos
- Seiten, Inhaltsverzeichnis, Tabellen korrekt
- CJK-/chinesische Schriften wirklich eingebettet

## PDF erzeugen oder aktualisieren

| Weg | Geeignet für |
|---|---|
| Aus Markdown/LaTeX kompilieren | Tech-Docs, Reports (reproduzierbar) |
| Aus HTML drucken | einfache Layouts |
| Bibliothek (z. B. reportlab) | programmatische Belege, Labels |

Im Prompt klar:

- Ausgabepfad und Dateiname
- Seitenformat, Sprache, Schrift (bei chinesischen PDFs: Einbettung)
- Ob nach Git (große Binärdateien oft Artifact/Release)

## Direkt nutzbare Formulierung

```text
Bitte nur Seiten 12–18 von `docs/spec.pdf` lesen und Abnahmekriterien extrahieren.
Nicht das ganze Dokument zusammenfassen.
Bei OCR- oder Layout-Unsicherheit klar markieren.
```

## Repo-Strategie

- Große Binär-PDFs: **Git LFS** oder nicht ins Repo
- Unlesbarer Diff: Abnahme durch **Öffnen** + [Artefakte überprüfen](/de/guide/quality/verify-artifacts/)
- Generiertes: [Generierte Artefakte abnehmen](/de/guide/files-and-artifacts/generated-artifacts/)

## Häufige Fehler

- „Ein Wort im PDF ändern“ ohne editierbare Quelle (`.md` / `.tex`)
- Vertrauliche PDFs in ein öffentliches Repository stellen und anschließend in Cloud verarbeiten lassen
- Nur „Datei existiert“ prüfen, nicht öffnen

## Abnahmeliste

- [ ] PDF im vorgesehenen Leseprogramm oder in der Druckumgebung zu öffnen
- [ ] Seiten, TOC, kritische Tabellen wie erwartet
- [ ] Repo-Volumen und LFS-Policy teamkonform

Bei PDF: je klarer der Umfang, desto stabiler. Nach dem Erzeugen nicht nur „Datei da“ — öffnen und Inhalt prüfen.
