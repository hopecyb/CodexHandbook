---
legacyVerification:
  status: "verified"
  products: "CLI / API"
  basis: "Mit dem aktuellen Non-interactive mode und der CLI reference abgeglichen; verifiziert wurden `--output-schema`, `-o/--output-last-message` und der Zweck des JSONL-Ereignisstroms von `--json`."
  checkedAt: "2026-11-19"
title: Strukturierte Ausgabe
description: Lass exec maschinenlesbare Ergebnisse für nachgelagerte Schritte, Dashboards und Gates erzeugen.
sidebar:
  order: 30
locale: de
source_locale: zh-CN
source_revision: '68a69d7'
translation_status: draft
translated_at: '2026-12-22'
---

Bei einer ersten Automatisierung lassen viele Personen Codex einen plausibel klingenden Text ausgeben. Menschen können ihn lesen, Skripte jedoch nur schwer zuverlässig verarbeiten.

Strukturierte Ausgabe löst ein direktes Problem: Codex gibt das Ergebnis in einem von dir festgelegten Format zurück.

Wenn eine nicht interaktive Aufgabe nur Freitext ausgibt, kann ein nachgelagerter Schritt kaum automatisch erkennen, ob die Prüfung bestanden wurde, wie viele Probleme gefunden wurden und welchen Schweregrad sie haben. Strukturierte Ausgabe macht das Ergebnis für Maschinen anschlussfähig.

## Inhalt dieser Seite

- Wann JSON, Markdown-Tabelle oder feste Felder erforderlich sind
- Wie du mit `--output-schema` ein JSON Schema bindest
- Welche Fallback-Strategie bei einem Parsingfehler greift

## Häufige Missverständnisse

### Strukturierte Ausgabe schafft eine stabile Schnittstelle

JSON und Schema sind keine bloße technische Pedanterie.

Wenn ein Skript Erfolg und Fehlschlag bestimmt, ein Bot Kommentare sendet oder ein Dashboard Ergebnisse darstellt, braucht der nächste Schritt ein stabiles Format, statt bei jedem Lauf die Bedeutung eines anders formulierten Texts zu erraten.

### Ein stabiles Format garantiert keine richtige Schlussfolgerung

Strukturierte Ausgabe stellt nur sicher, dass das Ergebnis die verlangte Form besitzt. Sie garantiert nicht automatisch, dass Codex die Aufgabe korrekt verstanden hat.

Sie löst deshalb das Problem der Ausgabeschnittstelle, ersetzt aber weder eine eindeutige Aufgabe noch die Ergebnisverifikation.

## Direkte Unterscheidung

- Freitext eignet sich für Menschen
- Strukturierte Ausgabe eignet sich für Programme

Wenn das Ergebnis als Nächstes von `jq`, einem Skript, Dashboard, Gate oder Kommentar-Bot verarbeitet wird, solltest du dich nicht ausschließlich auf frei formulierte natürliche Sprache verlassen.

## Kleinste brauchbare Vorgehensweise

Speichere zuerst die Ausgabeschnittstelle als versioniertes JSON Schema, zum Beispiel `schemas/review-output.json`:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "required": ["pass", "findings"],
  "properties": {
    "pass": { "type": "boolean" },
    "findings": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["severity", "file", "message"],
        "properties": {
          "severity": { "enum": ["P0", "P1", "P2"] },
          "file": { "type": "string" },
          "message": { "type": "string" }
        }
      }
    }
  }
}
```

Lass die CLI die letzte Nachricht prüfen und in eine Datei schreiben; nachgelagert werden dann die fachlichen Bedingungen verifiziert:

```bash
mkdir -p artifacts
tmp=$(mktemp artifacts/.review.XXXXXX)
if codex exec --cd . \
    --output-schema schemas/review-output.json \
    --output-last-message "$tmp" \
    "$(cat prompts/structured-review.md)" \
  && jq -e '.pass == true' "$tmp" >/dev/null; then
  mv "$tmp" artifacts/review.json || {
    status=$?
    rm -f "$tmp"
    exit "$status"
  }
else
  status=$?
  rm -f "$tmp"
  exit "$status"
fi
```

Die temporäre Datei liegt im selben Verzeichnis wie das endgültige Artefakt; atomar ersetzt wird nur, wenn Befehl, Schema und fachliche Bedingung alle bestehen. Bei einem Fehlschlag bleibt der Exitcode ungleich null erhalten, und ein altes Artefakt wird nicht als Ergebnis dieses Laufs behandelt. Der Prompt sollte die Bedeutung der Felder weiterhin beschreiben, für die Formatvorgabe ist aber das Schema maßgeblich.

## Drei Arten der Ausgabe unterscheiden

| Einstieg | Was du bekommst | Geeignet für |
|---|---|---|
| Standard-stdout | Die abschließende, für Menschen lesbare Nachricht | Ansicht im Terminal, einfache Pipes |
| `-o` / `--output-last-message` | Nur die letzte Nachricht wird in die angegebene Datei geschrieben | Artefakte, Kombination mit `--output-schema` |
| `--json` | JSONL-Ereignisstrom des Ausführungsverlaufs | Verarbeitung von Fortschritt, Werkzeugaufrufen und Telemetrie; kein einzelnes fachliches JSON-Objekt |

## Häufige Fallstricke

### 1. Nur im Prompt „JSON ausgeben“ verlangen

Das Ergebnis kann Erklärungen enthalten oder bei den Feldern abweichen. Mit der aktuellen CLI solltest du vorrangig `--output-schema` nutzen; eine reine Prompt-Vorgabe ist nur eine Kompatibilitätslösung für alte Versionen.

### 2. Feldnamen unkontrolliert ändern

Sobald ein Skript von einem Feld abhängt, muss das Schema wie eine Schnittstelle gepflegt werden und darf nicht beiläufig geändert werden.

### 3. Strukturierte Ausgabe soll jede unklare Anforderung lösen

Sie stabilisiert das Format. Ist die Aufgabe selbst unklar, wird auch JSON nur ein gleichförmig unklares Ergebnis liefern.

## Empfohlener Workflow

```text
Schema definieren (Version v1)
    → Prompt verweist auf Schemadatei @schemas/review-output.json
    → exec ausführen
    → mit jq / eigenem Validator prüfen
    → bei Fehlschlag exit 1
```

Bei umfangreichen Ausgaben kannst du ein Feld für einen Dateipfad verlangen, den Agent nach `artifacts/` schreiben lassen und das Artefakt in CI hochladen.

## Entscheidungshilfe

Wenn ein nachgelagertes Programm das Ergebnis weiterverarbeitet, sollte es nach Möglichkeit strukturiert sein.
Wenn Menschen das Ergebnis hauptsächlich lesen und diskutieren, ist Freitext häufig natürlicher.

Sobald das Ergebnis an ein weiteres Programm übergeben wird, sollte Codex stabil die vereinbarten Felder liefern.

## Vergleich mit dem SDK

| | CLI + output schema | SDK |
|---|---|---|
| Integrationsaufwand | Niedrig | Mittel |
| Typsicherheit | Konvention und Validierung | SDK-Typen verfügbar |
| Geeignet für | CI-Skripte | Mehrmandantenfähige Dienste |

Siehe [SDK-Überblick](/de/guide/developer-platform/sdk-overview/).

## Häufige Fehler

- JSON nur per Prompt vorgeben; das Modell mischt Erklärungen ein und das Parsing schlägt fehl
- Schemaversion bei einer Änderung nicht erhöhen und dadurch eine Fehlinterpretation in alter CI verursachen
- Zugangsdaten als JSON-Felder in Protokolle zurückgeben
- Kein eindeutiges Exitverhalten für Parsingfehler festlegen

## Abnahmecheckliste

- [ ] Eine Schemadatei oder dokumentierte Felder sind vorhanden
- [ ] CI schlägt bei einem Parsingfehler ausdrücklich fehl
- [ ] Beispielausgaben liegen für Regressionstests unter `fixtures/`
- [ ] Die Strategie entspricht den [Exitcodes](/de/guide/developer-platform/non-interactive/exit-codes-and-retries/)

## Quellen
- [OpenAI: Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- [OpenAI: CLI reference](https://learn.chatgpt.com/docs/cli/reference)
