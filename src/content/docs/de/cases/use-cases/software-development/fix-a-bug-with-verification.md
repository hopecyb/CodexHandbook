---
caseCategory: development
casePreparation: repository
level: beginner
directoryOrder: 50
contentType: case
outputs: [code, tests, markdown]
legacyVerification:
  status: "verified"
  products: "CLI / IDE"
  basis: "Beim Ausgangsbeispiel wurde der erwartete Fehlschlag von 1 der 3 Tests verifiziert; bei der Referenzlösung wurde das Bestehen aller 3 Tests verifiziert. Die Seite ordnet die Nachweiskette nach rotem Test, Ursache, minimalem Fix, grünem Test, Regression und manueller Prüfung."
  checkedAt: "2026-08-25"
title: 'Fallbeispiel: Bugfix mit Verifikation'
description: Behebe einen ausführbaren Fehler in einer Rabattberechnung anhand einer roten Reproduktion, Ursachenanalyse, minimalen Korrektur, grünen Regressionstests und einer Diff-Prüfung.
locale: de
source_locale: zh-CN
source_revision: '7b2fd73'
translation_status: draft
translated_at: '2026-12-22'
---

Arbeite mit einer eigenen Kopie des Warenkorb-Beispiels aus dem Repository. Reproduziere zuerst den fehlgeschlagenen Test und zeige dann mit denselben Tests, dass deine Änderung den Fehler behebt.

## Metadaten

| Feld | Inhalt |
|---|---|
| Zielgruppe | Entwickler |
| Client | CLI oder IDE (lokales Repository) |
| Geschätzte Dauer | 25–45 Minuten |
| Vorkenntnisse | Einen Node.js-Befehl im Terminal ausführen und einfaches JavaScript lesen können |
| Abhängigkeiten | Node.js 22.16+ und Git (unter Windows genügt Git for Windows); keine npm-Pakete |
| Früherer Prüflauf | [Testergebnisse für Ausgangscode und Musterlösung](/downloads/developer-path/run-record.json); prüfe deine Arbeitskopie separat. |

## 1. Ziel und Kontext

**Fachlicher Kontext:** Die Warenkorbfunktion `calculateTotal` nimmt einen Rabatt in Prozent entgegen. Ohne Rabatt ist das Ergebnis korrekt. Wird jedoch `10` für einen Rabatt von 10 % übergeben, multipliziert die Funktion direkt mit `10` und erzeugt dadurch einen negativen Betrag.

**Ziel:** Finde den Fehler in der Rabattberechnung, implementiere den kleinsten möglichen Fix und belege mit derselben Testsuite den Übergang von Rot zu Grün.

**Erfolgskriterien:**

- Im Ausgangszustand schlägt zuverlässig genau 1 Test fehl; die Assertion zeigt „36 erwartet, -360 erhalten“
- Nach dem Fix bestehen alle 3 Tests
- Der Fix ändert nur die Umrechnung des prozentualen Rabatts und schreibt die Warenkorb-API nicht neu
- Du kannst erklären, weshalb der grüne Test nach dem Fix zusammen mit dem roten Test vor dem Fix festgehalten werden muss

**Nicht im Umfang:** Bibliotheken für Geldbeträge, Steuern, Währungsumrechnung, Abhängigkeitsaktualisierungen und Benutzeroberflächen.

![Workflow für einen verifizierten Bugfix](/illustrations/de/flow-bug-fix.webp)

Die beiden Rückwege im Diagramm sind entscheidend: Schlagen die relevanten Tests fehl, kehrst du zum minimalen Fix zurück. Schlägt die vollständige Regression oder die Diff-Prüfung fehl, gehst du zurück zur Ursachenanalyse. Entferne keine Assertions und vergrößere nicht den Änderungsumfang, nur um möglichst schnell grüne Tests zu erhalten.

<a id="powershell-cart"></a>

## 2. Materialien vorbereiten

Hole den Code aus dem [Übungsverzeichnis im Repository](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix). Wenn du im Stammverzeichnis des Repositorys beginnst, wechsle zuerst ins Übungsverzeichnis:

```sh
cd examples/complete-workflows/developer/verified-bug-fix
```

Öffne dieses Verzeichnis in Codex; `brief.md` und `starter/` müssen sichtbar sein. Führe hier alle folgenden Befehle aus. Lege beim ersten Durchgang eine frische Arbeitskopie an. Hast du `work/` im [Entwickler-Lernpfad](/de/guide/learning-paths/developer/) bereits angelegt, verwende es weiter, ohne erneut zu kopieren.

**Bash (macOS / Linux):**

```bash
# Erster Versuch; existieren die Verzeichnisse schon, abbrechen und den letzten Stand prüfen.
if [ ! -e work ] && [ ! -e evidence ]; then
  cp -R starter work && mkdir evidence &&
    git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-before.txt
else
  echo 'work or evidence already exists; keep the previous run'
fi
```

**Windows PowerShell (im selben Terminal ausführen):**

```powershell
if ((Test-Path work) -or (Test-Path evidence)) { throw "Keep the previous run; choose a fresh exercise folder." }
Copy-Item -LiteralPath starter -Destination work -Recurse -ErrorAction Stop
New-Item -ItemType Directory -Path evidence -ErrorAction Stop | Out-Null
$original = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
$original.Hash | Set-Content evidence/starter-before.txt
```

| Verzeichnis | Zweck |
|---|---|
| `starter/` | Fehlerhafter Ausgangscode. Für den Vergleich unverändert lassen. |
| `work/` | Deine Arbeitskopie: Hier reproduzierst, behebst und prüfst du den Fehler. |
| `solution/` | Musterlösung zum abschließenden Vergleich. Ihre Tests prüfen nicht deine Arbeitskopie. |

Lies zuerst `brief.md`. Wenn `work/` bereits Änderungen enthält und du neu anfangen willst, nimm eine frische Kopie des gesamten Übungsverzeichnisses und behalte deine bisherige Arbeit.

<figure class="workshop-illustration">
  <img src="/illustrations/en/powershell-cart.webp" srcset="/illustrations/en/powershell-cart-560.webp 560w, /illustrations/en/powershell-cart.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Ein Warenkorbzeichen auf demselben Satz Testkarten; die Originale sind versiegelt, zwei Testfächer zeigen ein Kreuz und einen Haken." loading="lazy" decoding="async">
  <figcaption>Rot und Grün müssen dieselbe Arbeitskopie testen; reichen Sie nicht die Musterlösung anstelle Ihrer Korrektur ein.</figcaption>
</figure>

## 3. Schritt 1: Den roten Test reproduzieren

Teste vom Übungsverzeichnis aus die noch unveränderte Arbeitskopie. Bewahre die Fehlerzusammenfassung aus dem Terminal auf:

**Bash:**

```bash
node --test work/cart.test.js > evidence/red.txt 2>&1
echo "red exit=$?"
cat evidence/red.txt
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/red.txt
"red exit=$LASTEXITCODE"
Get-Content evidence/red.txt
```

Erwartung: Der Befehl endet mit einem von null verschiedenen Status; 1 von 3 Tests schlägt fehl. Der entscheidende Nachweis sieht ungefähr so aus:

```text
Expected values to be strictly equal:

-360 !== 36
```

Ist der Test grün, halte an. Prüfe, ob du versehentlich `solution/` getestet hast, und vergleiche Implementierung und Tests in `work/` mit `starter/`. Reproduziere den Fehler, bevor du etwas änderst.

## 4. Schritt 2: Schreibgeschützte Untersuchung

### Untersuchen

```text
Ändere noch keine Dateien. Lies:
- brief.md
- work/cart.js
- work/cart.test.js

Erläutere in höchstens 6 Punkten:
1. Welche Eingabe den Fehler auslöst;
2. welcher Wert erwartet und welcher tatsächlich zurückgegeben wird;
3. wie sich Prozentwert und Faktor in der Formel unterscheiden;
4. in welcher Zeile der kleinste Fix erfolgen sollte;
5. welches öffentliche Verhalten unverändert bleiben muss;
6. welche Prüfungen nach dem Fix auszuführen sind.
```

Eine zutreffende Ursachenanalyse muss festhalten: Der Aufrufer übergibt `10` als 10 %, die Implementierung berechnet jedoch direkt `subtotal * 10`. Die Umrechnung durch Division mit `100` fehlt.

## 5. Schritt 3: Den minimalen Fix planen und ausführen

```text
Ändere ausschließlich die Umrechnung des prozentualen Rabatts in work/cart.js.
Lass starter/ und solution/ unverändert.
Ändere weder Funktionsname, Parameter, Test-Assertions noch Dateistruktur und füge keine Abhängigkeiten hinzu.

Führe nach dem Fix der Reihe nach Folgendes aus:
1. node --test work/cart.test.js ausführen;
2. die tatsächliche Testzusammenfassung zeigen;
3. die geänderte Zeile und ihren Grund zusammenfassen;
4. nichts committen und nichts pushen.
```

Der Kern des minimalen Fixes lautet:

```js
const discount = subtotal * (discountPercent / 100);
```

Ändere im Test nicht `36` in `-360`, um einen grünen Test zu erhalten. Damit würdest du lediglich die Erwartung umschreiben, nicht die fachliche Regel reparieren.

## 6. Schritt 4: Den grünen Test verifizieren

Starte im selben Übungsverzeichnis erneut den zuvor fehlgeschlagenen Befehl und vergleiche die Dateien mit den Originalen:

**Bash:**

```bash
node --test work/cart.test.js > evidence/green.txt 2>&1
echo "green exit=$?"
cat evidence/green.txt
diff -u starter/cart.js work/cart.js
echo "implementation diff exit=$?"
diff -u starter/cart.test.js work/cart.test.js
echo "test diff exit=$?"
node --test starter/cart.test.js > evidence/original.txt 2>&1
echo "original exit=$?"
git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-after.txt
cmp evidence/starter-before.txt evidence/starter-after.txt && echo 'original unchanged'
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/green.txt
"green exit=$LASTEXITCODE"
Get-Content evidence/green.txt
git --no-pager diff --no-index -- starter/cart.js work/cart.js
"implementation diff exit=$LASTEXITCODE"
git --no-pager diff --no-index -- starter/cart.test.js work/cart.test.js
"test diff exit=$LASTEXITCODE"
node --test starter/cart.test.js *> evidence/original.txt
"original exit=$LASTEXITCODE"
$after = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
if (Compare-Object (Get-Content evidence/starter-before.txt) $after.Hash -SyncWindow 0) { throw "Original changed" }
"original unchanged"
```

Beide Wege lesen denselben Code. Grün heißt **3 bestanden, Exit 0**; das Implementierungs-Diff darf nur die Prozentumrechnung ändern (Exit 1 bedeutet Unterschiede), das Test-Diff bleibt leer mit Exit 0. Öffnen Sie `evidence/original.txt`: Das Original muss weiterhin **2 bestanden, 1 fehlgeschlagen, Exit 1** liefern, und die Fingerabdrücke beider Originale müssen den anfänglichen entsprechen. Nur auf vorhandene Dateien oder Exit-Codes zu schauen, ohne Assertions und Diffs zu lesen, gilt nicht als bestanden.

**Prüfumfang:** Der Autor hat diese Kette unter macOS/Bash ausgeführt, nicht unter Windows. Unter Windows können Sie im Wurzelverzeichnis der Übung `.\verify-windows.ps1` ausführen (PowerShell, Node und Git nötig). Es wendet die Referenzänderung in einem neuen temporären Verzeichnis an und prüft Rot, Grün, Diffs und Original-Fingerabdrücke einzeln; ein erfolgreiches Skript bedeutet nicht, dass Ihre eigene Korrektur bestanden hat, behalten Sie also die manuellen Aufzeichnungen.

Die Verifikationsaufzeichnung muss mindestens Folgendes enthalten:

| Nachweis | Zu beantwortende Frage |
|---|---|
| Fehlgeschlagener Befehl vor dem Fix | Lässt sich das ursprüngliche Problem zuverlässig reproduzieren? |
| Fehlgeschlagene Assertion | Deckt der Test diesen Bug tatsächlich ab? |
| Code-Diff | Betrifft die Änderung ausschließlich die Ursache? |
| Relevanter Test nach dem Fix | Verhält sich dieselbe Funktion jetzt korrekt? |
| Umfassendere Tests | Wurde benachbarte Funktionalität beschädigt? |

Dieses Übungsverzeichnis enthält nur eine Testsuite. In einem echten Projekt führst du zusätzlich die in `AGENTS.md` angegebenen Lint-, Typprüfungs- und vollständigen Testbefehle aus.

## 7. Schritt 5: Review

```text
Prüfe diesen Fix, ohne Dateien zu ändern. Liste zuerst die Findings auf und ziehe dann ein Fazit:
- Wurde die Umrechnung des Prozentwerts tatsächlich korrigiert, statt den Test abzuschwächen?
- Wurden Funktionssignatur oder sachfremde Logik verändert?
- Sind leerer Warenkorb, kein Rabatt und 10 % Rabatt abgedeckt?
- Welche Risiken bei der Genauigkeit von Geldbeträgen liegen weiterhin außerhalb dieses Beispiels?
```

Prüfe außerdem manuell, dass keine zusätzlichen Abhängigkeiten, Debug-Protokolle, Formatierungen ganzer Dateien oder Git-Aktionen enthalten sind.

## 8. Fehler und Wiederherstellung

| Problem | Vorgehen |
|---|---|
| Der Ausgangstest schlägt nicht fehl | Prüfe, ob du `work/cart.test.js` getestet hast. Behalte bestehende Änderungen und beginne in einer separaten, unveränderten Kopie der Übung neu. |
| Der Test wird nach seiner Änderung grün | Vergleiche den Test mit dem Original, stelle die ursprünglichen Assertions in der Kopie wieder her und korrigiere nur `work/cart.js`. |
| Der relevante Test schlägt weiter fehl | Vergleiche den fehlerhaften Wert und prüfe, ob `/ 100` an der falschen Stelle steht |
| Die vollständige Testsuite weist neue Fehler auf | Kehre zur Ursachenanalyse zurück und prüfe öffentliches Verhalten sowie Änderungsumfang |
| Ein Test schlägt nur gelegentlich fehl | Stabilisiere zuerst die Testumgebung; ein einzelner grüner Lauf ist kein Nachweis |

## 9. Die Übung auf ein echtes Repository übertragen

Ersetze die Beispielpfade durch deine Dateien, behalte aber die Nachweisstruktur bei:

```text
Ziel: [beobachtbares Fehlverhalten] beheben.
Reproduktionsbefehl: [genauer Befehl]; aktuell schlägt er zuverlässig mit [entscheidende Assertion] fehl.
Umfang: Nur [Implementierungsdatei] und erforderliche Tests ändern; kein Refactoring und keine Abhängigkeitsaktualisierung.
Abnahme: Der ursprünglich fehlgeschlagene Test besteht; neue Grenzfalltests bestehen; [vollständiger Befehl] besteht; der Diff enthält keine sachfremden Änderungen.
Berechtigungen: Nicht pushen, veröffentlichen oder Produktionsdaten ändern; bei Bedarf an weiteren Berechtigungen anhalten und den Grund nennen.
Untersuche zuerst nur lesend Ursache und Risiken. Warte mit Änderungen, bis ich den Plan bestätigt habe.
```

## 10. Verstetigen

- Wenn diese Bugklasse wiederholt auftritt, ergänze eine Regel in `AGENTS.md`
- Du kannst einen Skill namens `regression-guard` erstellen, der rote Tests, grüne Tests und Regressionsnachweise zwingend aufzeichnet
- Nimm häufige Grenzfalltests in CI auf, statt sie nur im Gespräch zu belassen

## 11. Verwandte Kapitel

- [Erst diagnostizieren, dann beheben](/de/cases/workflows/diagnose-before-fixing/)
- [Lernpfad für Entwickler](/de/guide/learning-paths/developer/)
- [Tests ausführen](/de/guide/quality/run-tests/)
- [Diffs prüfen](/de/guide/quality/review-diffs/)
- [Fertigstellungskriterien definieren](/de/prompts/define-done/)
