---
title: Règles Allow et Deny
description: Utiliser la fonction expérimentale prefix_rule pour décider quelles commandes peuvent s'exécuter hors du bac à sable, nécessitent une approbation ou sont interdites.
locale: fr
source_locale: zh-CN
source_revision: '4d26d48'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 10
legacyVerification:
  status: verified
  products: CLI / App
  basis: "Comparaison avec la documentation actuelle des Rules expérimentales : `.rules`, `prefix_rule`, les trois valeurs de decision, les couches de configuration actives et `codex execpolicy check` ; les chemins et le réseau ne sont plus présentés à tort comme des capacités des Rules."
  checkedAt: '2026-11-19'
---
Les **Rules (règles)** constituent la politique, actuellement expérimentale, de sortie des commandes hors du bac à sable. Un fichier `.rules` utilise `prefix_rule` pour décider si une commande qui demande à s'exécuter hors du bac à sable relève de `allow`, `prompt` ou `forbidden`. Ce n'est pas un système allow/deny général pour les chemins, le réseau ou n'importe quel outil.

## Contenu

- Fonctionnement de `allow` / `prompt` / `forbidden`
- Relation avec le bac à sable, les fenêtres d'approbation et `AGENTS.md`
- Exemple de règles d'équipe

## Ce que les règles font réellement

Une règle décide à l'avance, lorsque Codex veut faire sortir une commande du bac à sable actuel, s'il faut l'autoriser directement, demander à chaque fois ou la bloquer.

Leur intérêt est principalement double :

- réduire les confirmations répétées pour des opérations à faible risque qui ont lieu tous les jours ;
- arrêter d'avance les opérations à haut risque qui ne devraient pas se produire automatiquement.

## Types de règles (conceptuels)

| decision | Comportement |
|---|---|
| `allow` | La commande correspondante peut s'exécuter hors du bac à sable, sans nouvelle demande |
| `prompt` | Chaque correspondance demande une approbation |
| `forbidden` | Blocage direct, sans fenêtre d'approbation |

Les règles ne comparent que le préfixe des arguments de la commande. Les droits de lecture et d'écriture sur les chemins relèvent du bac à sable ; le réseau relève du bac à sable, de l'approbation ou de la politique de l'organisation ; MCP et les autres outils ont aussi leurs propres permissions. En consultant la [matrice des permissions](/fr/guide/reference/permission-matrix/), ne fusionnez pas ces couches en un seul mécanisme.

## Couches recommandées

```text
Politique gérée par l'organisation (non contournable)
    ↓
rules de la couche de configuration active + AGENTS.md (rôles différents)
    ↓
rules de la couche utilisateur (par exemple ~/.codex/rules/default.rules)
    ↓
Contraintes du prompt de la tâche unique
```

## Idées reçues courantes

### Les règles ne servent pas seulement à réduire les fenêtres

Beaucoup, en entendant « liste d'autorisation », pensent que le but est d'avoir moins de fenêtres et moins d'interruptions.

Ce n'est qu'une partie ; l'essentiel est de laisser passer les actions à faible risque et d'arrêter les actions à haut risque.

### Les règles ne sont pas le bac à sable

Le bac à sable limite « ce qu'on peut toucher au maximum » ; les Rules décident seulement si une commande correspondante peut en sortir. Les limites sur les chemins et le réseau restent à placer dans le bac à sable, les permissions et la configuration gérée.

Utilisez-les ensemble plutôt que de choisir l'un à la place de l'autre.

### Le socle d'équipe ne peut pas rester sur la machine d'une seule personne

Si seules vos règles locales savent qu'il est « interdit de faire un push » ou de « toucher `.env` », les autres peuvent toujours tomber dans le piège.

Le socle d'équipe doit reposer sur une configuration gérée ou une configuration de projet de confiance, soumise à revue. Le dossier `<repo>/.codex/rules/` du projet n'est chargé que si la couche de configuration de ce projet est approuvée.

## Exemple d'équipe (illustratif, pas à copier tel quel)

**Autoriser :**

- l'installation par le gestionnaire de paquets de dépendances **propres au projet** ;
- l'exécution des scripts de test décrits dans la documentation.

**Refuser :**

- `git push`, `git reset --hard`
- la lecture et l'écriture de `.env*` (sauf tâche explicite)
- les requêtes POST vers l'internet public contenant des éléments du dépôt

Les règles doivent être écrites dans des fichiers que l'équipe peut relire, pas seulement convenues oralement ; la syntaxe réelle figure dans [règles de commandes](/fr/guide/customization/rules/command-rules/).

## Erreurs courantes

- Liste d'autorisation trop large (faire correspondre directement un wrapper shell peut amplifier le risque)
- Seulement des refus et aucune autorisation : les approbations restent trop nombreuses
- Règles en contradiction avec `AGENTS.md`
- Employer les Rules à la place de la configuration des permissions sur les chemins, le réseau ou MCP

## Pour commencer

Au début, inutile de bâtir une politique complète. Ces deux étapes suffisent :

1. énumérer explicitement 3 à 5 commandes exécutées tous les jours et à faible risque ;
2. énumérer explicitement quelques actions à haut risque qui ne doivent jamais s'exécuter automatiquement.

Faites d'abord fonctionner cette limite minimale, puis affinez.

## Limites de sécurité

- Les règles **ne remplacent pas** la revue de code ni la protection de branche
- Les Rules restent expérimentales : après une mise à jour, relancez les tests des règles
- Un prompt malveillant peut pousser l'Agent à tenter de contourner les règles : gardez un bac à sable strict par défaut
- Les changements de règles passent par une PR ; traitez-les comme une modification de la CI

De bonnes règles allow/deny disent clairement à l'avance quelles actions sont raisonnables et lesquelles ne doivent pas se produire.

## Source officielle

- [OpenAI : Rules](https://learn.chatgpt.com/docs/agent-configuration/rules)
