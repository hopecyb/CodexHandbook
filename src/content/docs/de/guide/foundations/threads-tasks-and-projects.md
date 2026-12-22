---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Lokale CLI-Hilfe zum Fortsetzen von Sitzungen und offizielle Cloud-Dokumentation geprüft; lokale Dateien, Commits und Remote-Ergebnisse werden getrennt abgenommen."
  checkedAt: '2026-11-30'
title: "Thread, Aufgabe und Projekt"
description: "Klärt die Beziehung zwischen Sitzung, Aufgabe und Projekt-Arbeitsbereich."
locale: de
source_locale: zh-CN
source_revision: '46569b4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
---

Produkte können Wörter leicht unterschiedlich nutzen. In diesem Handbuch gilt einheitlich:

- **Projekt / Arbeitsbereich**: Ordner oder Repo-Wurzel, an die Codex gebunden ist
- **Thread / Sitzung**: Ein durchgängiges Gespräch — Kontext sammelt sich an
- **Aufgabe**: Eine Arbeit mit klarem Ziel (kann mehrere Werkzeugaufrufe umfassen)

Viele vermischen diese Wörter. Typische Folgen:

- Warum erinnert es sich an frühere Aussagen?
- Warum folgt es trotz neuem Thema noch der alten Richtung?
- Warum empfiehlt man im „selben Projekt“ trotzdem einen neuen Thread?

Das Projekt entscheidet, wo es arbeitet; der Thread, welchem Gespräch es folgt; die Aufgabe, was du diesmal willst. Diese drei Schichten zu trennen macht Nutzungsmuster deutlich klarer.

![Illustration: Schnittansicht einer großen Projektbox mit mehreren Aufgabenordnern, die jeweils einige Gesprächsverläufe enthalten](/illustrations/de/threads-tasks-projects.webp)

## Die drei Schichten zuerst trennen

- **Projekt / Arbeitsbereich**: In welches Repo oder welchen Ordner du es bringst
- **Thread / Sitzung**: Das aktuelle durchgängige Chat-Gespräch
- **Aufgabe**: Ein konkretes Ziel innerhalb dieses Gesprächs

Im selben Projekt kann es viele Threads geben.
Im selben Thread können mehrere Aufgaben gelaufen sein.
Probleme entstehen oft hier: Die Aufgabe hat gewechselt, der Thread trägt noch alten Kontext.

<span id="state-after-close"></span>

## Was bleibt, wenn der Chat geschlossen ist?

Angenommen, Sie haben mit Codex eine Veranstaltungsankündigung überarbeitet, das Fenster geschlossen, und am nächsten Tag sagt jemand aus dem Team: „Ich habe nichts bekommen.“ Lassen Sie Codex noch nicht alles wiederholen. **Ein Fenster zu schließen macht nichts Geschriebenes rückgängig, und lokal zu speichern sendet niemandem etwas.** Verfolgen Sie, was Sie gestern wirklich getan haben:

<figure class="state-map">
  <figcaption><strong>Eine Ankündigung, vier Fundorte</strong> · Jeder Pfeil setzt die entsprechende Handlung voraus; das sind keine vier automatisch synchronisierten Kopien.</figcaption>
  <img src="/illustrations/en/state-after-close.webp" srcset="/illustrations/en/state-after-close-560.webp 560w, /illustrations/en/state-after-close.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Auf einem Schreibtisch eine Sprechblase, ein Ordner und gebundene Karten, abseits davon eine hängende Ablage in Wolkenform." loading="lazy" decoding="async">
  <ol>
    <li><strong>In einer Sitzung besprochen</strong><span aria-hidden="true"> → </span>Chatverlauf: Die damalige Anforderung ist auffindbar; ein Text „erledigt“ ist keine Datei.</li>
    <li><strong>In eine Datei geschrieben</strong><span aria-hidden="true"> → </span>Tatsächliches Arbeitsverzeichnis: Ankündigung öffnen, um das Gespeicherte zu prüfen.</li>
    <li><strong>Änderungen ausgewählt und committet</strong><span aria-hidden="true"> → </span>Lokale Git-Historie: Der Commit enthält die ausgewählten Änderungen, nicht zwingend diese Ankündigung.</li>
    <li><strong>Separat an Cloud delegiert</strong><span aria-hidden="true"> → </span>Cloud-Aufgabenseite: Remote-Diff prüfen; das Ansehen aktualisiert das lokale Verzeichnis nicht.</li>
  </ol>
</figure>

| Was suchen Sie nach dem Wiederöffnen? | Zuerst hier nachsehen | Wann gilt es als gefunden? |
|---|---|---|
| Die gestern vereinbarte Frist | Die ursprüngliche Sitzung im ursprünglichen Client; in der CLI lässt sich mit `codex resume` eine gespeicherte Sitzung wählen | Sie finden den Satz. Ein neuer leerer Chat stellt den alten nicht wieder her. |
| Die gestern geänderte Ankündigung | Der Ordner, in dem die Aufgabe lief; bei einem separaten Worktree dort, nicht nur im Hauptverzeichnis | Die echte Datei öffnen und das Datum prüfen. In einem Git-Repository zeigt `git status --short` nicht Committetes; keine Ausgabe heißt nicht, dass die Datei fehlt. |
| Eine Version zum Weitergeben | Liegt `notice.md` im Repository-Wurzelverzeichnis: auf dem Zielbranch `git show HEAD:notice.md` ausführen; bei anderen Dateien den Pfad relativ zur Wurzel verwenden | Text und Datum stimmen. Version mit `git rev-parse --short HEAD` notieren; soll jemand sie vom Remote holen, auch den Commit des Remote-Branches oder PRs prüfen. |
| Im Web gestartete Hintergrundarbeit | Die zugehörige Cloud-Aufgabe: erst Status, dann Protokolle und Diff | „Wartet auf Eingabe“, „abgeschlossen“ und „gemergt“ sind verschiedene Zustände. Für die lokale Nutzung müssen Sie das Ergebnis noch holen oder die Änderungen anwenden. |

**Selbsttest in einer Minute:** Lassen Sie Codex in einem neu angelegten Übungsverzeichnis eine einzige Zeile einer erfundenen Ankündigung schreiben, ohne Commit. Pfad notieren, Chatansicht schließen, Datei im Dateimanager erneut öffnen. Dass Sie die Zeile lesen können, beweist nur das Speichern, nicht Commit oder Push und auch nicht, dass eine Hintergrundaufgabe noch läuft. Ein ungespeicherter Editorpuffer liegt ebenfalls nicht auf der Platte.

Zum Fortsetzen in der CLI zuerst `codex resume --help` prüfen; zum Ausführungsort in der Cloud siehe [die Cloud-Dokumentation von OpenAI](https://learn.chatgpt.com/docs/cloud). Soll jemand anderes morgen übernehmen, nennen Sie **Dateiort, Version und den nächsten ungeprüften Punkt**, nicht „siehe den Chat von gestern“.

## Praxistipps

- Bei Themenwechsel **neuen Thread** — alter Kontext stört sonst
- Lange Aufgaben mit Phasen und Checkpoints: [Prompts für lange Aufgaben](/de/prompts/long-running-tasks/)
- Über Sitzungen hinweg weiterarbeiten: Übergabe-Zusammenfassung in [Übergabe und Fortsetzen](/de/guide/agent-work/handoff-and-resume/)

## Häufige Missverständnisse

### 1. Im selben Repo immer denselben Thread?

Nicht unbedingt.
Unverändertes Repo heißt nicht unveränderte Aufgabe.
Wechselt das Thema, kann der alte Thread Rauschen mitbringen.

### 2. Neuer Thread = allen Kontext verlieren?

Das ist nicht nur schlecht.
Oft brauchst du genau „irrelevanten Kontext loswerden“ und nur das Behalten, was zur aktuellen Aufgabe gehört.

### 3. Aufgabe und Thread sind dasselbe?

Nein.
Der Thread ist ein Behälter; die Aufgabe ist konkrete Arbeit darin.

Das Projekt entscheidet, wo es arbeitet; der Thread, welche Historie es mitträgt; die Aufgabe, was diesmal fertig werden soll.
