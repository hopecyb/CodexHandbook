---
title: "Sortie structurée"
description: Faire produire à exec des résultats analysables par programme pour les étapes suivantes, les tableaux de bord et les contrôles de validation.
locale: fr
source_locale: zh-CN
source_revision: '68a69d7'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
legacyVerification:
  status: verified
  products: CLI / API
  basis: "Comparaison avec les pages actuelles Non-interactive mode et CLI reference : rôle de `--output-schema`, `-o/--output-last-message` et du flux d'événements JSONL de `--json`."
  checkedAt: '2026-11-19'
---

Beaucoup de premières automatisations supposent que Codex retournera « du texte raisonnable ». OK pour les humains ; maladroit pour les scripts.

La sortie structurée résout un problème direct : Codex retourne les résultats dans un format que vous spécifiez.

Si une tâche non interactive n'émet que du texte libre, les étapes aval peinent à juger pass/fail, nombre d'issues ou sévérité. La sortie structurée rend les résultats plus faciles à consommer pour les machines.

## Ce que cette page couvre

- Quand exiger JSON / tableaux Markdown / champs fixes
- Comment lier un JSON Schema avec `--output-schema`
- Stratégie de repli quand l'analyse échoue

## Idées reçues courantes

### La sortie structurée est pour l'étape suivante

JSON et schéma ne sont pas de la pédanterie d'ingénierie — ils comptent quand les scripts jugent les résultats, les bots postent des commentaires ou les dashboards affichent. Il faut une forme stable, pas deviner à chaque run.

### Format stable ≠ conclusions fiables

La sortie structurée garantit la forme, pas la compréhension correcte.

Elle résout l'interface de sortie — pas la définition de tâche et la vérification.

## Une division simple

- Texte libre : pour les humains
- Sortie structurée : pour les programmes

Si l'étape suivante est `jq`, scripts, dashboards, règles de porte ou bots de commentaire auto, ne comptez pas uniquement sur le langage naturel libre.

## Approche minimale viable

Enregistrez d'abord l'interface de sortie sous forme de JSON Schema versionné, par exemple `schemas/review-output.json` :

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

Laissez la CLI valider le message final et l'écrire dans un fichier, puis faites vérifier les conditions métier par l'étape suivante :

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

Le fichier temporaire et l'artefact officiel sont dans le même répertoire ; le remplacement atomique n'a lieu que si la commande, le schéma et la condition métier réussissent. En cas d'échec, le code de sortie non nul est conservé et un ancien artefact n'est pas pris pour le résultat de cette exécution. Le prompt doit toujours décrire le sens des champs, mais c'est le schéma qui fait foi pour les contraintes de format.

## Distinguer les trois sorties

| Point d'entrée | Ce que vous obtenez | Adapté à |
|---|---|---|
| stdout par défaut | Le message final lisible par un humain | Consultation dans le terminal, pipelines simples |
| `-o` / `--output-last-message` | Seul le message final, écrit dans le fichier indiqué | Artefacts, en association avec `--output-schema` |
| `--json` | Un flux d'événements JSONL sur le déroulement de l'exécution | Consommation de la progression, des appels d'outils et de la télémétrie ; ce n'est pas un unique objet JSON métier |

## Pièges courants

### 1. Se contenter de demander « du JSON » dans le prompt

Le résultat peut contenir des explications ou des champs qui dérivent. Avec la CLI actuelle, utilisez de préférence `--output-schema` ; l'approche par prompt seul ne sert que de solution de compatibilité pour les anciennes versions.

### 2. Un nom de champ aujourd'hui, un autre demain

Dès qu'un script dépend d'un champ, maintenez le schéma comme une interface au lieu de le modifier à la légère.

### 3. Attendre que la sortie structurée règle toute ambiguïté

Elle résout la « stabilité du format ». Si la tâche est mal définie, le JSON ne fera que livrer de façon stable un résultat confus.

## Flux de travail recommandé

```text
Définir le schéma (version v1)
    → prompt référence fichier schéma @schemas/review-output.json
    → run exec
    → jq / validateur personnalisé
    → exit 1 sur échec
```

Pour une sortie volumineuse, demandez un champ contenant le chemin du fichier ; l’Agent écrit dans `artifacts/`, puis la CI téléverse l’artefact.

## Comment décider

Si le consommateur suivant est un programme, préférer la structure.
Si le résultat est principalement pour lecture et discussion humaine, le texte libre convient souvent.

Chaque fois que les résultats alimentent un autre programme, demandez à Codex de retourner les champs convenus systématiquement.

## Comparé au SDK

| | CLI + output schema | SDK |
|---|---|---|
| Coût d'intégration | Faible | Moyen |
| Sécurité de type | Convention + validation | Types SDK |
| Idéal pour | Scripts CI | Services multi-tenant |

Voir [Vue d'ensemble SDK](/fr/guide/developer-platform/sdk-overview/).

## Erreurs courantes

- Contraindre le JSON uniquement par le prompt : le modèle y mêle des explications et l'analyse échoue
- Modifier le schéma sans changer de version : l'ancienne CI l'analyse de travers
- Renvoyer des secrets dans des champs JSON consignés dans les journaux
- Ne pas prévoir de comportement de sortie explicite en cas d'échec de l'analyse

## Liste de contrôle d'acceptation

- [ ] Fichier schéma ou champs documentés existent
- [ ] CI échoue explicitement sur échec de parse
- [ ] Sortie d'exemple dans `fixtures/` pour régression
- [ ] Aligné avec la stratégie [codes de sortie](/fr/guide/developer-platform/non-interactive/exit-codes-and-retries/)

## Sources de référence
- [OpenAI : Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- [OpenAI : CLI reference](https://learn.chatgpt.com/docs/cli/reference)
