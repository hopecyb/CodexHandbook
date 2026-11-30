---
caseCategory: team
directoryOrder: 115
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 40
outputs: [code, tests, markdown]
title: Mehrere Agents koordinieren – Aufteilung und Zusammenführung an drei Dateien üben
description: Übe an einem synthetischen Tag-Projekt getrennte Dateigrenzen, einzelne Abnahmen, Integrationsprüfungen und Wiederherstellung bei Konflikten.
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Der Autor führte das feste Beispiel aus – Ausgangspunkt 4 fehlgeschlagen, Referenzänderung 4 bestanden, nach Rückwärtspatch wieder 4 fehlgeschlagen; widersprüchliche Patches derselben Datei wurden abgewiesen, nach Wiederherstellung 4 bestanden. Parallele Modellzuweisung wurde nicht praktisch getestet.
  environment: macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0; ohne Drittanbieterabhängigkeiten.
  evidence:
    - label: Übungscode und tatsächliches Ausführungsprotokoll ansehen
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split
assets:
  - path: /downloads/multi-agent-split/multi-agent-split-1.0.0.zip
    purpose: Synthetisches Projekt mit drei Dateigrenzen, Aufteilungsvorlage, Konfliktbeispiele und Rollback-Skript
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
source_revision: '65444d2'
translation_status: draft
translated_at: 2026-11-30
---

Wenn drei Ausführende jeweils „Fertig“ sagen, heißt das nicht, dass ihre Ergebnisse zusammen funktionieren. An einem synthetischen Tag-Projekt aus drei Dateien übst du, Änderungen überschneidungsfrei aufzuteilen und anhand einer gemeinsamen Abnahmevereinbarung zusammenzuführen.

Danach kannst du eine Aufteilungstabelle mit Dateigrenzen und Abnahmebefehlen schreiben und Konflikte bearbeiten, wenn zwei Agents dieselbe Zeile ändern. Die 30–45 Minuten sind redaktionell geschätzt. Du solltest Dateien kopieren sowie Node.js und Python ausführen können. Eine Person kann die Arbeit zunächst nacheinander simulieren; eine automatische Zuweisungsfunktion eines bestimmten Clients ist nicht erforderlich.

![Bauteile werden in drei getrennten Arbeitsbahnen einzeln geprüft und gelangen dann auf denselben Montagetisch](/illustrations/de/a2-parallel-lanes.webp)

## Zuerst eine minimale Aufgabe abschließen

Lade das [vollständige Übungspaket v1.0.0 herunter (ZIP)](/downloads/multi-agent-split/multi-agent-split-1.0.0.zip) oder besorge die vollständigen Materialien aus dem [Übungsverzeichnis](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split) und führe darin diese Bash-Befehle aus. Existiert `work/` bereits, bewahre alte Protokolle und Ergebnisse auf und verwende eine neue Übungskopie.

```sh
test ! -e work && cp -R starter work
cp validation/*.test.mjs work/
node --test work/normalize.test.mjs
```

Der letzte Befehl **soll am Ausgangspunkt fehlschlagen**. Lass zunächst eine Person ausschließlich `work/normalize.mjs` korrigieren. Erst wenn derselbe Test besteht, übst du die Dreieraufteilung. Grüne Tests der Referenzlösung sind kein Beleg für deine eigene Fertigstellung.

## Vollständige Aufgabe: Schnittstellen festlegen, dann parallel arbeiten

Das Projekt bereinigt `[' B ', 'a', 'b', ' ']` zu `['b', 'a', 'b']`, zählt und sortiert dann und gibt zwei Zeilen aus: `a: 1` und `b: 2`. Duplikate müssen erhalten bleiben, sonst fehlt eine Zählung. Die Eingabe ist auf ASCII-Buchstaben und Leerzeichen begrenzt; Produktionsdaten werden nicht verarbeitet.

Die Materialien enthalten `brief.md`, `starter/`, `prompts/`, `solution/`, `failures/` und `validation/`, alles unter CC0. Lest zuerst gemeinsam das Briefing und legt die Schnittstellen „Array → Zählobjekt → Zeichenfolge“ fest, bevor Änderungen beginnen.

| Zuständig | Einzige beschreibbare Datei | Unabhängiger Abnahmebefehl (Übungswurzel) | Erwartung |
|---|---|---|---|
| A | `work/normalize.mjs` | `node --test work/normalize.test.mjs` | Leere Einträge entfernen, Kleinschreibung, Duplikate behalten; 1 bestanden |
| B | `work/summarize.mjs` | `node --test work/summarize.test.mjs` | Häufigkeiten summieren; 1 bestanden |
| C | `work/format.mjs` | `node --test work/format.test.mjs` | Sortieren und ausgeben; 1 bestanden |
| Zusammenführende Person | Obige Ergebnisse einzeln je Datei übernehmen | `node --test work/*.test.mjs` | Alle 3 Modultests und 1 Integrationstest bestanden |

Die Vorlage steht in `prompts/split-template.md`. Trage für reale Aufgaben gemeinsame Ausgangsbasis, schreibgeschützte Abhängigkeiten, Blockierungsbedingungen und Abnahme ein, statt vage Grenzen wie „für das Backend zuständig“ zu setzen. Die zusammenführende Person kopiert die Tests vorab; keine der drei ausführenden Personen bearbeitet sie.

### Teilaufgabe A: Bereinigung

```text
Lies brief.md und validation/normalize.test.mjs, aber nicht solution.
Ändere nur work/normalize.mjs: entferne äußere Leerzeichen, wandle in Kleinschreibung um, entferne leere Einträge und behalte Duplikate.
Schnittstelle unverändert, andere Dateien nur lesen; keine Teständerungen, Abhängigkeiten, Commits oder Pushes.
Führe node --test work/normalize.test.mjs aus.
Liefere Diff dieser Datei, tatsächliche Ausgabe und Exitcode sowie ungeprüfte Punkte; bei Grenzkonflikten anhalten und berichten.
```

### Teilaufgabe B: Zählung

```text
Lies brief.md und validation/summarize.test.mjs, aber nicht solution.
Ändere nur work/summarize.mjs: zähle wiederholte Tags zusammen; ein leeres Array ergibt ein leeres Objekt.
Schnittstelle unverändert, andere Dateien nur lesen; keine Teständerungen, Abhängigkeiten, Commits oder Pushes.
Führe node --test work/summarize.test.mjs aus.
Liefere Diff dieser Datei, tatsächliche Ausgabe und Exitcode sowie ungeprüfte Punkte; bei Schnittstellenkonflikten anhalten und berichten.
```

### Teilaufgabe C: Formatierung

```text
Lies brief.md und validation/format.test.mjs, aber nicht solution.
Ändere nur work/format.mjs: gib tag: count nach ASCII-Tags aufsteigend sortiert und durch Zeilenumbrüche verbunden aus.
Ein leeres Objekt ergibt eine leere Zeichenfolge; Schnittstelle unverändert, andere Dateien nur lesen; keine Teständerungen, Abhängigkeiten, Commits oder Pushes.
Führe node --test work/format.test.mjs aus.
Liefere Diff dieser Datei, tatsächliche Ausgabe und Exitcode sowie ungeprüfte Punkte; bei Grenzkonflikten anhalten und berichten.
```

Die drei Prompts im Paket lassen sich einzeln kopieren. Muss eine Schnittstelle geändert werden, hält die zusammenführende Person betroffene Aufgaben an, aktualisiert die gemeinsame Vereinbarung und weist erneut zu. Nicht jede Person soll eine eigene Schnittstellenvariante kompatibel machen.

## Checkliste vor der Zusammenführung

- [ ] Jede Lieferung basiert auf demselben Originalhash und enthält nur die eigene Datei.
- [ ] Schnittstellen aller drei Module und Bedeutung von Duplikaten sind unverändert.
- [ ] Befehle, tatsächliche Ausgaben und ungeprüfte Punkte sind je Lieferung vollständig.
- [ ] Die Integrationskopie übernimmt Dateien einzeln; kein Verzeichnisersatz überschreibt fremde Arbeit.
- [ ] Alle 4 Tests liefen in der Integrationskopie; drei getrennte grüne Ergebnisse werden nicht bloß zu einem Urteil zusammengefügt.
- [ ] Diff manuell gelesen; keine entfernten oder geänderten Tests, zusätzlichen Abhängigkeiten oder sachfremden Formatierungen.

## Fehlerfall: Zwei Agents ändern dieselbe Datei

**Entworfenes Gegenbeispiel, kein tatsächlicher Modelldialog.** `failures/agent-a.patch` erhält Duplikate; `agent-b.patch` ergänzt in derselben Zeile eine Deduplizierung. Beide meinen, die „Bereinigung“ abgeschlossen zu haben, aber B verletzt die Zählvereinbarung.

Das Skript des Autors wandte in einer temporären Kopie tatsächlich zuerst A an und prüfte dann B mit `git apply --check`; der Exitcode war 1. Auf der ursprünglichen Ausgangsbasis lässt sich B anwenden. Der Fehlschlag entsteht also durch die inzwischen geänderte Lieferbasis. Auch textlich zusammenführbare Änderungen sind nicht automatisch fachlich korrekt.

Schritte zur Wiederherstellung:

1. Schreibzugriffe auf dieselbe Datei anhalten; beide Patches und Fehlerausgabe sichern.
2. Im Briefing bestätigen, dass Duplikate erhalten bleiben müssen, und A exklusiv für diese Datei bestimmen.
3. In einer neuen Ausgangskopie A sowie die ursprünglich B/C zugewiesenen Zähl- und Formatierungsergebnisse übernehmen; Deduplizierungspatch ablehnen.
4. Integrationstests ausführen und bestätigen, dass `b` weiterhin 2-mal gezählt wird; erst nach dokumentierter Entscheidung weiter zusammenführen.

Aus dem fehlerhaften Prompt „Optimiert gemeinsam dieses Verzeichnis; wer zuerst fertig ist, überschreibt“ wird: „Jede Person hat genau eine beschreibbare Datei; Konflikte gemeinsamer Schnittstellen gehen an die zusammenführende Person, niemand überschreibt eigenmächtig.“

## Überprüfung und Wiederherstellung bei Fehlern

Führe in der Übungswurzel aus:

```sh
python3 validation/check.py
```

Tatsächlicher Ablauf: Ausgangspunkt 4 fehlgeschlagen → nach Änderung 4 bestanden → nach Rollback in einer anderen Kopie 4 fehlgeschlagen; Konfliktprüfung Exitcode 1 → nach Wiederherstellung der festgelegten Semantik 4 bestanden. Das Skript selbst endet mit 0; die letzte Zeile lautet `result: PASS; starter hashes unchanged; rollback restored baseline`.

Protokolle stehen in `VERIFICATION.txt` und `validation/run-output.json`, Originalhashes in `validation/input-manifest.json`. Diese Selbstprüfung des festen Beispiels beweist nicht, dass drei Modelle tatsächlich parallel gearbeitet haben, und prüft dein `work/` nicht. Deine Lieferung muss weiterhin die obigen Modul- und Integrationstests durchlaufen.

Sind Einzeltests grün, aber die Integration rot, prüfe Schnittstellen und Duplikatsemantik. Scheitert die Patchprüfung, prüfe die gemeinsame Ausgangsbasis, statt die Anwendung zu erzwingen. Werden Tests nicht gefunden, prüfe aktuelles Verzeichnis und Kopierpfade. Bewahre vorhandene Arbeit auf und wiederhole die Wiederherstellung in einer neuen Kopie; beseitige Fehlschläge nicht durch geänderte Tests.

Zuweisungseinstiege und Begriffe erklärt der [Subagent-Leitfaden](/de/guide/agent-work/subagents/). Wie daraus ein langfristiger Prozess wird, zeigt der [Workflow zur Zusammenarbeit mehrerer Agents](/de/cases/workflows/multi-agent-coordination/). Diese Seite behandelt nur Lieferung und Abnahme dieser einzelnen Übung.
