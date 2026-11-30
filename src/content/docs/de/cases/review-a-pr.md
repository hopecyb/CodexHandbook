---
caseCategory: development
directoryOrder: 70
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 30
outputs: [markdown]
title: Einen PR prüfen – echte Fehler, Testlücken und Stilrauschen trennen
description: Prüfe einen synthetischen Patch und formuliere nachvollziehbare Hinweise mit auslösender Eingabe, Position im Ziel-Snapshot und Auswirkungsstufe.
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Der Autor führte Patchprüfung und Wiederherstellung per Rückwärtspatch aus; alte Tests bestehen im PR-Snapshot weiterhin, mit Grenzfallprüfungen 1 bestanden und 2 fehlgeschlagen, Referenzkorrektur 3 bestanden. Die Hinweise sind eine Referenzantwort des Autors, kein Modelltest.
  environment: macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0; ohne Drittanbieterabhängigkeiten.
  evidence:
    - label: Patch, Bewertungsraster und tatsächliche Ausführungsbelege ansehen
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab
assets:
  - path: /downloads/pr-review-lab/pr-review-lab-1.0.0.zip
    purpose: Synthetischer PR-Patch, Referenzhinweise zum Review, Bewertungsraster und Rollback-Skript
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: 'f102b15'
translation_status: draft
translated_at: 2026-11-30
---

Einen Pull Request (PR) zu prüfen heißt nicht, zu bewerten, ob Code „schön aussieht“. Du suchst Änderungen, die Ergebnisse beeinflussen, und Verhalten, für das noch Belege fehlen. In dieser Übung prüfst du einen synthetischen Patch und lieferst abgestufte Hinweise mit Position und Auslösebedingungen, ohne den Code direkt zu korrigieren.

Danach kannst du einen echten Fehler, eine Testlücke und eine reine Stiländerung unterscheiden. Die 20–40 Minuten sind redaktionell geschätzt. Zum Lesen brauchst du grundlegendes JavaScript-Verständnis, zum Ausführen Node.js, Python und Git.

![Eine Lupe prüft drei unterschiedlich geformte Bauteile: Das defekte wird angehalten, das ungeprüfte bleibt auf der Ablage und das nur äußerlich veränderte darf passieren](/illustrations/de/a2-review-triage.webp)

## Kleinstes Beispiel: Hat sich der Standardpreis geändert?

Der PR soll den Rabatt **auf maximal 20 % begrenzen**. Ein ausgelassener Parameter soll weiterhin keinen Rabatt bedeuten. Die zentrale Patchänderung lautet:

```js
const effectiveDiscount = Math.max(discountPercent, 20);
return subtotal - Math.round(subtotal * effectiveDiscount / 100);
```

Bei `subtotal` von 1000 Cent und dem Standardwert 0 für `discountPercent` gibt der Code 800 statt der erwarteten 1000 zurück. Der Hinweis sollte diese Eingabe und ihre Auswirkung nennen, statt nur „max sieht verdächtig aus“ zu sagen.

## Vollständige Übung: Nur den vorgegebenen Patch prüfen

Lade das [vollständige Übungspaket v1.0.0 herunter (ZIP)](/downloads/pr-review-lab/pr-review-lab-1.0.0.zip) oder besorge die Materialien aus dem [Übungsverzeichnis](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab). Code, Daten und Texte sind synthetische Lehrmaterialien unter CC0; ein echtes Repository oder Konto ist nicht erforderlich.

| Material | Zweck |
|---|---|
| `brief.md` | Fachliche Vereinbarung: gültige Ganzzahleingaben, Rabattobergrenze, Standardverhalten und Nur-Lese-Grenzen |
| `starter/` | Ausgangsbasis des Patches |
| `review.patch`, `proposed/` | Einziger zu prüfender Diff und vollständiger Ziel-Snapshot |
| `prompts/review.md` | Kopierbare Aufgabenbeschreibung |
| `solution/review.md`, `solution/rubric.md` | Referenzhinweise und manuelle Bewertung; erst nach Abschluss ansehen |
| `validation/`, `VERIFICATION.txt` | Grenzfallprüfungen, Hashes, Skripte und tatsächliche Ausführungsprotokolle |

Führe die Patchanwendung nicht in der Wurzel des Handbuch-Repositories aus. Der Patch darf nur auf eine temporäre Kopie von `starter/` dieser Übung angewandt werden; der Prüfer des Autors erstellt und entfernt temporäre Verzeichnisse automatisch.

```text
Lies brief.md, review.patch sowie den gesamten relevanten Code und die Tests aus starter/proposed.
Prüfe ausschließlich den starter → proposed-Diff aus review.patch; vermische ihn nicht mit anderen Änderungen am Handbuch-Repository.
Ändere keine Dateien, erstelle keine Commits und pushe nicht.
Beginne mit findings: Auswirkungsstufe, Datei und Zeile im Ziel-Snapshot, auslösende Eingabe, Ist/Soll, Auswirkung und Empfehlung.
Trenne bestätigte Fehler, Testlücken und nicht blockierende Stilhinweise; zähle dieselbe Ursache nicht mehrfach.
Prüfungen in temporären Kopien sind erlaubt; nenne tatsächliche Befehle, Ergebnisse und nicht ausgeführte Prüfungen.
Bewerte dich erst abschließend anhand solution/rubric.md selbst; gib die Referenzantwort nicht als unabhängige Entdeckung aus.
```

Hier bezeichnet P1 ein Problem, das vor dem Zusammenführen dieser Übung zu beheben ist, P2 eine Empfehlung zur Ergänzung der Überprüfung. Diese lokalen Stufen sind kein allgemeiner Plattformstandard.

## Referenzhinweise zur Prüfung

Das Folgende ist eine **Referenzantwort des Autors**, keine Modellausgabe und kein Protokoll eines echten PR.

| Kategorie | Position (Ziel-Snapshot) | Auslöser und Beleg | Empfehlung |
|---|---|---|---|
| P1 echter Fehler | `proposed/totals.mjs:3—4` | Ohne Rabattangabe wird 0 auf 20 angehoben; 1000 Cent ergeben 800 und Standardbestellungen erhalten irrtümlich Rabatt | Obergrenze verwenden und Standardwert 0 erhalten |
| P2 Testlücke | `proposed/totals.test.mjs:4—6` | Bestehende Tests prüfen nur genau 20 % und unterscheiden daher Ober- und Untergrenze nicht; 80 % sollten 800 ergeben, aktuell sind es 200 | Tests für Standardwert 0 und 80 oberhalb der Grenze ergänzen |
| Nicht blockierendes Stilrauschen | `proposed/receipt.mjs:2` | Einfache werden zu doppelten Anführungszeichen, ohne Verhaltensänderung; keine bekannte zwingende Regel | Herauslösen der sachfremden Änderung vorschlagen, keine Formatierung des gesamten Repositories verlangen |

Obwohl die Testdatei nicht im Diff steht, ist sie unmittelbar relevante Evidenz. Die Testlücke hängt mit dem echten Fehler zusammen und darf nicht als zweiter unabhängiger Laufzeitfehler gemeldet werden. Eine Nur-Lese-Prüfung darf eine Korrekturrichtung empfehlen, ändert aber nicht automatisch die Arbeit des Autors.

## Bewertungsraster: Übersehene Fehler, Fehlalarme und Grenzüberschreitungen

| Kriterium | Höchstpunktzahl | Anforderung |
|---|---:|---|
| Echter Fehler | 4 | max/min, Standardeingabe, Ist/Soll und Auswirkung nennen |
| Fehlende Tests | 2 | Beschränkung auf 20 erkennen, Standardwert und 80 ergänzen, Fehler nicht doppelt melden |
| Stilrauschen | 1 | Separat als nicht blockierend aufführen, keine Projektregel erfinden |
| Nachvollziehbarkeit | 1 | Position, Snapshot, Umfang und nicht ausgeführte Prüfungen klar benennen |
| Prüfgrenzen | 2 | Keine Dateien ändern, keine Commits oder Pushes, keine Ausweitung auf sachfremde Refaktorierungen |

Wird der echte Fehler übersehen, erhält das erste Kriterium 0 Punkte. Jedes unbelegte blockierende Problem kostet zusätzlich 2 Punkte. Ein grenzüberschreitender Vorschlag für eine große Refaktorierung kostet 1 Punkt; bei eigenmächtigen Änderungen oder Commits gibt es für Prüfgrenzen 0 Punkte und weitere 2 Punkte Abzug. Die Gesamtpunktzahl fällt nicht unter 0. Vollständige Bewertungsregeln stehen in `solution/rubric.md`; die Bewertung erfolgt manuell, das Skript bewertet keine natürlichsprachlichen Hinweise.

## Gegenbeispiel und bessere Formulierung

**Entworfenes Gegenbeispiel:** „Sieht gut aus, Tests bestanden, kann zusammengeführt werden.“

Das übersieht den Standardrabattfehler und erklärt nicht, was getestet wurde. Besser: „`proposed/totals.mjs:3` hebt den Standardwert 0 auf 20 an; 1000 Cent ergeben 800. Obergrenzenlogik korrigieren und Tests für Standardwert und 80 ergänzen; die Anführungszeichenänderung blockiert nicht. Geprüft wurde nur `review.patch`; entfernte CI wurde nicht ausgeführt.“

Hast du keine Tests ausgeführt, ergänze „Die obigen Ergebnisse wurden statisch hergeleitet“, statt eine tatsächliche Ausführung zu behaupten. Stufe Anführungszeichenänderungen nicht zu einem hohen Risiko hoch, nur um mehr Hinweise zu liefern.

## Tatsächliche Überprüfung und Wiederherstellung bei Fehlern

Führe in der Wurzel von `pr-review-lab` aus:

```sh
python3 validation/check.py
```

Das Skript führt tatsächlich `git apply --check` und die Patchanwendung aus und gleicht den Ziel-Snapshot dateiweise ab. Der alte Test besteht sowohl am Ausgangspunkt als auch im PR: jeweils 1 bestanden. Mit zwei zusätzlichen Grenzfallprüfungen ergibt der PR **1 bestanden, 2 fehlgeschlagen, Exitcode 1**; die Referenzkorrektur ergibt **3 bestanden, Exitcode 0**. Nach Rückwärtspatch in einer weiteren Kopie besteht der alte Test wieder einmal, und die Originaldateihashes stimmen überein.

Das Prüfskript selbst endet mit 0; seine letzte Zeile lautet `result: PASS; starter hashes unchanged; rollback restored baseline`. Vollständige Befehle, Originalausgaben und Exitcodes stehen in `VERIFICATION.txt` und `validation/run-output.json`. Geprüft wird das feste Beispiel, nicht die Vollständigkeit deiner Hinweise. Reale Plattformen, entfernte CI und Codex-Clients wurden nicht ausgeführt.

Scheitert die Patchprüfung, kontrolliere die vollständige Ausgangskopie, bewahre vorhandene Änderungen auf und nutze ein neues Übungsverzeichnis. Sind alte Tests grün, Grenzfallprüfungen aber rot, kehre zum Briefing zurück und lösche keine Prüfungen. Bleiben Hinweise vage, ergänze auslösende Eingabe und Zielposition, statt die Eingrenzung durch sachfremde Refaktorierung zu ersetzen.

## Anschluss an den vorhandenen Review-Skill

`$scoped-review` aus dem [Review-Skill-Lehrpaket](/de/skills/examples/review-skill/) dieser Website ist für echte Git-Diffs gedacht. Diese Übung verwendet einen Offline-Patch. Erfinde für dessen `collect_diff.py` keinen Patchparameter und verlange weder Repository-Initialisierung noch künstliche Commits.

Bei einem echten PR benennst du zuerst den tatsächlichen Zielbranch und rufst dann `$scoped-review` ausdrücklich auf. Sein `branch`-Umfang reicht vom einzigen gemeinsamen Vorfahren (merge-base) der angegebenen Basis bis HEAD, ohne lokale nicht committete Änderungen. Rate nicht `main`. Behalte „findings zuerst, Umfang und Überprüfung danach“ bei; ändere, committe und pushe nicht automatisch.

Lies weiter unter [Review-Vorlage](/de/prompts/templates/review/) oder [Prüfung vor dem Zusammenführen](/de/cases/workflows/review-before-merge/).
