---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Die aktuelle Codex-Laufzeit nutzt weiterhin `SKILL.md` als Kern und erlaubt bei Bedarf Skripte und Referenzen; diese Seite fokussiert Verzeichnisrollen und bindet keine volatilen Produkteinstiege."
  checkedAt: "2026-11-19"
title: Skill-Aufbau
description: Aufgaben und Beispiele zu SKILL.md, references/, assets/, scripts/ und agents/openai.yaml.
locale: de
source_locale: zh-CN
source_revision: 'ffaf96d'
translation_status: draft
translated_at: '2026-12-22'
---

Beim ersten Blick auf ein Skill-Verzeichnis kennt man die Ordner oft, weiß aber nicht, warum sie so liegen.

Diese Seite zeigt, wie du Hauptablauf, lange Erklärungen, Vorlagen und Skripte trennst — statt alles in eine Datei zu stopfen.

Das erleichtert Lesen, Ändern und Wiederverwenden und verhindert Chaos.


![Illustration: ein wie ein Schichtenschrank geöffneter Ordner mit der Hauptanweisungskarte oben und Schubladen für Referenzen, Vorlagen und Skripte; der Assistent lädt nur die benötigte Ebene](/illustrations/de/skills-anatomy.webp)

## Verzeichnisstruktur

```text
my-skill/
├── SKILL.md          # Pflicht
├── scripts/          # Optional: deterministische Schritte
├── references/       # Optional: lange Referenzdokumente
├── assets/           # Optional: Vorlagen, Bilder und Ausgaberessourcen
└── agents/
    └── openai.yaml   # Optional: UI-Metadaten, MCP-Abhängigkeiten und Aufrufrichtlinie
```

## Was jede Ebene tut

- `SKILL.md`: Hauptanleitung — was es ist, wann nutzen, welche Schritte
- `references/`: Sammlung längerer Referenzmaterialien — nicht alles Hintergrundwissen in die Hauptdatei
- `assets/`: Vorlagen, Bilder und Ausgaberessourcen; nur lesen oder kopieren, wenn die Aufgabe sie braucht
- `scripts/`: deterministische Schritte als Skript, nicht nur natürliche Sprache
- `agents/openai.yaml`: optionale Produktmetadaten; kann die UI-Darstellung, MCP-Abhängigkeiten und die Richtlinie für impliziten Aufruf deklarieren

Am Anfang reicht oft nur `SKILL.md`.  
Bei echter Komplexität `references/`, `assets/`, `scripts/` nachziehen; `agents/openai.yaml` kommt erst hinzu, wenn Produktmetadaten nötig sind.

## Bei Bedarf laden statt alles auf einmal

Ein gut wartbarer Skill hat gewöhnlich drei Ebenen:

| Ebene | Inhalt | Wann verwendet |
|---|---|---|
| Metadaten | Name, Beschreibung, Auslösesituationen | Hilft Codex zu entscheiden, ob der Skill passt |
| Hauptanleitung | Pflichtschritte, Verbote, Fertigstellungskriterien | Wird beim Auslösen zuerst gelesen |
| Anhänge | assets, Referenzen, Skripte, Beispiele | Nur öffnen oder ausführen, wenn die Aufgabe sie braucht |

So bleibt die Beschreibung zum Auslösen im Alltag kurz; Details werden erst bei der Ausführung geladen. Je mehr Skills es gibt, desto wichtiger ist diese Trennung.

## Minimales SKILL.md-Beispiel

```md
---
name: pr-review
description: "Prüft den Diff des aktuellen Branchs gegenüber main, markiert Risiken und Testlücken. Nutzen, wenn der Nutzer Review, PR-Prüfung oder Checks vor dem Merge verlangt."
---

## Schritte
1. Diff gegenüber main holen
2. Nach Dateien klassifizieren: Logikfehler, Sicherheit, Performance, Tests
3. Gestufte Liste ausgeben: Blocker / Empfehlung / Nit
4. Nicht automatisch pushen oder mergen
```

## Häufige Irrtümer

### 1. Alle Verzeichnisse von Anfang an anlegen

Viele gute Skills starten nur mit `SKILL.md` und wachsen mit der Wiederverwendung.

### 2. `references/` nur „mehr Inhalt“

Es geht nicht um Menge, sondern darum, lange Erklärungen erst bei Bedarf zu laden.

### 3. `scripts/` möglichst vermeiden

Wenn ein Schritt stabil, deterministisch und wiederholbar sein soll, ist ein Skript oft zuverlässiger als reine Prosa.

## Rollen der Verzeichnisse

| Verzeichnis | Zweck |
|---|---|
| `SKILL.md` | Hauptablauf, Auslösebedingungen, Verbote |
| `references/` | Lange Docs, Normen, API-Hinweise |
| `assets/` | Ausgabevorlagen, Bilder und zu kopierende Ressourcen |
| `scripts/` | Deterministische Befehle und Checks |
| `agents/openai.yaml` | UI-Metadaten, Abhängigkeiten und Aufrufrichtlinie; offizielles Schema verwenden |

## Wann Verzeichnisse aufteilen

1. Ist der Hauptablauf schon zu lang zum ersten Lesen?
2. Gibt es große Materialblöcke, die nicht jedes Mal nötig sind?
3. Wiederholt sich ein festes Ausgabeformat?
4. Ist ein Schritt stabil genug für Automatisierung per Skript?

Bei ein bis zwei „Ja“ kannst du aufteilen.

## Von Vorlage zu Skill

Viele Teams beginnen nicht mit dem Entwurf eines Skills, sondern mit einem Prompt, den sie immer wieder kopieren. Er kann schrittweise reifen:

| Phase | Form | Aufwerten, wenn |
|---|---|---|
| Einmal-Prompt | Aktueller Chat | Nur einmal nötig |
| Vorlage | Prompt-Sammlung oder Teamdokument | Ähnliche Aufgaben wiederkehren, aber Schritte noch variieren |
| Einzeldatei-Skill | Ein `SKILL.md` | Ablauf stabil und Auslöser klar |
| Vollständiges Skill-Verzeichnis | `SKILL.md` + `assets/` + `references/` + `scripts/`, bei Bedarf `agents/openai.yaml` | Ausgabeformat, Langreferenzen und deterministische Checks stabil sind |

Nicht jede Vorlage muss Skill werden. Sinnvoll ist es bei wiederholter Nutzung, klaren Erfolgskriterien und Teamkonsens.

## Häufige wiederverwendbare Skill-Komponenten

| Komponente | Geeignet für |
|---|---|
| Hauptanweisung | Auslöser, Schritte, Verbote, Done-Kriterien |
| Vorlagen | PR-Review-Ausgabe, Dokumentstruktur, Risikobericht |
| Referenzen | Codestandards, Glossar, Fachregeln, API-Notizen |
| Skripte | Komplexitätsanalyse, Linkprüfung, Coverage, Formatprüfung |

Ein guter Skill ist nicht nur ein längerer Prompt, sondern zerlegt wiederholbare Arbeit in lesbare, testbare und wartbare Teile.

Beginne mit `SKILL.md` und lagere bei wachsender Komplexität Materialien, Vorlagen und Skripte schrittweise aus.

Übung: [Ersten Skill erstellen](/de/skills/create-your-first-skill/).

:::note[Eigene Verzeichnisse im Team]
Nutzt ein bestehendes Repository `templates/`, kann das als Teamkonvention bleiben. Stelle es aber nicht als offizielle Standardebene von Codex dar; bei Weitergabe nach außen kommen die Dateien vorrangig nach `assets/`, und `SKILL.md` erklärt die Pfade.
:::

## Offizielle Quelle

- [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills)
