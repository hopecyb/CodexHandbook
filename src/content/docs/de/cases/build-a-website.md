---
caseCategory: creation
directoryOrder: 40
title: 'Website erstellen: Von Veranstaltungsunterlagen zur aufrufbaren Seite'
description: Lade Anforderungen, Startseite und Referenz herunter und übe responsives Layout, Tastaturbedienung und eine reproduzierbare Reparatur eines Button-Links.
contentType: case
audiences: [creator, developer]
level: beginner
outputs: [html, markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Ursprüngliche Referenzseite: Python 3.12.11 / Darwin arm64, integrierter Browser von Codex, Desktop und schmale Ansicht; Tastaturübung: Playwright 1.62.1 / Chromium 153.0.8010.12, 1280 × 720."
  summary: "Referenzseite und Linkfehler wurden im September geprüft; die im November ergänzte Tastaturübung wurde vor und nach der Korrektur mit derselben Tastenfolge gemessen. Das belegt weder Browserkompatibilität noch Barrierefreiheit noch den Erfolg von Lesern."
  evidence:
    - label: "Prüfung im Browser und tatsächliche optische Korrekturen"
      href: /downloads/reading-event/validation/browser-review.md
    - label: "Protokoll zu Linkfehler und Reparatur"
      href: /downloads/reading-event/validation/recovery.json
    - label: "Protokoll Taste für Taste zum Tastaturfehler und zur Korrektur"
      href: /downloads/keyboard-event/validation/record.md
assets:
  - path: /downloads/reading-event/reading-event-1.0.0.zip
    purpose: "Feste Anforderungen, fiktive Fakten, Start-HTML, Referenzseite, Fehlerbeispiel, Abnahmevorlage und Prüfskripte"
    license: CC0-1.0
    version: 1.0.0
  - path: /downloads/keyboard-event/keyboard-event-1.0.0.zip
    purpose: "Seite mit Tastaturfehler, korrigierte Seite, Abnahmebogen und Fokusverlauf zur selben fiktiven Veranstaltung"
    license: CC0-1.0
    version: 1.0.0
locale: de
source_locale: zh-CN
translation_status: draft
translated_at: '2026-12-22'
source_revision: '9931f4a'
---

Erstelle aus Veranstaltungsunterlagen eine einseitige Website, die sich im Browser öffnen lässt. Abzugeben sind eine lokale statische Seite und ein Abnahmeprotokoll. Veranstaltung und Ort sind erfunden; die Anmeldung ist noch ungeklärt.

[Gesamtes Übungspaket herunterladen](/downloads/reading-event/reading-event-1.0.0.zip) · [Referenzlösung öffnen](/downloads/reading-event/solution/index.html) · [Materialbeschreibung lesen](/downloads/reading-event/README.md)

## Ziel und Vorbereitung

Die Seite enthält Vorstellung, Zeit, Ort, Teilnehmerzahl, Kosten, Vorbereitung und offene Informationen. Der Hauptbutton führt nur zu den Teilnahmehinweisen auf derselben Seite und darf keine mögliche Anmeldung vortäuschen.

Kopiere nach dem Entpacken `starter` in einen neuen Ordner `work` und lasse das Modell nur `work/index.html` bearbeiten. Verwende `facts.md`, `brief.md` und `prompt.md` im Paketstamm ausschließlich lesend. Sieh dir `solution` erst nach Abschluss an. Das HTML lässt sich ohne Frontend-Abhängigkeiten direkt im Browser öffnen.

Für einen lokalen Server kannst du den optionalen Python-Befehl im README verwenden. Ist der Port belegt, wähle einen freien Port; beende keinen unbekannten Dienst.

## Aufgabe stellen

```text
Erstelle anhand von facts.md und brief.md in der aktuellen index.html eine
Einzelseite für ein Lesetreffen. Ändere nur index.html und verwende HTML mit
inline CSS. Keine neuen Abhängigkeiten, Netzwerkzugriffe, Veröffentlichung oder
Versendung. Die Anmeldung bleibt ungeklärt; der Hauptbutton springt nur zu den
Teilnahmehinweisen auf dieser Seite. Prüfe danach Desktop, eine schmale Ansicht
mit 375 px, den Tastaturfokus und interne Links. Nenne die tatsächlich
geprüften Ergebnisse und offene Punkte; gib ungetestete Punkte nicht als
bestanden aus.
```

Die [Layoutskizze](/downloads/reading-event/wireframe.md) erklärt die Lesereihenfolge mit zwei Spalten am Desktop und einer auf dem Handy. Farben und Dekoration dürfen abweichen; Fakten, offene Punkte und Abnahmekriterien bleiben verbindlich.

## Ergebnis prüfen

| Prüfung | Abnahmekriterium |
|---|---|
| Fakten | 17.10.2026, 14:00–15:30 Uhr, erfundener Leseraum, 18 Personen, kostenlos und freiwillig ein Buch mitbringen stimmen mit den Unterlagen überein |
| Offenes | Anmeldung bleibt ungeklärt; kein erfundener QR-Code, keine Telefonnummer und kein Link |
| Mobil | Bei 375 px lesbar, ohne horizontales Überlaufen |
| Bedienung | Tab erreicht den Hauptbutton mit sichtbarem Fokus; Enter oder Klick führt zu den Teilnahmehinweisen |
| Umfang | Nur `work/index.html` geändert; keine neue Abhängigkeit, kein Formular zur Datenerhebung und keine externe Veröffentlichung |

Kopiere die [Abnahmevorlage](/downloads/reading-event/review-template.md) außerhalb des Arbeitsordners und trage deine eigenen Ergebnisse ein. Die Referenzseite stammt vom Autor; dessen Protokoll ersetzt nicht die Abnahme des hier erzeugten Modellergebnisses.

## Defekten Button reproduzieren und reparieren

In `fixtures/broken.html` verweist der Button fälschlich auf `#signup`; der tatsächliche Abschnitt heißt `#participation`. Die Seite wirkt vollständig, aber der Button führt nicht zum Ziel.

Optional ausführen:

```sh
python3 validation/reproduce.py
```

Das Reproduktionsskript prüft die fehlerhafte Seite in einem temporären Ordner, endet mit Code 1 und meldet `missing-fragment`. Danach ersetzt es nur das `href`, prüft erneut und endet mit Code 0. Die ursprüngliche Fixture bleibt unverändert. Das [gespeicherte Protokoll](/downloads/reading-event/validation/recovery.json) enthält beide Ergebnisse.

Entferne nicht den Button und ignoriere die Prüfung nicht als „Reparatur“. Ändere nur den Ziellink und prüfe ihn anschließend durch Klicken. Das Linkskript bewertet weder Gestaltung noch Fakten oder Tastaturbedienung; prüfe diese separat.

<span id="keyboard-event"></span>

## Die Veranstaltungsseite ohne Maus abnehmen

Diesmal stimmt die Linkadresse, aber erreicht sie auch jemand, der nur die Tastatur nutzt? [Übungspaket zur Tastaturabnahme herunterladen](/downloads/keyboard-event/keyboard-event-1.0.0.zip). Es verwendet dieselbe fiktive Vortragsrunde mit einem anderen Fehler; die Seite aus dem vorigen Abschnitt müssen Sie nicht ändern, und es gibt keine echte Anmeldung. Die Materialien sind in vereinfachtem Chinesisch.

<figure class="workshop-illustration">
  <img src="/illustrations/en/keyboard-event.webp" srcset="/illustrations/en/keyboard-event-560.webp 560w, /illustrations/en/keyboard-event.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Die Tab-Taste einer Tastatur ist mit einer Veranstaltungsseite verbunden, ein Fokusrahmen umschließt einen Link." loading="lazy" decoding="async">
  <figcaption>Vor der nächsten Taste auf den Fokusrahmen achten. Die Abbildung ist kein echter Screenshot; maßgeblich ist die Übungsseite.</figcaption>
</figure>

**Seien Sie zuerst Besucher.** Kopieren Sie `starter/` nach `work/` und speichern Sie den [Abnahmebogen](/downloads/keyboard-event/review.md) separat. Öffnen Sie `work/index.html` in einem neuen Tab eines Desktop-Browsers mit einer Adresse ohne `#`-Fragment. Verwenden Sie durchgehend keine Maus; achten Sie auf den Fokusrahmen, der zeigt, wo die nächste Taste wirkt.

| Nacheinander drücken | Was sollte im Normalfall zu sehen sein? |
|---|---|
| `Tab` → `Tab` | Zuerst erscheint „跳到主要内容“ (zum Hauptinhalt); beim zweiten Mal liegt der Rahmen auf „查看参与说明“ (Teilnahmehinweise ansehen). |
| `Shift+Tab` → `Tab` | Zurück zum Sprunglink und wieder vor zum Hauptlink, ohne Auslassen und ohne Falle. |
| `Enter` | Der Fokus springt in den Abschnitt „参与说明“, die Adresse endet auf `#participation`; dort steht weiter, dass die Anmeldung noch nicht festgelegt ist. |
| `Tab` → `Enter` | Der Rahmen geht auf „回到活动标题“ (zurück zum Titel); nach Auslösen ist der Fokus wieder beim Titel und die Adresse endet auf `#event-title`. |

Auf der fehlerhaften Seite **überspringt das zweite Tab den Hauptlink** und landet weiter unten auf „回到活动标题“. Notieren Sie die erste abweichende Taste und den tatsächlichen Landepunkt und geben Sie das an Codex. Nur „der Button ist kaputt“ könnte dazu führen, dass eine längst richtige Adresse repariert wird.

```text
Korrigiere nur work/index.html: Zweimal Tab vom Seitenanfang überspringt „查看参与说明“ und landet auf „回到活动标题“.
Behalte die href-Werte, die Veranstaltungsdaten und den Fokusrahmen; füge kein Anmeldeformular hinzu, gehe nicht ins Netz und sende nichts.
Finde das Attribut, das den Hauptlink aus der Tab-Reihenfolge nimmt. Liste danach die erneut zu testenden Tasten auf und lasse nicht wirklich geprüfte Ergebnisse leer.
```

**Nach der Korrektur noch einmal von vorn.** Die [Referenzkorrektur](/downloads/keyboard-event/solution/index.html) entfernt nur `tabindex="-1"` vom Hauptlink, sodass der Link mit `href` wieder in der normalen Tab-Reihenfolge liegt. Kein Suchen und Ersetzen über die ganze Seite: Der Zielabschnitt behält das Attribut, um bei seiteninternen Sprüngen den Fokus aufzunehmen, ohne einen zusätzlichen Tab-Stopp zu belegen. Öffnen Sie einen weiteren Tab, drücken Sie die sieben Tasten der Tabelle erneut und schreiben Sie beide Ergebnisse nebeneinander.

Das [Messprotokoll](/downloads/keyboard-event/validation/record.md) zeigt Fokus und Adresse jedes Schritts vor und nach der Korrektur im selben Chromium. Geht Ihr erstes Tab in die Browserleiste, prüfen Sie, ob die Seite den Fokus hat und der Browser Links per Tab ansteuert, und notieren Sie den Unterschied. Dieser eine Pfad ist keine Barrierefreiheitsprüfung mit Screenreader, in allen Browsern oder für eine ganze Website.

## Tatsächliche visuelle Korrektur und Prüfgrenzen

Bei der ersten Mobilprüfung des Autors ragte dekorativer Buchtext aus der Karte. Er passte Schriftgröße und Innenabstand für schmale Ansichten an und prüfte erneut. Beobachtungen für Desktop und Mobilgerät, Tastaturfokus, Hauptbutton und Fakten F1–F7 stehen in der [Browserprüfung](/downloads/reading-event/validation/browser-review.md).

Nicht geprüft wurden alle Browser, ein echtes Smartphone, vollständige Screenreader-Bedienung oder die erfolgreiche Durchführung durch unabhängige Lesende. Die Website wurde nicht veröffentlicht und eine Erfolgsquote des Modells nicht gemessen. Vor einer Veröffentlichung sind Hosting-Ziel, öffentliche Inhalte und Berechtigung zur Bereitstellung gesondert zu klären.

Weiter: [Änderungen prüfen](/de/guide/quality/review-diffs/) · [Übung zur Fehlerbehebung](/de/guide/reference/troubleshooting/failure-recovery-lab/)
