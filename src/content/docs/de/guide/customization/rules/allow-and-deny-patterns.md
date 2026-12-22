---
title: Erlauben und Ablehnen
description: "Mit dem experimentellen prefix_rule steuern, welche Befehle außerhalb der Sandbox laufen dürfen, eine Freigabe brauchen oder verboten sind."
locale: de
source_locale: zh-CN
source_revision: '4d26d48'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 10
legacyVerification:
  status: verified
  products: "CLI / App"
  basis: Mit der aktuellen Dokumentation zu den experimentellen Rules abgeglichen; verifiziert wurden `.rules`, `prefix_rule`, die drei Entscheidungen, aktive Konfigurationsebenen und `codex execpolicy check`; Pfade und Netzwerk werden nicht mehr fälschlich als Rules-Fähigkeiten beschrieben.
  checkedAt: '2026-11-19'
---

**Rules (Regeln)** sind die derzeit experimentelle Richtlinie dafür, wie Befehle die Sandbox verlassen. In `.rules`-Dateien legt `prefix_rule` fest, ob ein Befehl bei der Ausführung außerhalb der Sandbox auf `allow`, `prompt` oder `forbidden` fällt. Es ist kein allgemeines Allow/Deny-System für Pfade, Netzwerk oder beliebige Werkzeuge.

## Inhalt

- Wie `allow` / `prompt` / `forbidden` funktionieren
- Verhältnis zu Sandbox, Freigabedialogen und `AGENTS.md`
- Beispiel für Teamregeln

## Was Regeln eigentlich tun

Regeln kann man so verstehen: Wenn Codex einen Befehl aus der aktuellen Sandbox hinaus ausführen will, wird vorab entschieden, ob er direkt erlaubt, jedes Mal erfragt oder blockiert wird.

Ihr Nutzen liegt vor allem in zwei Dingen:

- weniger Rückfragen bei Niedrigrisiko-Aktionen, die ohnehin jeden Tag vorkommen
- Hochrisiko-Aktionen, die nicht automatisch passieren sollen, vorab aufhalten

## Regeltypen (Konzept)

| decision | Verhalten |
|---|---|
| `allow` | Passende Befehle dürfen ohne Nachfrage außerhalb der Sandbox laufen |
| `prompt` | Bei jedem Treffer wird eine Freigabe angefragt |
| `forbidden` | Wird direkt blockiert, ohne Freigabedialog |

Regeln prüfen nur das Präfix der Befehlsargumente. Lese- und Schreibbereiche von Pfaden steuert die Sandbox, das Netzwerk steuern Sandbox, Freigaben oder Organisationsrichtlinien, und MCP sowie andere Werkzeuge haben eigene Berechtigungen. Vermische diese Ebenen beim Abgleich mit der [Berechtigungsmatrix](/de/guide/reference/permission-matrix/) nicht zu einem einzigen Mechanismus.

## Empfohlene Schichtung

```text
Von der Organisation verwaltete Richtlinie (nicht überschreibbar)
    ↓
rules der aktiven Konfigurationsebene + AGENTS.md (unterschiedliche Aufgaben)
    ↓
rules auf Benutzerebene (z. B. ~/.codex/rules/default.rules)
    ↓
Vorgaben im Prompt der einzelnen Aufgabe
```

## Häufige Missverständnisse

### Regeln sind nicht nur dafür da, Dialoge zu sparen

Wer zum ersten Mal von einer Allowlist hört, denkt oft, sie solle vor allem Dialoge und Unterbrechungen verringern.

Weniger Dialoge sind nur ein Teil. Wichtiger ist, Niedrigrisiko-Aktionen durchzulassen und Hochrisiko-Aktionen aufzuhalten.

### Regeln sind keine Sandbox

Die Sandbox begrenzt, wie weit etwas höchstens reichen darf; Rules entscheiden nur, ob ein passender Befehl die Sandbox verlassen darf. Pfad- und Netzwerkgrenzen gehören weiterhin in Sandbox, permissions und managed config.

Am besten nutzt du beides zusammen, statt eines durch das andere zu ersetzen.

### Die Untergrenze des Teams darf nicht nur auf einem Rechner liegen

Wissen nur deine lokalen Regeln, dass „push verboten“ und „`.env` tabu“ ist, können andere trotzdem hineintreten.

Die Untergrenze des Teams gehört in verwaltete Konfiguration oder in die Konfiguration eines vertrauenswürdigen Projekts und wird dort reviewt. `<repo>/.codex/rules/` im Projekt wird nur geladen, wenn die Konfigurationsebene dieses Projekts als vertrauenswürdig gilt.

## Teambeispiel (schematisch, nicht zum direkten Kopieren)

**Erlauben:**

- Paketmanager installiert Abhängigkeiten **innerhalb des Projekts**
- Dokumentierte Testskripte ausführen

**Ablehnen:**

- `git push`, `git reset --hard`
- Lesen/Schreiben von `.env*` (außer bei ausdrücklicher Aufgabe)
- POST-Anfragen ins öffentliche Netz, die Repository-Inhalte enthalten

Regeln sollten in Dateien stehen, die das Team reviewen kann, nicht nur mündlich vereinbart sein; die echte Syntax findest du unter [Befehlsregeln](/de/guide/customization/rules/command-rules/).

## Häufige Fehler

- Zu weite Allowlist (ein Shell-Wrapper direkt als Treffer kann das Risiko vergrößern)
- Nur Deny, kein Allow: weiterhin zu viele Freigaben
- Regeln widersprechen `AGENTS.md`
- Rules als Ersatz für Berechtigungen zu Pfaden, Netzwerk oder MCP verwenden

## Einstiegsempfehlung

Wenn du Regeln erstmals ordnest, brauchst du nicht sofort eine vollständige Richtlinie. Diese zwei Schritte reichen:

1. 3 bis 5 täglich laufende Befehle mit geringem Risiko klar auflisten
2. Einige Hochrisiko-Aktionen klar auflisten, die auf keinen Fall automatisch ausgeführt werden sollen

Erst die kleinste Grenze zum Laufen bringen, dann nach und nach verfeinern.

## Sicherheitsgrenzen

- Regeln **ersetzen** Code-Review und Branch-Schutz **nicht**
- Rules sind weiterhin eine experimentelle Funktion; führe die Regeltests nach Upgrades erneut aus
- Ein bösartiger Prompt kann den Agent zum Versuch verleiten, Regeln zu umgehen: Halte die Sandbox standardmäßig streng
- Regeländerungen per PR, behandelt wie Änderungen an der CI

Gute Allow-/Deny-Regeln legen vorab fest, welche Aktionen angemessen sind und welche nicht passieren sollten.

## Offizielle Quelle

- [OpenAI: Rules](https://learn.chatgpt.com/docs/agent-configuration/rules)
