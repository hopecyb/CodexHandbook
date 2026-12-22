---
title: Änderungen und Korrekturen im Handbuch
description: Änderungen am Handbuch, betroffene Übungen und Grenzen der Verifikation nachlesen und Probleme zu einer konkreten Seite melden.
contentType: reference
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: Aus aktuellem Repository-Inhalt und Laufprotokollen zusammengestellt. Dies ist ein Änderungsprotokoll des Handbuchs, keine OpenAI-Produktankündigung und kein Nachweis einer Veröffentlichung der Website.
locale: de
source_locale: zh-CN
source_revision: 'dc211fe'
translation_status: draft
translated_at: '2026-12-22'
---

Hier steht, was sich am Handbuch geändert hat, welche Tätigkeiten betroffen sind und was geprüft wurde. Die Daten bezeichnen die redaktionelle Bearbeitung. Ob Änderungen tatsächlich veröffentlicht sind, erkennen Sie an der Version der Website, die Sie besuchen. Änderungen an Produktfunktionen werden durch die offiziellen Quellen in den jeweiligen Anleitungen belegt.

<span id="twelve-topics"></span>

## 2026-11-30: Wie liest man die 12 Neuzugänge?

Nicht alles am Stück lesen. Wer neu anfängt, beginnt mit den ersten drei; wer schon Dateien zu bearbeiten hat, wählt nach Aufgabe. Die sechs neuen Übungspakete stehen auf ihren Seiten, ohne Anmeldung und ohne eigenes Material hochzuladen.

| Art | Ihr Problem | Was Sie mitnehmen |
|---|---|---|
| Schaubild | [Was bleibt, wenn der Chat geschlossen ist?](/de/guide/foundations/threads-tasks-and-projects/#state-after-close) | Ein Bild, das Verlauf, Arbeitsverzeichnis, Git-Commits und Cloud-Ergebnisse trennt |
| Entscheidungshilfe | [Codex, ein Skript oder selbst machen?](/de/guide/start-here/what-is-codex/#choose-human-script-or-codex) | Den abzugebenden Schritt nach Folgen, Prüfbarkeit und Häufigkeit abtrennen |
| Versionsübersicht | [Früher ging es so – muss ich jetzt umstellen?](/de/guide/updates/#migration-quick-reference) | Alte Formulierung, betroffene Clients und Prüfung ohne echte Aufgabe |
| Entwicklung | [Warenkorb-Bug unter Windows beheben](/de/cases/use-cases/software-development/fix-a-bug-with-verification/#powershell-cart) | Rot- und Grüntests an einer Arbeitskopie in PowerShell prüfen |
| Dokumentation | [Veraltete Übersetzung, toter Link oder anderer Sinn?](/de/cases/use-cases/content-creation/refactor-docs-with-review/#translation-drift) | Ein Änderungsprotokoll, das Maschinenprüfung und menschliches Urteil trennt |
| Lesen | [Zwei PDFs: Welche Klauseln haben sich geändert?](/de/guide/files-and-artifacts/pdf-and-documents/#pdf-change-review) | Echte Änderungen, reine Seitenwechsel und fehlende Belege getrennt aufgeführt |
| Umstieg | [Von Claude Code oder Cursor zu Codex](/de/guide/choose-your-client/#agent-import) | Einen Eintrag übernehmen und im neuen Client prüfen, ob er wirkt |
| Dateiübung | [Dateien ordnen – was tun bei gleichen Namen?](/de/guide/context/file-and-folder-context/#organize-files) | Ein Plan mit Vorschau ohne Überschreiben samt Wiederherstellung |
| Zusammenarbeit | [Aus Wortmeldungen Aufgaben machen](/de/cases/workflows/artifact-first-work/#meeting-actions) | Zusagen, Vorschläge und Offenes trennen, niemanden verpflichten |
| Recherche | [Von wem stammen die 20 Rückmeldungen?](/de/cases/use-cases/research-and-learning/#feedback-evidence) | Nach Nutzern entdoppeln; abweichende Ursachen und Minderheiten behalten |
| Web | [Eine Veranstaltungsseite ohne Maus abnehmen](/de/cases/build-a-website/#keyboard-event) | Ein wiederholbarer Tastaturweg und Fokusprotokoll vorher und nachher |
| Abnahmefrage | [Würden Sie dieses Ergebnis so abliefern?](/de/guide/quality/definition-of-done/#delivery-verdict) | Erst entscheiden, dann die Kernfelder am Originalwortlaut prüfen |

<span id="migration-quick-reference"></span>

## Früher ging es so – muss ich jetzt umstellen?

Klären Sie zuerst, ob die Änderung aus einer **Produktversion** oder einer **Handbuchkorrektur** stammt. Die Tabelle ist auf Stand 2026-11-30 geprüft; nicht alle Funktionen erschienen an diesem Tag. Bei der CLI führen Sie `codex --version` aus und vergleichen mit der Hilfe Ihres Clients. Zum Nachschlagen müssen Sie weder eine Aufgabe senden noch Berechtigungen ändern.

<figure class="workshop-illustration">
  <img src="/illustrations/en/migration-quick-reference.webp" srcset="/illustrations/en/migration-quick-reference-560.webp 560w, /illustrations/en/migration-quick-reference.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Zwei Maschinenzeichnungen verschiedener Stände nebeneinander, mit einer Messlehre zum Prüfen der neuen." loading="lazy" decoding="async">
  <figcaption>Versionen wie Zeichnungen Korrektur lesen: alte Aussage, neue Nutzung und eigene Umgebung getrennt betrachten.</figcaption>
</figure>

| Alte Nutzung oder Aussage | So geht es jetzt | Betroffene Einstiege | So prüfen Sie es |
|---|---|---|---|
| Alte Skripte nutzen `codex exec --full-auto` | CLI 0.147.0 hat den Parameter entfernt. Für Schreibzugriff im Arbeitsbereich laut Release Notes `--sandbox workspace-write` verwenden; die Freigaberichtlinie separat prüfen und nicht auf das Überspringen von Freigaben umstellen. | Nichtinteraktive CLI-Skripte; in der Desktop-App gibt es keine Befehlszeile zum Abschreiben. | In der echten Skriptumgebung ohne Aufgabe die Sandbox-Optionen in `codex exec --help` ansehen. Siehe [Release Notes 0.147.0](https://github.com/openai/codex/releases/tag/rust-v0.147.0). |
| Ein Werkzeugwechsel heißt, alle Einstellungen von Hand zu übertragen | Versionen mit Import lassen nur das Benötigte auswählen; testen Sie zuerst eine Regel ohne sensible Angaben. | Import in der Desktop-App und `/import` in der CLI sind verschiedene Oberflächen. | Quellen und Typen in der Importvorschau prüfen; ohne Einstieg die alte Konfiguration behalten. Siehe [Update vom 11. August](https://learn.chatgpt.com/docs/changelog) und [Umstiegsschritte](/de/guide/choose-your-client/#agent-import). |
| „Chat mit `/title` umbenennen“, „Warteschlange mit `codex queue` ansehen“ | Ersteres setzt den Terminaltitel, den Chatnamen ändert `/rename`. Letzteres sendet eine Nachricht an eine bestehende Sitzung und ist keine reine Abfrage. | Interaktive CLI-Befehle und Terminal-Unterbefehle; keine Web-Schaltflächen. **Handbuchkorrektur.** | Im Eingabefeld `/` tippen und Beschreibungen lesen; im Terminal nur `--thread` und `--message` in `codex queue --help` ansehen, nicht probeweise senden. Siehe [offizielle Befehlsliste](https://learn.chatgpt.com/docs/developer-commands?surface=cli). |
| Auf ein Freigabefenster als Beweis fürs Schreiben warten | Ob eine Freigabe nötig ist, bestimmen Arbeitsbereich und Berechtigungen. Prüfen Sie Datei oder Diff statt des Fensters. | Lokale CLI / Desktop-App; in verwalteten Umgebungen gilt zusätzlich die Organisationsrichtlinie. **Ebenfalls Handbuchkorrektur.** | Zuerst Modus und Verzeichnis ansehen; nach der Aufgabe die Zieldatei nur lesend prüfen. Siehe [offizielle Freigabedoku](https://learn.chatgpt.com/docs/agent-approvals-security) und [erste Aufgabe](/de/guide/getting-started/run-your-first-task/). |

## 2026-11-30 · Freigaben, Übungsordner und Funktionsvergleich

- Bei der [ersten Aufgabe](/de/guide/getting-started/run-your-first-task/) vor dem Absenden Verzeichnis und Datei prüfen, danach den Diff ansehen. Nicht jeder Schreibvorgang löst eine Rückfrage aus. Die Unterschiede erklärt [Freigaben und Sandbox](/de/guide/cli/approvals-and-sandbox/).
- Im [Warenkorbbeispiel](/de/cases/use-cases/software-development/fix-a-bug-with-verification/) und im [Entwicklerpfad](/de/guide/learning-paths/developer/) vom Stammverzeichnis der Übung aus arbeiten: `starter/` nach `work/` kopieren und vor sowie nach der Korrektur `work/cart.test.js` testen. Bei einer früheren Übung die eigenen Änderungen behalten und mit einer frischen Kopie beginnen, nichts überschreiben.
- Das [Fallverzeichnis](/de/cases/) nennt die Vorbereitung; der [Einsteigerpfad](/de/guide/learning-paths/beginner/) listet nur den tatsächlichen Downloadinhalt. Der [Prompt-Vergleich](/de/prompts/comparison-lab/) trennt 12 dokumentierte Läufe von allgemeinen Leistungsurteilen.
- Der [Funktionsvergleich](/de/cases/use-cases/research-and-learning/competitive-feature-matrix/) enthält Offline-Quellen, eine leere Tabelle und eine Musterlösung. Von sechs Feldern hat eines widersprüchliche Belege, bei einem fehlt die Information. Bei beiden angeben, was zur Klärung fehlt.
- Die [CLI-Referenz](/de/guide/reference/commands/) unterscheidet Nachrichtenzustellung und Warteschlangenabfrage, die [Slash-Befehle](/de/guide/reference/slash-commands/) unterscheiden Terminaltitel und Chatnamen. Das [PR-Review](/de/cases/review-a-pr/) nennt den im Paket deklarierten Skill: `$scoped-review`.

## 2026-09-18: Nachvollziehbare Übungen und Prüfgrenzen

| Änderung | Bedeutung für Leser | Prüfprotokoll |
|---|---|---|
| Der [wöchentliche Verkaufsbericht](/de/cases/analyze-a-spreadsheet/) enthält vollständige Ein- und Ausgaben | 46 Zeilen synthetischer Daten für Übungen zu Rückerstattungen, Duplikaten und Periodenvergleich herunterladen | [Unabhängige Berechnungsprüfung](/downloads/sales-weekly-report/record.md) |
| Der [quellenbasierte Artikel](/de/cases/write-an-article/) enthält eine Faktentabelle und widersprüchliches Material | Unbekanntes offenlassen und ein synthetisches Interview nicht als echte Aussage behandeln | [Quellen- und Strukturprüfung](/downloads/source-backed-article/validation/record.md) |
| Die [Präsentation](/de/cases/create-a-slide-deck/) bietet PPTX, PDF und Vorschau von acht Folien | Bearbeitbaren Text und Folienbild prüfen; Kompatibilität mit allen Programmen ist nicht zugesichert | [Software- und Rendering-Protokoll](/downloads/article-to-slides/validation/record.md) |
| [Pfad für Kreative](/de/guide/learning-paths/creator/) und [Entwicklerpfad](/de/guide/learning-paths/developer/) folgen jetzt Arbeitsergebnissen | Jeder Schritt hat Material, Abnahmekriterien und einen nächsten Schritt; Entwickler können rote und grüne Tests dokumentieren | [Entwickler-Wiederholungslauf](/downloads/developer-path/run-record.json) |
| [Vier Skill-Arten](/de/skills/examples/) besitzen vollständige Download-Pakete | Review, Schreiben, Recherche und Automatisierung haben Vorlagen und Prüfungen; Auslösebeispiele sind keine Routing-Messung | „Prüfumgebung und Belege“ auf den Detailseiten |
| Die [Issue-Triage](/de/cases/use-cases/team-automation/issue-triage-suggestions/) korrigiert Schema und Startschwelle | „Drei Beispiele und 80 % Übereinstimmung“ gelten nicht mehr als Grundlage für den Betrieb; menschliche Prüfung bleibt empfohlen | [Trockenlauf-Protokoll](/downloads/issue-triage/validation/record.md) |
| [Linkprüfung](/de/cases/use-cases/team-automation/scheduled-link-check/) und [Fehlerbehebung](/de/guide/reference/troubleshooting/failure-recovery-lab/) enthalten Laufmaterial | Lokale Fehler und ihre Behebung sind reproduzierbar; externe Links, tatsächliche zeitgesteuerte Ausführung und Anmeldefehler wurden nicht geprüft | [Wiederherstellungsprotokoll](/downloads/failure-recovery/validation/record.md) |

## 2026-09-18: Fallfilter und Navigation der Lernpfade

Im [Fallverzeichnis](/de/cases/) können Sie nach Aufgabentyp oder Suchbegriff filtern und gefilterte URLs teilen. Die Karten beziehen Ergebnisse und Prüfstatus aus den Fall-Metadaten. In den vereinfachten und traditionellen chinesischen Fassungen zeigen die Seitenleisten nur den aktuellen Lernpfad, seine Schritte und passende Hilfe; die Einsteigerübersicht steht oben, fünf Schritte sind nummeriert. Bei leerem Filterergebnis lässt sich die Suche zurücksetzen. Ohne Skripte bleiben alle Fälle lesbar.

## 2026-09-18: Zwölf durchgeführte Prompt-Vergleichsläufe

Die [drei Prompt-Vergleiche](/de/prompts/comparison-lab/) enthalten nun je zwei echte A- und B-Läufe für Verkaufsbericht, quellenbasierten Artikel und Bugfix, mit Ergebnissen, Dauer und Einzelbewertungen. Das [Ergebnispaket](/downloads/prompt-comparison-results/prompt-comparison-results-1.0.0.zip) bewahrt Werkzeugfehler, Lücken in den Logs und anonymisierte Pfad-Hashes auf. Der Haupt-Agent prüfte ohne Verblindung; die tatsächlich verwendeten Modellkennungen sind unbekannt. Die Daten belegen weder allgemeine Erfolgsquoten noch Zeitersparnis.

## 2026-09-18: Vollständige Website-Übung

Der Fall [Website erstellen](/de/cases/build-a-website/) umfasst feste Anforderungen, HTML-Startseite, Referenzergebnis, Abnahmevorlage und einen defekten Button-Anker. Die Referenzseite wurde auf dem Desktop und bei 375 px Breite geprüft; tatsächlich vorgenommene Korrekturen und Link-Logs sind aufbewahrt. Es gibt keine Behauptung über Deployment, Anmeldungen oder Modellwirkung.

## 2026-09-18: Fokussierter chinesischer Einstieg

Die Startseite ordnet Aufgaben, rollenbezogene Lernpfade, Fehlersuche und wiederverwendbares Material und entfernt wiederholte Positionierung und Funktionsbeschreibungen. Die Hauptnavigation in vereinfachtem und traditionellem Chinesisch betont Aufgaben, Lernpfade und Nachschlagewerk. Die Roadmap liegt nun im Ressourcenmenü; mobil stehen dieselben Einstiege bereit.

## 2026-09-18: Festes Einsteigermaterial und Wiederherstellungsübung

Der [fünfstufige Einsteigerpfad](/de/guide/learning-paths/beginner/) nutzt einheitliches synthetisches Veranstaltungsmaterial, eine Referenzmitteilung, vier Fehlersamples sowie Vorlagen für Prüfung und Übergabe. Die Übung führt von lesendem Zugriff über eine Änderung in einer Datei bis zur tatsächlichen Wiederherstellung einer Kopie. Das Skriptprotokoll des Autors belegt nur die Dateioperationen; es gibt keine unabhängige Modellbewertung und keinen Nachweis, dass Leser den Pfad abgeschlossen haben.

## 2026-09-18: Roadmap-Daten und praktische Einstiege

Die [Roadmap für KI-Anwendungen](/de/ai-roadmap/) unterscheidet jetzt Forschungsarbeiten, Produktveröffentlichungen, Engineering-Artikel und Projektthemen, die nicht nach Erstveröffentlichung geordnet sind. Jedes Thema hat konkrete Quellen und einen Übungseinstieg. Das Datum eines einzelnen Artikels steht nicht mehr für eine branchenweite Verbreitung; ein Strukturcheck eines Skill-Pakets gilt nicht als Client-Auslösetest. Bestehende URLs bleiben erhalten, frühere Monats- und Jahresangaben sind keine aktuellen Ereignisdaten. Jede Themenseite nennt im Text Quellenlinks und Geltungsgrenzen.

## 2026-09-18: Erläuterungen gegen häufige Missverständnisse

- Der Preiseinstieg heißt jetzt „Preisreferenz“. Belegte Snapshots in Originalwährungen werden von unbekannten Werten getrennt; Schätzungen dienen nicht mehr als weltweite Preisrangliste. Prüfen Sie vor dem Kauf den tatsächlich angezeigten Anbieterpreis.
- Die betroffenen Seiten erläutern Quellen, Geltungsgrenzen und den Umfang tatsächlicher Testläufe jetzt direkt im Text. „Getestet“ bezieht sich nur auf genannte Skripte und Umgebungen, nicht auf eine Zuverlässigkeitsquote von Modellausgaben.
- Die [Priorität von Anweisungen](/de/guide/context/context-priority/) unterscheidet Nachrichtenrollen, Auffinden von Projektanweisungen und Ausführungsrechte. Sie behauptet nicht pauschal, dass neuere oder strengere Anweisungen immer gewinnen.
- [SDK](/de/guide/developer-platform/sdk-overview/) und [Webhook](/de/guide/developer-platform/webhooks/overview/) unterscheiden lokale Ausführung, selbst betriebene Dienste und Callback-Entwurf. Vorgeschlagene Schnittstellen werden nicht als offizielle Verträge beschrieben.
- Die [Aufgabeneinstufung](/de/prompts/ask-for-a-plan/) unterscheidet direkte Ausführung, vorherige Planung und Freigabe von Aktionen, statt jeden Schritt pauschal zu unterbrechen.

Die betroffenen Seiten beschreiben ihre Quellen und Grenzen im Text. Diese Zusammenfassung ist keine vollständige API-Referenz.

## Wenn Sie einen Seitenfehler finden

Jede Handbuchseite bietet im Seitenfuß einen lokalisierten Link „Problem auf dieser Seite melden (GitHub-Entwurf)“. Er übernimmt nur Seitentitel und Website-Pfad und öffnet einen öffentlichen, noch nicht eingereichten Issue-Entwurf. Prüfen Sie ihn vor dem Absenden; ein GitHub-Konto ist erforderlich.

Nennen Sie Abschnitt, Soll- und Ist-Inhalt, die nötige Umgebung und öffentliche Belege. Entfernen Sie API-Schlüssel, Kontodaten, private Pfade, Kundendaten und nicht anonymisierte Protokolle. Der Entwurf erfasst keine Aufgabendaten und enthält keine Abfrageparameter der Seite.

Ohne GitHub-Konto können Sie Pfad und Problembeschreibung lokal notieren und eine Person mit Zugriff um das Einreichen bitten. Es wird keine Reaktionszeit zugesagt und keine Nachricht automatisch gesendet.

## Vorgehen der Handbuchverantwortlichen

Nach Reproduktion oder Quellenprüfung wird festgehalten, warum eine Meldung angenommen, korrigiert oder vorerst nicht bestätigt wurde. Bei Änderungen an Produktfakten werden Text und Belege aktualisiert, ohne unbeteiligte Seiten als aktualisiert zu kennzeichnen. Bei Übungsänderungen werden Ausgangsmaterial, Download-Paket und Artikel synchron gehalten. Wird eine frühere Schlussfolgerung ungültig, erklären Sie die Folgen der alten Vorgehensweise und die Migrationsschritte, statt nur „Inhalt optimiert“ zu schreiben.

Verlinken Sie bei der Aktualisierung die betroffenen Seiten und öffentlichen Quellen und benennen Sie den noch ungetesteten Umfang. Dies ist das Änderungsprotokoll eines Community-Handbuchs, kein offizielles OpenAI-Release-Log.
