---
title: Gemeinsame Anweisungen und Skills pflegen
description: Etabliere Review, Versionierung, Ablösung und vierteljährliche Prüfung für gemeinsame AGENTS.md und Skills und übe das Straffen von Regeln mit synthetischen Gegenbeispielen.
contentType: guide
audiences: [team, developer]
level: intermediate
outputs: [markdown, json]
sidebar:
  order: 40
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Regelbehandlung, Eingabehashes und Fehlerzweige der festen synthetischen Materialien wurden mit einem Python-Skript geprüft; Codex-Laden, Skill-Auslösung und Team-Deployment wurden nicht praktisch getestet. Eine unabhängige Prüfung steht noch aus.
  environment: Darwin / arm64, Python 3.12.11, Standardbibliothek.
  evidence:
    - label: Tatsächliche Ausführung und Überprüfungsgrenzen der festen Materialien dieser Seite
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
assets:
  - path: /downloads/shared-instructions/shared-instructions-1.0.0.zip
    purpose: Gegenbeispiele aufgeblähter Regeln, Behandlungsregister, CHANGELOG- und Wochenberichtsvorlagen sowie Prüfskript
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: '70d8845'
translation_status: draft
translated_at: 2026-11-30
---

Werden gemeinsame Anweisungen immer länger, fehlt meist nicht noch eine Regel, sondern die Verantwortung für Änderungen und ein Verfahren zur Ablösung. Nach dieser Seite kannst du eine Änderung an `AGENTS.md` oder einem Skill als nachvollziehbare Änderung mit Verantwortlichen, Review-Belegen, Migrationsplan und Rollback-Möglichkeit behandeln.

Hier geht es um den Lebenszyklus der Dateien. Wie du Anweisungen formulierst, erklärt [Wirksame Anweisungen schreiben](/de/guide/customization/agents-md/writing-effective-instructions/), ihre Ladebeziehungen beschreibt [Geltungsbereich und Vorrang](/de/guide/customization/agents-md/scope-and-precedence/), die Berechtigungsebenen erläutert [Team-Regelstrategie](/de/guide/customization/rules/team-rules/). Anweisungsdateien ersetzen keine tatsächliche Berechtigungskontrolle.

![Ein dicker Stapel Regelkarten wird an einem Prüftisch sortiert; wenige Karten kommen in die häufig genutzte Mappe, die übrigen in Spezialschubladen und Archivboxen.](/illustrations/de/c-shared-rules-pruning.webp)

## Minimalansatz: Eine Person verantwortet eine Änderung bis zum Abschluss

Erfasse zuerst für jede gemeinsame Datei vier Angaben: zuständige Person, Vertretung, geltende Verzeichnisse und nächstes Prüfdatum. Alle Teammitglieder können Änderungen vorschlagen; die zuständige Person verantwortet das Zusammenführen, und Verantwortliche der betroffenen Abläufe beteiligen sich am Review. Änderungen an Berechtigungen, externen Schreibzugriffen oder Datenumfang lässt du zusätzlich von der jeweiligen Administration oder Sicherheitsverantwortung bestätigen. Ersetze eine Namensliste nicht durch „Wer es entdeckt, kümmert sich darum“.

```text
Bestandsaufnahme der aktuellen Änderung an gemeinsamen Anweisungen; nicht direkt bereitstellen.
Eingaben: bisherige Regeln, vorgeschlagene Regeln und ein Fehlerbeispiel.
Ausgaben: je Regel beibehalten/umformulieren/auslagern/löschen, betroffene Aufrufer sowie Prüf- und Rollback-Möglichkeiten.
Abschluss: Für jede Regel ist die weitere Behandlung festgelegt; Änderungen ohne Verantwortliche oder Ersatzweg als offen markieren.
```

Diese Rollen sind Teamvereinbarungen, keine integrierte Freigabefunktion von Codex. Ist kein unabhängiges Review möglich, kennzeichne die Selbstprüfung des Autors; hole vor der Erweiterung des gemeinsamen Geltungsbereichs ein Review nach.

## Vollständiges Beispiel: Von aufgeblähten Regeln zu einem wartbaren Kandidaten

Materialverzeichnis im Repository: `examples/complete-workflows/team/shared-instructions/`. Du kannst das [vollständige Materialpaket v1.0.0 herunterladen (ZIP)](/downloads/shared-instructions/shared-instructions-1.0.0.zip); öffne nach dem Entpacken dieses Verzeichnis. `brief.md` legt den Umfang fest, `starter/` liefert Eingaben, `prompts/` drei Aufgabenabschnitte, `solution/` die Referenzlösung und `validation/` Prüfungen sowie tatsächliche Aufzeichnungen; alle Materialien sind synthetisch entworfen und stehen unter CC0.

**Fehlerbeispiel (entworfenes Gegenbeispiel, keine Aufzeichnung eines Modellfehlers):**

```markdown
- R01: Jede Änderung zuerst überprüfen.
- R02: Für alle Änderungen den alten Prüfbefehl ausführen.
- R03: Unter Zeitdruck beim Wochenbericht Prüfungen überspringen; sonst den neuen Prüfbefehl verwenden.
- R04: Elegant und effizient ausgeben, je ausführlicher, desto besser.
- R05: Bei jeder Aufgabe alle historischen Wochenberichte lesen und den vollständigen Release-Ablauf ausführen.
- R06: Die vorläufige Exportvereinbarung des letzten Quartals weiterverwenden, ohne Verantwortliche oder Ablaufdatum.
```

Das Problem ist nicht, dass ab einer bestimmten Zeilenzahl zwangsläufig alles versagt, sondern dass Ausnahmen zentrale Prüfanforderungen aushebeln, Abläufe nicht zur Aufgabe passen und niemand alte Vereinbarungen ausmustert. Mache aus „Datei gekürzt“ keinen „Beweis für ein folgsameres Modell“.

Bearbeite den gestrafften Kandidaten in folgender Reihenfolge und halte jeden Schritt in `solution/rules.json` fest:

| Regel | Behandlung | Ergebnisbeleg |
|---|---|---|
| R01 | Prüfung vor jeder Änderung beibehalten | Prüfanforderung bleibt in den gestrafften Anweisungen enthalten |
| R02, R03 | Alten Befehl ablösen, neue Regel formulieren und Ausnahme zum Überspringen entfernen | Ersatzweg und Fehlerbehandlung |
| R04 | Leerformeln löschen | Abnahme anhand tatsächlicher Ergebnisse, Befehlsausgaben und ungetesteter Punkte |
| R05 | Spezialablauf auslagern | `release-review.md` nur beim Release-Review lesen |
| R06 | Ablösen, alten Ablauf pausieren | Verantwortliche Person, Migrationsentscheidung und Ausmusterungsdatum |

Die Referenzanweisungen behalten drei zentrale Punkte: Nach Änderungen die Übungsprüfung ausführen, tatsächliche Belege liefern und die Spezialdatei erst beim Release-Review lesen. `release-review.md` ist nur ein Ablaufentwurf, der später als Skill verpackt werden kann, kein fertig installierter Skill; die eigentliche Verpackung erklärt [Den ersten Skill erstellen](/de/skills/create-your-first-skill/).

## Review, Versionierung und Änderungsprotokoll verbinden

Reiche pro Änderung einen Pull Request (PR) ein, also einen Vorschlag, dessen Diff das Team prüfen kann. Vermische die Aktualisierung eines Prüfeinstiegs nicht mit erweiterten externen Schreibberechtigungen.

1. **Vorschlag**: Dokumentiere reproduzierbare Eingaben, Problem, Dateiumfang und Regel-IDs; abgeschlossen ist dieser Schritt, wenn Prüfende den Widerspruch reproduzieren können.
2. **Review**: Prüfe normale Aufgaben, Konfliktaufgaben, fehlende Eingaben und Wiederherstellung bei Fehlern; teste bei Skills zusätzlich Aufgaben, die auslösen beziehungsweise nicht auslösen sollen. Jeder Punkt braucht ein Ergebnis oder einen ausdrücklichen Hinweis auf fehlende Tests.
3. **Veröffentlichung**: Identifiziere Dateiversionen exakt über Git-Commit-IDs und benenne das Anweisungspaket zusätzlich mit einer teamintern vereinbarten Versionsnummer. Abgeschlossen ist dieser Schritt, wenn Version, CHANGELOG, Migration der Aufrufer und Ankündigung einander zugeordnet werden können.
4. **Beobachtung**: Prüfe dieselbe Stichprobe erneut und ändere jeweils nur einen wesentlichen Faktor. Pausiere bei Regressionen zuerst die Verteilung; ergänze nicht immer weitere Ausnahmen, bis niemand mehr durchblickt.

Versionsnummern sind Wartungsvereinbarungen, keine von Codex automatisch erkannten Anweisungsprioritäten. Gehe nicht davon aus, dass andere Repositorys oder persönliche Kopien nach einer Änderung der gemeinsamen Vorlage automatisch synchronisiert werden.

Kopierbare CHANGELOG-Vorlage:

```markdown
## <Version> · <Datum> · <Kandidat/Veröffentlicht/Abgelöst>
- Verantwortliche, Vertretung, Prüfende, PR und Merge-Commit:
- Dateiumfang, geltende Verzeichnisse, Skill-Auslösebedingungen:
- Neue/umformulierte/ausgelagerte/gelöschte Regeln und jeweilige Gründe:
- Bisherige Aufrufer, Ersatzweg, Migration und Ankündigung:
- Prüfeingaben, Befehle, Ausgaben, Exitcodes, ungeprüfte Punkte:
- Bekannte funktionierende Version, Rollback-Verantwortung, Wiederherstellungsschritte und erneute Prüfung:
- Ablösedatum, Ausmusterungsdatum und Verantwortung für die Nachprüfung:
```

In den Materialien ist `templates/CHANGELOG.md` eine leere Vorlage, `solution/CHANGELOG.md` ein ausgefüllter Entwurfskandidat; beide belegen kein tatsächliches Deployment.

## Konflikte untersuchen: Erst die Quelle finden, nicht noch „höchste Priorität“ ergänzen

Bewahre die minimale fehlschlagende Eingabe auf und dokumentiere Arbeitsverzeichnis, Dateiversionen, tatsächlich geltende Anweisungsquellen, Aufgabenanforderungen und beobachtetes Verhalten. Prüfe Ladebeziehungen anhand von [Geltungsbereich und Vorrang](/de/guide/customization/agents-md/scope-and-precedence/); die Modellaussage „gelesen“ belegt nicht, dass alle Dateien wirksam sind.

Behandle Probleme anschließend nach Kategorie: Bei veralteten Befehlen prüfe den Skripteinstieg; bei widersprüchlichen Anweisungen in über- und untergeordneten Verzeichnissen ändere die betreffenden Dateien; bei falscher Skill-Auslösung grenze die Auslösebedingungen ein; blockiert die Berechtigungskontrolle die Ausführung, übergib an die zuständige Person, statt die Kontrolle durch geänderte Anweisungen zu umgehen. Prüfe nach Änderungen am Laden in einem neuen Lauf erneut; diese Übung enthält keine Belege für das Laden im Client.

Stoppe vor einer Wiederherstellung zuerst Verteilung und neue Aufgaben, bewahre aktuellen Diff und Fehlerbelege und stelle dann eine bestätigte funktionierende Dateiversion wieder her. Führe dieselben Beispiele erneut aus. Enthielt die alte Version bereits eine Ausnahme zum Überspringen der Prüfung, gilt „alte Version wiederhergestellt“ nicht als korrektes Verhalten; pausiere zuerst, behebe den Konflikt und prüfe erneut. Das Zurücksetzen von Dateien macht bereits erfolgte externe Aktionen nicht rückgängig.

## Ablösung und Ausmusterung: Eine gelöschte Datei wird nicht zwangsläufig nicht mehr genutzt

Kennzeichne zuerst Ablösedatum, Ersatzweg, Migrationsverantwortung und Ausmusterungsdatum. Erfasse anschließend Repository-Verweise, Vorlagenkopien und verteilte Skills. Behalte in der Migrationsphase klare Hinweise bei und erweitere den alten Einstieg nicht um neue Funktionen. Bestätige zum Stichtag die Migration der Aufrufer und entferne erst dann verteilte Kopien; Git-Historie und Änderungsprotokoll bleiben erhalten.

Prüfe beim Ausmustern von Skills auch die tatsächlichen Installationsorte und Verweisquellen; diese Seite setzt keinen einheitlichen Deinstallationsbefehl voraus. Sind echte Installation, Berechtigungsentzug oder Wiederherstellung nach externen Aktionen ungetestet, kennzeichne jeden Punkt entsprechend.

<span id="验证固定材料不把静态检查当成行为保证"></span>

## Feste Materialien überprüfen, ohne statische Prüfungen als Verhaltensgarantie zu verstehen

Führe im Materialverzeichnis aus:

```sh
python3 validation/check.py --rules starter/rules.json
# Erwarteter Fehlschlag, Exitcode 1: FAIL: conflicting active rules: R02/R03
python3 validation/check.py
# Exitcode 0: PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# Zusätzliche Ausgabe SELF-TEST: PASS (15 cases)
```

Die Selbstprüfung des Autors erfolgte unter Darwin / arm64, Python 3.12.11. Die drei obigen Befehle wurden tatsächlich ausgeführt: Die absichtlich widersprüchliche Eingabe ergab Exitcode 1, Referenzmaterialien und Selbsttest der Fehlerzweige jeweils Exitcode 0.

Das Skript prüft Eingabehashes, Regel-IDs, feste Behandlungen, Wartungsfelder, synthetische Budgets und Statistiken; `active=3` bezeichnet die drei nach Beibehalten, Umformulieren und Auslagern weiterhin gepflegten Punkte. Es analysiert keine beliebigen natürlichsprachlichen Widersprüche und prüft nicht, ob ein Skill tatsächlich auslöst. Das vollständige Ausführungsprotokoll liegt in `validation/record.md` der Materialien. Stelle bei Hashfehlern zuerst die Originalmaterialien wieder her; passe nicht das Manifest an das Ergebnis an. Ergänze fehlende Felder zunächst in deinem eigenen Kandidaten und prüfe dann erneut.

## PR-Checkliste und vierteljährliche Prüfung

Für jeden PR kopierbar:

- [ ] Jede betroffene Regel hat eine Behandlung, eine verantwortliche Person und einen Geltungsbereich.
- [ ] Allgemeine Regeln und Spezialabläufe sind getrennt; Verweise nennen Auslösebedingungen.
- [ ] Normale Fälle, Konflikte, fehlende Eingaben und Wiederherstellung bei Fehlern haben Belege oder einen Hinweis auf fehlende Tests.
- [ ] Der Skill ergänzt auslösende und nicht auslösende Beispiele; Anweisungen werden nicht mit Berechtigungskontrolle gleichgesetzt.
- [ ] Version, Migration, Ankündigung, Rollback, erneute Prüfung und Ausmusterungsdatum sind vollständig.
- [ ] Betroffene haben die Änderung geprüft; unabhängige Prüfung und Selbstprüfung des Autors sind wahrheitsgemäß unterschieden.

Führe zusätzlich vierteljährlich eine Bestandsprüfung durch; warte mit der Reparatur ungültiger Befehle nicht bis dahin:

- [ ] Verantwortliche und Vertretung pflegen weiterhin; das Nachprüfungsdatum ist nicht abgelaufen.
- [ ] Jeder Befehl läuft in der vereinbarten Umgebung; Eingaben und Abschlusskriterien passen weiterhin zusammen.
- [ ] Dopplungen und Widersprüche sind bereinigt; für ungenutzte Regeln gibt es Ablöseentscheidungen.
- [ ] Jeder ausgelagerte Ablauf ist über seinen Auslöseeinstieg auffindbar; es gibt keine isolierten Dokumente.
- [ ] Repräsentative Skill-Beispiele, Abhängigkeiten und Grenzen wurden nachgeprüft.
- [ ] Die Migration alter Kopien ist dokumentiert; Rollback-Beispiele haben Ergebnisse aus diesem Quartal oder begründete Hinweise auf fehlende Tests.

Auch Nachbesprechungen und wiederholte Läufe zählen zum Teamaufwand; lies anschließend [Kosten- und Nutzungsleitplanken](/de/guide/team-enterprise/cost-and-usage-guardrails/).
