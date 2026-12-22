---
title: Dokumentationssite mit Prüfung refactoren
description: "Eine Astro/Starlight-Dokumentation in kleinen Schritten umbauen; an einer chinesischen Seite und zwei Übersetzungen üben, sie als veraltet zu markieren, den Text zu korrigieren und einen gemeinsamen Download zu prüfen."
locale: de
source_locale: zh-CN
source_revision: '6873734'
translation_status: draft
translated_at: '2026-12-22'
caseCategory: development
directoryOrder: 75
contentType: case
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Darwin arm64, Standardbibliothek von Python 3.12.11."
  summary: "Nur die Übung zur Übersetzungsabweichung wurde ausgeführt. Das fehlerhafte Beispiel endet mit 1, nach seitenweiser Prüfung mit 0; drei Regressionstests bestehen. Die Build-Schritte der Website sind Beispiele; kein unabhängiges Übersetzungslektorat und kein Client-Test."
  evidence:
    - label: "Offline-Prüfbefehle, erwartete Fehler und tatsächliche Ergebnisse"
      href: /downloads/translation-drift/validation/run.md
assets:
  - path: /downloads/translation-drift/translation-drift-1.0.0.zip
    purpose: "Eine chinesische Seite, zwei absichtlich falsche Übersetzungen, ein Offline-Prüfskript und Referenzen zur seitenweisen Prüfung"
    license: CC0-1.0
    version: 1.0.0
---

Dieser Fall zeigt eine **Content-Engineering**-Aufgabe: Mehrdatei-Markdown, Sidebar-Config, Build-Überprüfung. Der Stack ähnelt diesem Handbuch; das Muster lässt sich auf jede Static Site übertragen.

Nur Übersetzungen aktualisieren üben? Springen Sie zur [Offline-Übung mit einer Seite und zwei Übersetzungen](#translation-drift); eine Website müssen Sie dafür nicht aufsetzen.

## Metadaten

| Feld | Wert |
|---|---|
| Bereich | Content-Erstellung / Docs-Engineering |
| Einstieg | CLI oder IDE |
| Risiko | mittel (viele Links und Navigation) |
| Dauer | 1–3 Stunden (je nach Umfang) |

Vorlage: [Fallvorlage](/de/cases/use-cases/case-study-template/)

## Hintergrund

Nach einem neuen Kapitel muss die Docs-Site:

1. Sidebar-Slugs in `astro.config` aktualisieren
2. Relative Links im Text korrigieren
3. `npm run build` fehlerfrei durchlaufen

Menschen übersehen leicht Slugs; hier kann ein Agent **eine Checkliste abarbeiten und das Ergebnis durch den Build prüfen**.

## Vorbereitung

- [ ] Sauberer Git-Branch
- [ ] Lokal `npm run build` erfolgreich
- [ ] Neue Seitenpfade und Zielposition in der Sidebar notiert

## Aufgaben-Prompt (Beispiel)

```text
Ziel: environment-variables.md für 12-reference anlegen und in Sidebar sowie Index-Links einbinden.
Einschränkungen: Nur src/content/docs und astro.config.mjs ändern; keine Dependency-Upgrades.
Akzeptanz: npm run build erfolgreich; keine toten Links.
Schritte: Zuerst Config, dann md, zuletzt 12-reference/index.md aktualisieren.
```

## Ausführungs-Hinweise

- **Zuerst Config, dann Inhalt**: verhindert Build-Fehler wegen missing slug
- Pro Batch 3–5 Dateien committen — leichter zu reviewen
- [Erkunden—Planen—Ausführen—Überprüfen](/de/cases/workflows/explore-plan-execute-verify/) nutzen

## Prüfung

- [ ] Jeder Sidebar-Slug hat eine passende Datei
- [ ] Interne Links folgen der Relativpfad-Konvention
- [ ] Build-Log ohne Starlight-Warnungen (falls das Team Null-Warnungen verlangt)

<a id="translation-drift"></a>

## Der chinesische Ausgangstext wurde geändert: Wie lehren andere Sprachen nicht mehr den alten Weg?

In einem chinesischen Warenkorb-Skript wurde aus „Original ändern“ gerade „erst kopieren, nur die Kopie ändern“, und die Checkliste zum Download ist jetzt v2. Englische Leser beschädigen weiter das Original, japanische klicken im letzten Schritt auf eine Liste, die es nicht gibt. Beide Seiten bauen fehlerfrei; `reviewed` an einer Übersetzung heißt nur, dass sie beim letzten Mal jemand gesehen hat.

<figure class="workshop-illustration">
  <img src="/illustrations/en/translation-drift.webp" srcset="/illustrations/en/translation-drift-560.webp 560w, /illustrations/en/translation-drift.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Drei Karten mit unterschiedlichen Markierungen, verbunden mit einem Quellordner und einer Download-Ablage; eine Lupe prüft die Verbindungen." loading="lazy" decoding="async">
  <figcaption>Der Versionsvermerk mahnt zum Nachsehen; welche Datei zu ändern und was herunterzuladen ist, prüft man im Text.</figcaption>
</figure>

[Offline-Übung mit einer Seite und zwei Übersetzungen herunterladen (ZIP, v1.0.0)](/downloads/translation-drift/translation-drift-1.0.0.zip). Entpacken und ein Terminal im Verzeichnis mit `drift.py` öffnen; nötig sind nur Python 3.10+ und etwa 20–30 Minuten. Führen Sie die Befehle einzeln aus; unter Windows kann `python3` durch `py -3` ersetzt werden. Die Seiten der Übung sind auf Chinesisch, Englisch und Japanisch.

```sh
python3 drift.py init
python3 drift.py check
python3 drift.py mark-stale
```

Der erste legt nur ein neues `work/` an und bewahrt die Originale. Der zweite sollte mit **1** enden: Englisch meldet `EDIT_TARGET`, Japanisch `DOWNLOAD`, beide `REVIEW`. Vergleichen Sie `input/zh-before.md.txt` mit `work/zh.md` und unterscheiden Sie „die zu ändernde Datei hat gewechselt“ von „die Liste hat gewechselt“. Der dritte markiert beide Übersetzungen als `stale` und **behält die alte `source_revision`**; ein Etikett zu ändern ändert die Übersetzung nicht.

| Welche Seite | In der Kopie nur dies ändern | Prüfung |
|---|---|---|
| `work/en.md` | In Schritt 2 `starter/cart.js` → `work/cart.js` | Lesen Sie die Übersetzung: Wird zuerst kopiert und dann nur die Kopie geändert? „Nur“ nicht weglassen und das Original nie als Änderungsziel nennen. |
| `work/ja.md` | Download-Ziel `/ja/downloads/cart-check-v2.txt` → `/downloads/cart-check-v2.txt` | Gemeinsame Dateien bekommen kein Sprachpräfix. Öffnen Sie `work/public/downloads/cart-check-v2.txt` und prüfen Sie, dass es die neue Liste ist. |

Korrigieren Sie zuerst Englisch und führen Sie `python3 drift.py check` aus: Der Zielfehler verschwindet, `stale` muss bleiben. Nach dem Satz-für-Satz-Abgleich bestätigen Sie jeweils nur eine Sprache; setzen Sie das tatsächliche Prüfdatum ein:

```sh
python3 drift.py review en --date 2026-11-30
python3 drift.py check
# Erst jetzt Japanisch korrigieren und zur Prüfung die Liste öffnen.
python3 drift.py review ja --date 2026-11-30
python3 drift.py check
```

Zwischendurch `en: OK`, Japanisch noch rot, Exit **1**; erst am Ende `en: OK` und `ja: OK`, Exit **0**. Jede Prüfung aktualisiert `source_revision`, `translation_status` und `reviewed_at`. Sichern Sie rote und grüne Ausgabe sowie die zwei Textunterschiede. Ohne Korrektur schlägt `review` fehl, und Rot darf man auch nicht durch massenhaftes Auffrischen der Versionsnummern beseitigen.

**Lassen Sie kein grünes Licht die Übersetzung für Sie lesen.** Würde aus „only“ ein „never“, blieben die Pfade gleich und das Prüfskript könnte bestehen. Es prüft nur Pfade, Links und Prüfvermerke dieser Übung. `reference/` enthält zwei Referenzergebnisse; `python3 test_drift.py` spielt alles in einem temporären Verzeichnis nach, ohne Ihre Kopie anzufassen. Für die eigene Website übernehmen Sie „betroffene Seiten auflisten → als veraltet markieren → Text korrigieren und manuell prüfen → Sprache für Sprache bestätigen“, nicht das Übungsskript als Stempel für die ganze Website.

## Fehlerwiederherstellung

| Problem | Vorgehen |
|---|---|
| Sidebar-Slug-Fehler | Gegen Astro-Docs Slug anpassen oder md ergänzen |
| Tote Links | Zielpfad `grep`en; Link ändern oder Seite nachlegen |
| Build-OOM | In Batches ändern; lokal Node-Speicher erhöhen |

## Retro

- Beim dritten Mal «neues Kapitel + Sidebar» als Skill verstetigen
- ROADMAP-Punkte abhaken, damit Docs und Plan nicht auseinanderlaufen

## Referenzquellen
- Tatsächlicher M2-Docs-Iterationsablauf dieses Repos
