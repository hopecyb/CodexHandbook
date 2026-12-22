---
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "Die Abnahmefrage wurde mit dem Wortlaut von M04 aus der Übungsbesprechung abgeglichen; beide Optionen sind Punkt für Punkt begründet."
  evidence:
    - label: "Ursprüngliches Protokoll zu den Aufgaben der Besprechung"
      href: /downloads/meeting-actions/starter/notes.md
title: Definition of Done
description: Gemeinsame Fertigstellungs-Checkliste für Teams und Einzelpersonen.
locale: de
source_locale: zh-CN
source_revision: 'd9fec34'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
---

„Definition of Done“ heißt schlicht: Vorab sagen, bis zu welchem Grad etwas als wirklich fertig gilt.

Ohne diesen Schritt passiert oft:

- Sie finden, es fehlt noch etwas
- Codex findet, es sei erledigt
- Beide haben nicht Unrecht — die Standards waren nicht ausgerichtet

<span id="delivery-verdict"></span>

## Würden Sie dieses Ergebnis so abliefern?

Sie wollen dem Team die [Aufgaben aus der Besprechung](/de/cases/workflows/artifact-first-work/#meeting-actions) schicken. Unten stehen der Originalsatz und eine versandfertige Zeile. **Wählen Sie zuerst ein Urteil und klappen Sie dann die Option auf, um die Begründung zu lesen.**

<figure class="workshop-illustration">
  <img src="/illustrations/en/delivery-verdict.webp" srcset="/illustrations/en/delivery-verdict-560.webp 560w, /illustrations/en/delivery-verdict.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Ein noch nicht abgeschickter Umschlag, zwei Auswahlkarten nebeneinander und ein Stift, der das Papier noch nicht berührt." loading="lazy" decoding="async">
  <figcaption>Erst die zu sendende Zeile mit dem Originalwortlaut abgleichen, dann entscheiden.</figcaption>
</figure>

> M04 陈屿：小卡如果要印，可能请林舟问印厂；他今天没来，还没答应。
>
> (Chen Yu: Falls die Kärtchen gedruckt werden, bitten wir vielleicht Lin Zhou, bei der Druckerei nachzufragen; Lin Zhou war heute nicht da und hat noch nicht zugesagt.)

Die Zeile behält die chinesischen Überschriften und Werte: 事项 (Aufgabe) 询问印厂 „Druckerei fragen“, 状态 (Status) 已承诺 „zugesagt“, 负责人 (zuständig) 林舟, 期限 (Frist) 未定 „offen“, 依据 (Beleg).

| 事项 | 状态 | 负责人 | 期限 | 依据 |
| --- | --- | --- | --- | --- |
| 询问印厂 | 已承诺 | 林舟 | 未定 | M04 |

<details name="delivery-choice">
<summary>Abschicken: Die Zeile nennt ja den Beleg</summary>

Noch nicht abschicken. Die Nummer belegt nur, dass der Satz auffindbar ist, nicht dass die Einordnung in der Tabelle stimmt. Chen Yu sagte „vielleicht bitten“, und Lin Zhou war nicht da; steht der Name unter „已承诺“, glaubt das Team womöglich, die Druckerei sei schon kontaktiert.

</details>

<details name="delivery-choice">
<summary>Zurückgeben: Die Zeile ist noch keine Zusage</summary>

Der Originalwortlaut stützt Ihr Urteil. Setzen Sie den Status auf „待确认“ (zu klären), Zuständigkeit und Frist jeweils auf „未定“ und behalten Sie M04; als nächsten Schritt notieren Sie „Falls gedruckt wird, bei Lin Zhou nachfragen, ob eine Übernahme möglich ist“. Den Hinweis muss man nicht löschen, und zusagen darf man nicht für Lin Zhou.

</details>

## Warum dieser Schritt zählt

Viele Nacharbeiten entstehen, weil „fertig“ am Anfang nicht klar war.

Zum Beispiel:

- Reicht geänderter Text, oder muss die Seitenvorschau auch stimmen?
- Reicht ein erfolgreicher Build, oder muss der Button manuell klickbar geprüft werden?
- Reicht die Funktion, oder braucht es noch Erklärdokumentation?

Ohne Vorabklärung reden alle aneinander vorbei.

Persönliche Minimal-Done-Liste:

- [ ] Diff geprüft
- [ ] Abnahmekriterien einzeln abgehakt
- [ ] Tests oder manuelle Überprüfung erledigt
- [ ] Keine Secrets im Repo
- [ ] Offene Follow-ups notiert

Die Teamvariante folgt in späteren Governance-Meilensteinen.

## Häufige Missverständnisse

### 1. Definition of Done muss nicht formal oder komplex sein

In Phase eins reichen schon drei Punkte:

- Was ändern
- Wie abnehmen
- Wann es als unfertig gilt

### 2. Es ist nicht dasselbe wie „Ziel“

Unterscheidung:

- **Ziel**: welches Ergebnis Sie wollen
- **Definition of Done**: wie Sie beweisen, dass das Ergebnis erreicht ist

Beispiel:

- Ziel: Button-Text der Startseite reparieren
- Done: nur Startseite; neuer Button-Text; Seitenvorschau ok

### 3. Muss nicht jedes Mal lang sein

Nein.

Klarheit zählt mehr als Länge.

## Kurzes Template

Auch diese Fassung reicht:

```text
Fertigstellungsstandards:
1. Nur den vereinbarten Umfang ändern
2. Ergebnis entspricht meinen Anforderungen
3. Überprüfungsschritte erledigt; mir sagen, wie ich prüfe
```

„Definition of Done“ macht vor allem klar, bis wohin „fertig“ reicht — damit Ihre und Codex’ Einschätzung nicht auseinanderlaufen.
