---
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: "La vérification porte uniquement sur les écritures ordinaires, les commandes et les approbations dans l’espace de travail de la CLI."
  evidence:
    - label: "Tableau OpenAI des combinaisons de bac à sable et d’approbation"
      href: https://learn.chatgpt.com/docs/agent-approvals-security#common-sandbox-and-approval-combinations
title: Commandes et raccourcis
description: Sous-commandes CLI, actions en session et habitudes clavier — orienté produit ; drapeaux complets dans la référence.
locale: fr
source_locale: zh-CN
source_revision: '6892373'
translation_status: reviewed
translated_at: 2026-08-26
reviewed_at: "2026-11-30"
legacyVerification:
  status: verified
  products: CLI
  basis: Comparaison avec les pages officielles actuelles Developer commands et Non-interactive mode pour vérifier `codex`, `codex exec`, `--cd` / `-C` et les commandes slash en session ; pour les raccourcis, consulter la complétion actuelle et `--help`.
  checkedAt: '2026-08-26'
sidebar:
  order: 50
---

L'efficacité en terminal vient de trois domaines : **comment vous lancez**, **raccourcis en session** et **association avec scripts/éditeurs**. Cette page couvre les habitudes ; les tableaux de drapeaux sont dans [Référence des commandes CLI](/fr/guide/reference/commands/) et [Raccourcis clavier](/fr/guide/reference/keyboard-shortcuts/).

## Ce qui est couvert

- Quand utiliser `codex` vs `codex exec`
- Types d'opérations courantes en session
- Transformer les répétitions en alias ou scripts

## Commencer par distinguer

Beaucoup de nouveaux supposent que « commandes et raccourcis » signifie mémoriser syntaxe et drapeaux.

Plus pratique : distinguer trois modes :

- **Discuter en travaillant**
- **tâche unique jusqu'au bout**
- **Raccourcir les actions répétées**

Cette distinction facilite le choix de la commande.

## Vue d'ensemble des entrées de commande

| Objectif | Entrée | Détails |
|---|---|---|
| Discuter et éditer interactivement | TUI interactif `codex` | [Mode interactif](/fr/guide/cli/interactive-mode/) |
| CI / pipeline en un coup | `codex exec` | [Mode non interactif](/fr/guide/cli/non-interactive-mode/) |
| Changer les valeurs par défaut | Fichiers de config | [Configuration CLI](/fr/guide/cli/configuration/) |

:::note
`codex` et `codex exec` sont actuellement des points d’entrée Stable. Pour les paramètres exacts, consultez `codex --help` et `codex exec --help`.
:::

## Idées reçues courantes

### `codex` et `codex exec` ne sont pas débutant vs pro

Pas « mode simple » vs « mode expert ».

Division pratique :

- `codex` quand vous êtes présent pour orienter
- `codex exec` quand la tâche est définie à l'avance pour une exécution unique

### Plus de raccourcis n'est pas mieux au début

Maîtrisez d'abord :

- Démarrer une session
- Découvrir les commandes `/` dans votre environnement
- Quitter, redémarrer, changer de répertoire

C'est suffisant pour commencer.

## « Raccourcis » en session

Les touches et commandes `/` exactes varient selon la version ; les catégories sont stables :

### Saisie et historique

- Saisie multiligne : combo nouvelle ligne spécifique au produit (souvent `Shift+Enter` ou mode éditeur)
- Rappeler la dernière tâche : historique terminal ou historique en session si disponible

### Commandes slash

Taper `/` au prompt déclenche des flux intégrés (revue, compaction du contexte, etc.). **Ne mémorisez pas une liste figée** — utilisez la complétion `/` dans votre environnement. Taxonomie orientée apprentissage : [référence des commandes slash](/fr/guide/reference/slash-commands/).

### approbations

Avant d’envoyer une tâche, vérifiez le répertoire de travail et les fichiers modifiables. En mode Auto, les écritures ordinaires et les commandes locales dans l’espace de travail peuvent s’exécuter sans confirmation. Si une demande apparaît, vérifiez la commande, sa cible et sa portée. Examinez toujours les modifications réelles après l’exécution. Pour les autres modes et les règles de l’organisation, consultez [Approbations et bac à sable](/fr/guide/cli/approvals-and-sandbox/) et [Tableau OpenAI des combinaisons de bac à sable et d’approbation](https://learn.chatgpt.com/docs/agent-approvals-security#common-sandbox-and-approval-combinations).

## Raccourcis couche shell (recommandés)

Encapsulez « entrer dans le projet + démarrer Codex » pour éviter les erreurs de répertoire :

```bash
# Exemple ~/.zshrc (ajuster selon besoin)
cx() {
  cd "$1" || return 1
  codex
}
```

La revue non interactive peut être un script avec prompt dans `prompts/review.md` pour le contrôle de version.

## Parcours d'apprentissage

1. Démarrer `codex` dans le bon répertoire
2. Apprendre quand `codex exec` convient
3. Encapsuler les actions fréquentes en alias, fonctions ou scripts

Évitez la sur-abstraction avant que l'outil de base paraisse naturel.

## vs IDE / App

| | CLI | Extension IDE |
|---|---|---|
| contexte | `--cd` / `-C`, fichiers lus par les outils | Fichiers ouverts, sélection |
| Idéal pour | Scripts, SSH distant, terminal pur | Éditer en voyant le diff |
| Raccourcis | Touches terminal + `/` | Palette de commandes éditeur |

IDE : [Flux de tâche locale](/fr/guide/ide/local-task-workflow/)

## Erreurs courantes

- Démarrer dans le mauvais répertoire, éditer le projet voisin
- Lancer `/review` in-app comme sous-commande terminal dans un shell externe
- Coller des « prompts magiques » tiers non revus dans la session interactive

Pas besoin de chaque commande et raccourci le premier jour. Clarifiez « discuter en travaillant » vs « exécuter une fois » et le choix de commande se simplifie.

## Liste de contrôle d'acceptation

- [ ] Peut démarrer une session interactive à la racine du dépôt
- [ ] Sait où trouver les commandes `/` pour votre version
- [ ] Peut écrire une tâche `codex exec` minimale en lecture seule (si disponible)

## Références
- Documentation CLI OpenAI Codex
