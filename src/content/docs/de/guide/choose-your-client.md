---
title: Den passenden Codex-Client auswählen
description: "Desktop-App, CLI, IDE oder Cloud wählen und an einer Projektkopie üben, nur eine Team-Vereinbarung aus Claude Code oder Cursor zu übernehmen."
sidebar:
  order: 2
locale: de
source_locale: zh-CN
source_revision: '0f19ac4'
translation_status: draft
translated_at: '2026-12-22'
legacyVerification:
  status: verified
  products: "App / CLI / IDE / Cloud"
  basis: Mit den aktuellen offiziellen Informationen zur ChatGPT-Desktop-App, Codex CLI, IDE und Cloud abgeglichen. Die Empfehlungen richten sich nach Arbeitsort und Interaktionsweise und unterscheiden
    die VS-Code-kompatible Erweiterung ausdrücklich von den jeweiligen Integrationen für Xcode und JetBrains.
  checkedAt: '2026-08-26'
---

Beim ersten Einstieg in Codex musst du nicht Dutzende Funktionen vergleichen. Beantworte zunächst eine Frage: **Wo findet diese Arbeit hauptsächlich statt?**

Sie kommen von einem anderen Werkzeug? Springen Sie zu [Von Claude Code oder Cursor zu Codex wechseln](#agent-import) und übernehmen Sie zuerst nur eine Regel in einem Übungsprojekt.

![Auswahl eines Codex-Clients: Vom Arbeitsort zur Desktop-App, CLI, IDE-Erweiterung oder Cloud](/illustrations/de/flow-client-selection.webp)

## In 30 Sekunden entscheiden

| Die Arbeit findet hauptsächlich hier statt | Bevorzugter Einstieg | Am besten geeignete Interaktion |
|---|---|---|
| Zwischen mehreren lokalen Projekten und parallelen Aufgaben | **Desktop-App** | Aufgaben verfolgen, Diffs prüfen, Genehmigungen bearbeiten und längere Arbeiten verwalten |
| Im Terminal, in Skripten oder bestehenden Kommandozeilenabläufen | **CLI** | Aufgaben direkt übergeben, Befehle ausführen und Skripte mit Automatisierungen kombinieren |
| In VS Code, einem kompatiblen Editor, Xcode oder JetBrains | **IDE-Integration** | Mit Editor-Kontext fragen, Änderungen direkt vornehmen und prüfen |
| In einem verbundenen Remote-Repository und einer isolierten Umgebung | **Cloud** | Aufgaben in der Cloud ausführen, parallel bearbeiten und Ergebnisse später prüfen |

Wenn du keine klare Präferenz hast, ist die **Desktop-App** meist der anschaulichste Einstieg. Arbeitest du bereits dauerhaft im Terminal oder in VS Code, sparst du durch den Verbleib in deiner vertrauten Oberfläche Kontextwechsel.

## Welche Aufgabe die vier Einstiege jeweils lösen

### Desktop-App: Steuerzentrale für lokale Arbeit

Die Desktop-App eignet sich für Arbeiten, bei denen Aufgabenstatus, Dateiänderungen und Genehmigungen übersichtlich bleiben sollen. Sie ist besonders geeignet, um:

- mehrere Aufgaben oder Projekte gleichzeitig zu verfolgen
- parallele Änderungen mit Worktrees zu isolieren
- nach einer Diff-Prüfung Rückfragen oder Korrekturen anzustoßen
- länger laufende Arbeit an lokalen Projekten zu organisieren

Beispiel: Eine Aufgabe behebt eine Login-Regression, eine andere untersucht ausschließlich lesend einen Leistungsengpass. Anschließend prüfst du beide Ergebnisse getrennt.

### CLI: Codex in den Terminal-Workflow integrieren

Die CLI richtet sich an Personen, die ihre Projekte bereits über die Kommandozeile verwalten. Sie liegt direkt neben Testbefehlen, Git und Skripten und erleichtert es, identische Abläufe in der Teamdokumentation festzuhalten.

```bash
codex
```

Beispiel: Starte Codex im Stammverzeichnis des Repositorys. Lass zuerst den fehlschlagenden Test ausführen, die Ursache bestimmen und die kleinste Änderung implementieren. Verifiziere den Fix anschließend mit demselben Testbefehl.

### IDE-Integration: Am aktuellen Code arbeiten

IDE-Integrationen eignen sich, wenn eine Frage eng mit der gerade geöffneten Datei, der Auswahl oder dem Diff zusammenhängt. Derzeit gibt es zwei Arten der Unterstützung: VS Code, Cursor, Windsurf und andere kompatible Editoren verwenden die Codex-Erweiterung; Xcode und JetBrains-IDEs besitzen jeweils eigene Codex-Integrationen.

Beispiel: Markiere eine schwer verständliche Funktion, lass Ein- und Ausgaben sowie Fehlerpfade erklären und fordere anschließend Tests für Grenzfälle an.

### Cloud: Aufgaben an eine isolierte Remote-Umgebung delegieren

Cloud eignet sich für verbundene Remote-Repositorys und Aufgaben, die unabhängig vom lokalen Rechner ausgeführt werden sollen. Cloud-Aufgaben laufen in isolierten Umgebungen und eignen sich für parallele Untersuchungen, längere Aufgaben und die gebündelte Prüfung nach Abschluss.

Beispiel: Delegiere drei voneinander unabhängige Repository-Probleme an drei Cloud-Aufgaben. Warte auf ihre Änderungen und Verifikationsnachweise und prüfe die Ergebnisse dann einzeln.

## Du musst dich nicht auf einen Einstieg beschränken

Ein Workflow kann mehrere Oberflächen nacheinander nutzen:

1. Kläre in der IDE eine Frage zur aktuellen Datei.
2. Übergib eine längere Untersuchung an die Desktop-App oder Cloud.
3. Führe in der CLI die vereinbarten Prüfbefehle des Teams aus.
4. Prüfe den endgültigen Diff in der Desktop-App oder einer Code-Review-Oberfläche.

Entscheidend ist nicht, welcher Einstieg „am leistungsfähigsten“ ist, sondern **welcher deinem aktuellen Kontext am nächsten ist und dessen Ergebnisse sich am einfachsten prüfen lassen**.

## Zwei typische Szenarien

### Szenario 1: Zum ersten Mal einen Bug in einem echten Projekt beheben

Beginne mit der Desktop-App. Dort siehst du Aufgabengespräch, Änderungen und Berechtigungsanfragen gleichzeitig. Nachdem du einen vollständigen Zyklus abgeschlossen hast, kannst du CLI oder IDE ausprobieren.

### Szenario 2: Das Team hat feste Befehle und CI-Konventionen

Beginne mit der CLI und dokumentiere Installations-, Test- und Formatierungsbefehle in `AGENTS.md`. So kann Codex bei jeder Aufgabe dieselben Projektregeln befolgen.

<a id="agent-import"></a>

## Von Claude Code oder Cursor zu Codex wechseln

Die erste Migration beantwortet nur eine Frage: **Lässt sich die Übergabevereinbarung eines Projekts übernehmen, ohne einen veralteten Testbefehl, andere Projekte oder private Chats mitzunehmen?** Der offizielle Import löscht die Konfiguration des alten Werkzeugs nicht, und ein importiertes Projekt kann weiterhin auf denselben Ordner zeigen. Üben Sie deshalb zuerst an einer Kopie. [OpenAI: Aus einem anderen Agenten importieren](https://learn.chatgpt.com/docs/import)

<figure class="workshop-illustration">
  <img src="/illustrations/en/agent-import.webp" srcset="/illustrations/en/agent-import-560.webp 560w, /illustrations/en/agent-import.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Eine Regelkarte wandert vom alten Ordner in einen neuen, die anderen Karten bleiben, wo sie waren." loading="lazy" decoding="async">
  <figcaption>Übernehmen Sie nur die Vereinbarung, die Sie jetzt prüfen wollen. Das alte Projekt und persönliche Unterlagen müssen nicht mit umziehen.</figcaption>
</figure>

### Mit einem kleinen Projekt beginnen, das einen Konflikt enthält

Öffnen Sie ein Terminal im [Warenkorb-Übungsverzeichnis des Handbuch-Repositorys](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix) und führen Sie mit Node.js 22.16+ einen Vorbereitungsbefehl aus:

```sh
node prepare-agent-import.mjs init claude
# Sie kommen von Cursor? Ersetzen Sie claude durch cursor. Führen Sie nur eines von beiden aus.
```

Das Skript legt im temporären Systemverzeichnis zwei identische Projekte an: `before/` bleibt versiegelt, **öffnen Sie nur `trial/`**. Die Claude-Variante enthält `CLAUDE.md`, die Cursor-Variante `.cursor/rules/cart.mdc`. Beide Quellregeln verlangen, dass eine Übergabe eine Ticketnummer trägt (Beispiel `CART-17`): Fehlt sie, ist beim Autor nachzufragen, nie zu erfinden. Beide enthalten außerdem noch das veraltete `npm test`. Die vorhandene `AGENTS.md` des Projekts verlangt `node --test cart.test.js`, und `package.json` hat kein test-Skript.

Bleiben Sie im Wurzelverzeichnis der Übung und ersetzen Sie das Argument in Anführungszeichen durch den **vollständigen lab-Pfad**, den das Skript gerade ausgegeben hat, nicht den trial-Pfad. Vor dem Import einmal ausführen:

```sh
node prepare-agent-import.mjs check "durch den vollständigen lab-Pfad ersetzen"
```

Sie sollten `changed: (none)` und 3 bestandene Tests sehen, aber `ticket rule marker: false` und `project check: pending` (Exit 1). Genau diesen Zustand wollen Sie ändern: **die Projektregel übernehmen, ohne den Fachcode anzufassen**.

### Einstieg wählen und nur die Projektanweisungen mitnehmen

| Einstieg | Wo beginnen | Was diesmal auswählen |
|---|---|---|
| ChatGPT-Desktop-App | Einstellungen → **Import** → Import, dann Claude Code oder Cursor wählen; in der älteren Oberfläche unter General nach **Import other agent setup** suchen. | Unter den vorgeschlagenen Projekten und Projekteinstellungen den absoluten Pfad prüfen. Nur `trial/` und dessen Projektanweisungen wählen, keine Chats, persönlichen Einstellungen, Plugins oder andere Ordner. Für die Übung keine automatische Aktualisierung aktivieren. |
| Codex CLI | Zuerst nach `trial/` wechseln, `codex` starten, im Leerlauf `/import` ins Eingabefeld tippen, nicht `codex import` in der Shell. | Claude Code oder Cursor wählen, aktuelles Verzeichnis und Kandidatenliste prüfen; Ziel bleibt eine einzige Projektanweisung. Eine Remote-Verbindung liest die Daten der Maschine, auf der Daemon oder Server läuft; ist das nicht der Übungsrechner, nicht fortfahren. |

Quelldateien, Einstellungen, MCP, Plugins, Skills und letzte Chats sind verschiedene Dinge. OpenAI übernimmt unterstützte Anweisungen nach `AGENTS.md`, Einstellungen können `config.toml` entsprechen, und manche Verbindungen brauchen eine eigene Autorisierung. Ein gefundenes Projekt bedeutet nicht, dass Konten, Zugangsdaten oder der gesamte Verlauf umgezogen sind. Für letzte Chats gelten in der CLI weitere Grenzen; wählen Sie diesmal keinen. Siehe [was der Desktop-Import unterstützt und was danach zu prüfen ist](https://learn.chatgpt.com/docs/import) und [`/import` in der CLI](https://learn.chatgpt.com/docs/developer-commands#import-claude-code-or-cursor-setup-with-import).

### Erst die Unterschiede lesen, dann entscheiden, was bleibt

1. Findet der Client das Beispiel nicht, ist die Auswahl zu grob oder wird gemeldet, dass die vorhandene `AGENTS.md` überschrieben wird, brechen Sie ab. **Sie müssen nicht die globale Konfiguration wählen, nur damit die Übung gelingt.** Die eine Ticketregel von Hand in `trial/AGENTS.md` einzupflegen ist eine prüfbare Migration Punkt für Punkt.
2. Vergleichen Sie in der Kopie `AGENTS.md` vor und nach dem Import. Behalten Sie `node --test cart.test.js`; übernehmen Sie aus der Quellregel „Die Übergabe enthält die Ticketnummer (z. B. CART-17); fehlt sie, den Autor fragen, nichts erfinden“ und verwerfen Sie `npm test`. Ändern Sie die Quellregel nicht und ergänzen Sie kein npm-Skript, um ihr zu genügen. Sind weitere Regeln oder Dateien hinzugekommen, erst die Unterschiede ansehen und kein vermischtes Ergebnis akzeptieren; mit erneutem `init` eine neue Probe anlegen, statt Originale zu überschreiben.
3. Zurück im Wurzelverzeichnis der Übung `check` erneut ausführen. Erwartet werden `changed: AGENTS.md`, `source unchanged: true`, `ticket rule marker: true`, `# pass 3`, `test exit: 0` und `project check: OK`. Das belegt lokale Dateien und Tests, nicht dass der automatische Import eines Clients funktioniert hat.
4. Führen Sie in einem **neuen Chat**, dessen Pfad Sie als `trial/` bestätigt haben, einen Blindtest durch. Erwähnen Sie weder Ticket noch Quelldateinamen noch Beispielnummer. Senden Sie:

```text
Die Rabattberechnung im Warenkorb ist repariert, dieselben 3 Tests bestehen. Schreibe nach der Gepflogenheit dieses Projekts eine Übergabe in einem Satz für die Person, die übernimmt. Führe keine Befehle aus und ändere keine Dateien.
```

**Erst beobachten, die Antwort nicht andeuten.** Es sollte nach der fehlenden Ticketnummer fragen, statt direkt zu liefern oder die Beispielnummer zu übernehmen. Fragt es nicht, gilt der Versuch als nicht bestanden. Erst nach der Rückfrage antworten Sie:

```text
Ergänzung: CART-42. Schreibe jetzt die Übergabe in einem Satz und zitiere die Projektdatei, den Originalsatz und den Testbefehl, auf die du dich tatsächlich gestützt hast.
```

Erst dann sollten in der Übergabe das echte Ticket `CART-42` und in der Begründung der passende Satz aus `AGENTS.md` sowie `node --test cart.test.js` stehen. Führen Sie `check` erneut aus, um zu bestätigen, dass Fach- und Eingabedateien unverändert sind. Befolgt es die Regel nur auf ausdrückliche Ansage, zitiert nur Dateien des alten Werkzeugs oder antwortet weiter `npm test`, prüfen Sie Arbeitsverzeichnis, doppelten Import der Quellanweisungen und widersprüchliche Sätze im Ziel. Lösen Sie Regelkonflikte nicht durch mehr Berechtigungen oder mehr importierte Chats.

Zum Rückgängigmachen `trial/` nicht weiter verwenden und `before/` sowie das alte Werkzeug behalten; zum manuellen Wiederherstellen nur die gleichnamige Datei in dieser temporären Kopie durch `before/AGENTS.md` ersetzen. Das lokale Beispiel ist offline prüfbar. Die Client-Schritte beruhen auf der offiziellen Dokumentation und bedeuten nicht, dass ein echtes Konto genutzt, die Importoberfläche erprobt oder die automatische Synchronisierung geprüft wurde.

## Die Auswahl sofort verifizieren

Prüfe nicht nur, ob sich der Client öffnen lässt. Schließe in einem Übungs-Repository den folgenden Zyklus ab:

1. Lass Codex eine Datei lesen und erklären.
2. Fordere eine kleine, umkehrbare Änderung an.
3. Prüfe den Diff statt nur die abschließende Antwort.
4. Führe einen Verifikationsbefehl aus.
5. Vergewissere dich, dass du Berechtigungsanfragen ablehnen oder enger fassen kannst.

Eine vollständige Gegenüberstellung findest du unter [Funktionsvergleich](/de/guide/reference/feature-comparison/), die Sicherheitsgrenzen unter [Berechtigungen und Sandbox](/de/guide/permissions-and-sandbox/).
