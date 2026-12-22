---
title: Recherche und Lernen
description: Einstieg zu Recherche-, Vergleichs- und Lernfällen mit Quellen — Fokus auf Suche, Zitation und Grenzen der Schlussfolgerung.
locale: de
source_locale: zh-CN
source_revision: '40f2b17'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; mitgelieferte lokale Beispieldaten."
  summary: "An einer festen Stichprobe wurden 20 Rückmeldungen und 14 verschiedene Nutzer anhand der Nummern geprüft; kein Schluss auf die Gesamtheit oder technische Ursachen."
  evidence:
    - label: "Stichprobe, Abnahmekriterien und erneute Ausführung"
      href: /downloads/feedback-evidence/README.md
assets:
  - path: /downloads/feedback-evidence/feedback-evidence-1.0.0.zip
    purpose: "20 Rückmeldungen, leere Tabelle, gruppierte Lösung und Prüfskript"
    license: CC0-1.0
    version: 1.0.0
---

Der größte Unterschied zwischen Recherche und gewöhnlichem «Fragen und Antworten»:

> **Du willst nicht nur eine Antwort, sondern wissen, woher sie kommt und wie belastbar sie ist.**

## Einstieg dieser Gruppe

- [Wettbewerbs-Feature-Matrix](/de/cases/use-cases/research-and-learning/competitive-feature-matrix/) — Lade die Quellen und die leere Tabelle für zwei fiktive Produkte herunter. Fülle alle sechs Zellen aus und prüfe jede Aussage am Originalwortlaut.

<span id="feedback-evidence"></span>

## 20 Nutzerrückmeldungen in eine Problemtabelle überführen

„Der Upload hängt am Ende“ und „die Zahlung hängt in der manuellen Prüfung“ sagen beide „hängt“: Ist das dasselbe Problem? [Übungspaket Nutzerrückmeldungen (ZIP) herunterladen](/downloads/feedback-evidence/feedback-evidence-1.0.0.zip). Eingabe ist `starter/feedback.csv`: je Zeile eine Rückmeldenummer, eine Nutzernummer und der Originalwortlaut. Ausgabe ist eine Problemtabelle, mit der man von jeder Nummer zum Wortlaut zurückfindet. Die Materialien sind in vereinfachtem Chinesisch.

<figure class="workshop-illustration">
  <img src="/illustrations/en/feedback-evidence.webp" srcset="/illustrations/en/feedback-evidence-560.webp 560w, /illustrations/en/feedback-evidence.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Mehrere Rückmeldezettel mit derselben Markierung sind zusammengeklammert, ein Zettel mit einzigartiger Markierung liegt gesondert." loading="lazy" decoding="async">
  <figcaption>Eine Person kann mehrere Rückmeldungen schreiben; auch eine nur einmal geäußerte Meinung muss erhalten und auffindbar bleiben.</figcaption>
</figure>

```text
Ordne starter/feedback.csv mit der Kopfzeile von starter/issues-template.csv als my-issues.csv. Gruppiere nach konkretem Schritt und Symptom; jede Rückmeldung gehört zu genau einem Hauptproblem. Zähle Rückmeldungen und verschiedene Nutzer je Gruppe getrennt, führe alle Rückmeldenummern auf (durch Leerzeichen getrennt) und zitiere je Gruppe einen Originalsatz mit Nummer. Behalte auch, was nur eine Person genannt hat, und formuliere unbelegte Ursachen als zu prüfende Fragen. Verwende die Spaltennamen der Originaltabelle in vereinfachtem Chinesisch und zitiere wörtlich, ohne Schriftzeichen umzuwandeln. Nenne außerdem die bereinigte Nutzerzahl der gesamten Tabelle.
```

**So prüfen Sie die Zahlen:** F01 und F08 sind dieselbe Person, die zweimal ein Upload-Problem meldet: 2 Rückmeldungen, 1 Person. F02 betrifft die Zahlung und gehört nicht zum Upload. F06 stammt nur von einer Person, betrifft aber, ob Screenreader-Nutzer den Einstieg finden – lassen Sie es nicht unter „Sonstiges“ verschwinden.

Vergleichen Sie mit `solution/issues.csv`: 6 Probleme mit zusammen 20 Rückmeldungen, insgesamt 14 verschiedene Nutzer. Die Summe je Gruppe ergibt 15, weil U03 in zwei Gruppen vorkommt. `python3 scripts/check.py my-issues.csv` prüft, ob jede Nummer genau einmal verwendet wird und die Zitate zeichengenau stimmen; wie schwer ein Problem wiegt, ist gesondert zu beurteilen.

## Schwerpunkte dieser Gruppe

- Quellen und Zitate verlangen
- «Ich denke» in «Ich habe Evidenz gefunden» verwandeln
- Schlussfolgerungen auf das beschränken, was die Quellen tragen
