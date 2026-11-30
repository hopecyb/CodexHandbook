---
title: Einen Bug beheben – wo anfangen?
description: Wähle den Einstieg über Diagnose, Reproduktion oder Prüfung vor dem Zusammenführen; das vollständige Beispiel wird zentral auf der Seite zur Bugbehebung mit Überprüfung gepflegt.
contentType: case
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: Die Seite wurde auf einen Navigationseinstieg reduziert und der Pfad zum maßgeblichen Beispiel geprüft; sie pflegt keine eigenen ausführbaren Materialien und behauptet keine erneute Überprüfung des maßgeblichen Beispiels.
locale: de
source_locale: zh-CN
source_revision: '677624e'
translation_status: draft
translated_at: 2026-11-30
---

Diese Seite ist ein kurzer Einstieg. **Das maßgebliche vollständige Beispiel steht unter [Bugbehebung mit Überprüfung](/de/cases/use-cases/software-development/fix-a-bug-with-verification/)**: Aufgabenbeschreibung, Ausgangscode, schrittweise Prompts, rote und grüne Tests sowie Wiederherstellung bei Fehlern werden dort zentral gepflegt. Diese Seite wiederholt weder Schritte noch Testergebnisse.

## Wähle den Einstieg passend zum aktuellen Stand

| Deine aktuelle Situation | Nächster Schritt |
|---|---|
| Du weißt nur „Das Ergebnis stimmt nicht“, kannst den Fehler aber noch nicht zuverlässig reproduzieren | [Erst diagnostizieren, dann beheben](/de/cases/workflows/diagnose-before-fixing/) |
| Der Fehler ist reproduzierbar; du möchtest ihn eingrenzen und beheben | [Bugbehebung mit Überprüfung: das maßgebliche vollständige Beispiel](/de/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| Du kennst das betreffende Modul nicht | [Eine Codebasis verstehen](/de/cases/understand-a-codebase/) |
| Tests schlagen sporadisch fehl; Ergebnisse sind instabil | [Tests ausführen](/de/guide/quality/run-tests/) |
| Die Korrektur ist fertig und soll zusammengeführt werden | [Einen PR prüfen](/de/cases/review-a-pr/) |

Bewahre im vollständigen Beispiel die Originaldateien auf. Reproduziere den Fehler in derselben Arbeitskopie, nimm eine minimale Korrektur vor und überprüfe die Wiederherstellung. Ohne reproduzierten roten Test prüfst du zuerst Eingabe und Tests; ein einzelner grüner Test ist noch kein Beleg für eine Fehlerbehebung.
