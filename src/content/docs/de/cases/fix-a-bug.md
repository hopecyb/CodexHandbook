---
title: 'Einen Bug beheben: Wo anfangen?'
description: Wähle den passenden Weg zur Behebung des aktuellen Bugs und öffne ein vollständiges Beispiel mit ausführbaren Materialien.
locale: de
source_locale: zh-CN
source_revision: "b62a6dc"
translation_status: reviewed
translated_at: 2026-08-26
reviewed_at: "2026-11-30"
legacyVerification:
  status: verified
  products: "CLI / IDE"
  basis: Diese Einstiegsseite beschreibt nur die Wahl des passenden Pfads und einen stabilen Engineering-Zyklus. Die Befehle für den erwarteten Fehlschlag und den erfolgreichen Referenzlauf wurden im aktuellen
    Repository tatsächlich ausgeführt.
  checkedAt: '2026-08-25'
---

Diese Seite dient als kurzer Einstieg. Die vollständige Anleitung mit ausführbarem Code, Nachweisen für rote und grüne Tests sowie Prompts für jede Phase wird zentral unter [Bugfix mit Verifikation](/de/cases/use-cases/software-development/fix-a-bug-with-verification/) gepflegt. So entstehen keine widersprüchlichen Duplikate.

## Bestimme zuerst, welcher Schritt dir fehlt

| Aktuelle Situation | Beginne hier |
|---|---|
| Du weißt nur, dass das Ergebnis falsch ist, kannst den Fehler aber noch nicht zuverlässig reproduzieren | [Erst diagnostizieren, dann beheben](/de/cases/workflows/diagnose-before-fixing/) |
| Es gibt bereits einen zuverlässig fehlschlagenden Test | [Bugfix mit Verifikation](/de/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| Du kennst das betroffene Modul nicht | [Eine Codebasis verstehen](/de/cases/understand-a-codebase/) |
| Der Fix ist fertig und soll zusammengeführt werden | [Einen PR prüfen](/de/cases/review-a-pr/) |
| Der Test selbst ist instabil | Lies zuerst [Tests ausführen](/de/guide/quality/run-tests/) und behandle einen instabilen Test (flaky test) nicht als Nachweis für den Fix |

## Der kleinste vollständige Zyklus

Unabhängig von Sprache oder Framework muss diese Beweiskette erhalten bleiben:

1. Reproduziere das ursprüngliche Problem zuverlässig mit einem eindeutigen Befehl.
2. Sichere die fehlgeschlagene Assertion, die Fehlermeldung und die Eingabebedingungen.
3. Erkläre zuerst die Ursache und implementiere dann den kleinsten möglichen Fix.
4. Bringe den ursprünglich fehlgeschlagenen Test und neue Grenzfalltests zum Bestehen.
5. Führe umfassendere Regressionstests aus.
6. Lies den Diff manuell und vergewissere dich, dass er keine sachfremden Änderungen enthält.

Schritt 4 ohne Schritt 1 beweist nicht, dass der Test das ursprüngliche Problem abdeckt. Ebenso beweist eine vollständig grüne Testsuite ohne Diff-Prüfung nicht, dass der Änderungsumfang korrekt ist.

## Direkt ausprobieren

Hole den Code aus der [Warenkorb-Übung](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix) und lege nach der [vollständigen Anleitung](/de/cases/use-cases/software-development/fix-a-bug-with-verification/) eine Kopie von `starter/` in `work/` an. Teste vom Übungsverzeichnis aus dieselbe Kopie mit `node --test work/cart.test.js`: Anfangs bestehen zwei Tests und einer schlägt fehl; nach der Korrektur ausschließlich in `work/cart.js` bestehen alle drei. `solution/` dient erst danach zum Vergleich.
