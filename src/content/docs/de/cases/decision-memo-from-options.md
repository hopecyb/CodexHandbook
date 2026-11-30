---
caseCategory: office
directoryOrder: 90
title: Aus drei Optionen ein hinterfragbares Entscheidungsmemo erstellen
description: Diese Seite behandelt das Problem, dass trotz Sichtung aller Optionen nur günstige Belege in die Empfehlung einfließen.
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 40
outputs: [markdown, csv]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Referenzimplementierung mit Standardbibliothek, unabhängige Prüfung und entworfene Fehlerfälle wurden ausgeführt; keine Tests mit Lesenden, keine zweite menschliche Prüfung und keine visuelle Abnahme im Browser.
  environment: Darwin arm64 / Python 3.12.11; offline mit Standardbibliothek, ohne Bindung an einen bestimmten Codex-Client.
  evidence:
    - label: Ausführungsübersicht dieser Seite und Protokoll in den Materialien
      href: /cases/decision-memo-from-options/#verification
assets:
  - path: /downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip
    purpose: Materialien zu drei synthetischen Optionen, Referenzmemo, unabhängiges Prüfskript und Gegenbeispiele
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: '31845b5'
translation_status: draft
translated_at: 2026-11-30
---

Diese Seite behandelt das Problem, dass trotz Sichtung aller Optionen nur günstige Belege in die Empfehlung einfließen. Danach kannst du drei synthetische Optionen anhand derselben Kriterien vergleichen und ein Entscheidungsmemo mit Gegenargumenten, Risiken und Bedingungen für eine geänderte Empfehlung verfassen.

Du musst Codex lokale Materialien bereitstellen können. Lesen und manuelles Prüfen erfordern keine Programmierkenntnisse; für die mitgelieferten Referenzskripte brauchst du Python 3.10+. Die Zeitangabe ist redaktionell geschätzt und wurde nicht mit Lesenden gemessen.

![Die Belege dreier Optionen liegen auf derselben Waage; Risiken der empfohlenen Option bleiben sichtbar](/illustrations/de/b-balanced-evidence.webp)

## Kleinstes Beispiel: Jede Empfehlung braucht Gegenargumente

> Bedingte Empfehlung für B: Es erfüllt Budget-, Zeit- und Exportanforderungen und unterstützt wechselnde Zuständigkeiten für die Wartung. Gegenüber A kostet es jedoch 1.200 Yuan mehr und benötigt 3 Tage länger; der Preis für Folgejahre ist unbekannt und der Export von Anhängen wurde nicht praktisch getestet. Vor abgeschlossener Überprüfung und Preisbestätigung erfolgt keine Zahlung.

Das Ziel ist keine möglichst entschlossene Empfehlung. Kolleginnen und Kollegen sollen fragen können: „Welches Material stützt das, und welche Änderung würde die Empfehlung kippen?“ Dies ist eine synthetische Übung zu Büro-Kollaborationslösungen, keine reale Beschaffungsempfehlung.

## Materialien und einheitliche Vergleichsgrundlage

Materialverzeichnis im Repository: `examples/complete-workflows/creator/decision-memo-from-options/`. Eingaben, Texte und Code sind eigens erstellte synthetische Materialien unter CC0 1.0; [vollständiges Übungspaket v1.0.0 herunterladen (ZIP)](/downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip) oder nur die [README ansehen](/downloads/decision-memo-from-options/README.md).

| Material | Zweck |
|---|---|
| `input/criteria.md` | Harte Grenzen für Budget, Zeit und Export; Präferenzen für Berechtigungen und wechselnde Wartungszuständigkeiten |
| `input/option-A.md` bis `option-C.md` | Drei Optionen, jeder Beleg mit stabiler Kennung wie A-1 |
| `brief.md`, `prompts/` | Aufgabenumfang und dreistufige Prompts |
| `solution/` | Referenzmatrix, Memo, festes Zusammenstellungsskript und Vorlage |
| `validation/` | Unabhängige Zahlen-/Quellenprüfung, voreingenommenes Gegenbeispiel, manuelle Checkliste und Protokolle |

Harte Grenzen sind zwingende Bedingungen: feste Kosten im ersten Jahr ≤2.400 Yuan, Einrichtung ≤7 Tage und CSV-Export. Präferenzen betreffen erst nach Erfüllung dieser Grenzen den Komfort: rollenbasierte Berechtigungen und wechselnde Wartungszuständigkeiten. Erfinde keine unbelegte „Gesamtwertung von 98 Punkten“ und bezeichne die festen Erstjahreskosten nicht als langfristige Gesamtkosten.

## 1. Erst die Matrix, noch keine Empfehlung

```text
Lies brief.md und alle Materialien unter input/, aber nicht solution.
Erstelle zuerst matrix.csv: option,cost_cny,setup_days,csv_export,eligible,evidence.
Vergleiche alle drei Optionen nach festen Erstjahreskosten, Einrichtungszeit und CSV-Export; prüfe zuerst harte Grenzen, dann Präferenzen.
Bewahre in evidence die drei Quellenkennungen je Option, mit Semikolon getrennt; verwende yes/no für eligible.
Schreibe Ergebnisse in ein neu angelegtes my-output/; ändere input, solution und validation nicht.
Liste für jede Option stützende und entgegenstehende Belege auf; kennzeichne Unbekanntes, erfinde weder Bewertungen noch Effizienzgewinne.
```

| Option | Feste Erstjahreskosten | Einrichtungszeit | Harte Grenzen |
|---|---:|---:|---|
| A | 600 Yuan | 2 Tage | Erfüllt |
| B | 1.800 Yuan | 5 Tage | Erfüllt |
| C | 3.600 Yuan | 10 Tage | Kosten- und Zeitgrenze verfehlt |

Alle drei geben an, CSV-Export zu unterstützen. „Unterstützt“ bedeutet aber nicht, dass die Vollständigkeit von Anhängen praktisch getestet wurde. Quellenangaben müssen Datei und Belegkennung nennen, etwa `input/option-B.md, B-3`; „Laut Unterlagen“ genügt nicht zur Nachprüfung.

## 2. Empfehlung, Risiken und Stoppbedingungen zusammen formulieren

Verwende anschließend `prompts/02-produce.md` aus dem Paket: Schreibe `memo.md` mit Empfehlung und Bedingungen, Vor- und Nachteilen aller drei Optionen, Abwägungen, Unbekanntem und nächsten Schritten.

B entspricht bei Berechtigungen und wechselnden Wartungszuständigkeiten den Präferenzen dieser Gruppe; das ist aber keine gemessene Produktivitätssteigerung. A darf seine Vorteile niedriger Kosten und schneller Einrichtung nicht verlieren. C bietet feingranulare Berechtigungen, gleicht damit aber weder Budget- noch Zeitüberschreitung aus. Die echten Vorteile nicht gewählter Optionen zeigen, von welchen Bedingungen die Empfehlung abhängt.

Die Referenzlösung verlangt, dass Rolle A vor 2026-06-10 den Export von Anhängen testet und Rolle B vor der Beschaffung den Preis für Folgejahre bestätigt; vorher erfolgt keine Zahlung. Scheitert der Export bei B, wird die Empfehlung ausgesetzt, ohne anzunehmen, A löse das Problem automatisch. Sinkt das Budget auf 1.000 Yuan, erfüllt B die Grenze nicht mehr; auch bei A müssen die Berechtigungsanforderungen erneut geprüft werden.

Das Referenzskript ordnet lediglich feste Materialien zu einer Beispielantwort an. Es ist keine allgemeine Entscheidungsmaschine; mit anderen Materialien darfst du die Empfehlung für B nicht einfach übernehmen.

## 3. Fehler durch einseitige Überzeugung und bessere Formulierung

**Entworfenes Gegenbeispiel, kein Modellprotokoll**, siehe `validation/failures/biased-memo.md`:

> Ich empfehle B. Berechtigungen und wechselnde Zuständigkeiten zeigen, dass es am besten passt; A hat wenig Funktionen, C ist teuer. B wird die Effizienz garantiert steigern; direkt bezahlen.

Die Zahlen sind nicht sämtlich falsch. Stattdessen werden Belege gegen die Empfehlung ausgesiebt und Unbekanntes zu Gewissheit gemacht. Auch mit korrekter Vergleichstabelle ist dieser Text unzureichend.

Besser: „B unter Bedingungen empfehlen, A seine Vorteile bei Preis und Einrichtungszeit lassen, den unbekannten Folgejahrespreis von B und Anhangsrisiken benennen und vor der Überprüfung nicht zahlen.“ Einige Quellenkennungen im Anhang reichen nicht, wenn der Haupttext weiterhin behauptet, B sei risikofrei.

## 4. Überprüfung und Wiederherstellung bei Fehlern

Führe im Materialverzeichnis aus:

```sh
python3 validation/check.py --output my-output
```

Die unabhängige Prüfung extrahiert Preise und Tage aus den Originalmaterialien, bewertet die Grenzen erneut und prüft Matrix, Quellenkennungen und notwendige Bedingungen. Der Negativtest behält die korrekte Matrix bei und setzt das voreingenommene Memo ein, um dessen Ablehnung zu bestätigen. **Alle Kennungen aufzuführen beweist noch keine inhaltliche Ausgewogenheit**; automatische Prüfungen ersetzen kein menschliches Lesen.

- [ ] Jede zentrale Tatsache ist in den drei Materialien nachprüfbar; weder Nutzen noch langfristige Kosten werden erfunden.
- [ ] Gegenargumente zur empfohlenen Option und Vorteile verworfener Optionen bleiben erhalten.
- [ ] Kostendifferenz: 1.800 − 600 = 1.200 Yuan; Zeitdifferenz: 5 − 2 = 3 Tage.
- [ ] Unbekanntes, Zuständigkeiten für Bestätigungen, Fristen und Stoppbedingungen sind vollständig.
- [ ] Einmal aus Gegenposition lesen: Liefert der Text ehrliche Belege, wenn ich B ablehnen möchte?

Bewahre bei geänderten Grenzen zuerst die alte Matrix auf und bewerte dann neu, statt nur den Empfehlungssatz zu ändern. Liste bei widersprüchlichen Quellen die Konflikte auf und setze die endgültige Empfehlung aus. Repariere bei fehlgeschlagener Prüfung nur `my-output/`, statt Originalmaterialien an die Schlussfolgerung anzupassen. Lies weiter unter [Ergebnisse überprüfen](/de/guide/quality/) oder gehe zurück zu den [Praxisbeispielen](/de/cases/).

<a id="verification"></a>

## Ausführungsprotokoll und Geltungsbereich

Am 2026-11-30 führte der Autor unter Darwin arm64 / Python 3.12.11 die Referenzimplementierung, `python3 validation/check.py` und `python3 validation/test_failures.py` aus; alle endeten mit Exitcode 0. Die unabhängige Prüfung gab aus:

```text
CHECK PASS: A/B eligible; C excluded; evidence IDs and conditions present
```

Prüf- oder Ausführungsunterbefehle der Fehlerfälle endeten erwartungsgemäß mit 1; nach Bestätigung der Verweigerung endete das Testskript mit 0. Vollständige Befehle, unveränderte Ausgaben und Exitcodes stehen in `validation/record.md` der Materialien. Eingabe-SHA-256 stehen in `validation/input-manifest.json`.

Es wurden weder Website-Build noch Aufgaben in einem echten Client oder Zeitmessungen mit Lesenden ausgeführt. Diagrammdarstellung, natürlichsprachliche Bewertungen und Illustration benötigen noch eine manuelle Abnahme. Erfolgreiche Skripte decken nur die festen Materialien und vereinbarten Strukturen dieser Übung ab.
