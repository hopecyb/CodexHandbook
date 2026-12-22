---
title: Approbations et bac à sable
description: Politique d'approbation CLI pour shell, disque et réseau — et comment le bac à sable limite le comportement de l'Agent.
locale: fr
source_locale: zh-CN
source_revision: 'c5fe36a'
translation_status: draft
translated_at: '2026-12-22'
legacyVerification:
  status: verified
  products: CLI
  basis: Le matériel de démarrage CLI du centre d'aide OpenAI distingue encore les modes d'approbation pour lecture/écriture, exécution de commandes et limites bac à sable/réseau ; cette page reste conceptuelle sur le risque interactif vs sans surveillance sans figer les libellés de boutons ou noms de mode comme faits.
  checkedAt: '2026-11-19'
sidebar:
  order: 60
---

Dans la CLI, les Agents peuvent **lire des fichiers, écrire des fichiers, exécuter le shell et éventuellement utiliser le réseau** — les approbations et le bac à sable sont la soupape de sécurité entre vous et l'automatisation. Une mauvaise configuration entraîne des demandes de confirmation constantes en usage interactif — ou un risque de dérapage en CI sans surveillance.

## Ce qui est couvert

- Ce que demandent les prompts d'approbation et comment choisir
- Comment les niveaux de bac à sable affectent fichiers et réseau
- Aligner la politique d'équipe entre CLI et `AGENTS.md`

## Ce que contrôlent approbations et bac à sable

Rappelez-vous :

- **approbation** demande : « Cette étape doit-elle continuer ? »
- **bac à sable** limite : « Même si elle continue, que peut-elle toucher ? »

Ensemble, ils déterminent si la CLI fonctionne de manière prudente ou trop permissive.

Bases conceptuelles : [permissions et approbations](/fr/guide/foundations/permissions-and-approvals/) · [bac à sable et réseau](/fr/guide/foundations/sandbox-and-network/)

## Comprendre la combinaison par défaut actuelle

La combinaison Auto courante est `workspace-write + on-request` : les lectures, les écritures ordinaires et les commandes locales à l'intérieur du workspace peuvent s'exécuter automatiquement ; l'approbation n'est demandée, selon la politique, que pour sortir du workspace, accéder au réseau ou déclencher une autre capacité restreinte. La politique gérée par l'organisation, un projet non approuvé et le mode que vous choisissez explicitement peuvent être plus stricts.

| preset / combinaison | Lectures, écritures et commandes courantes dans le workspace | Actions restreintes : hors du workspace, réseau, etc. |
|---|---|---|
| Auto (souvent `workspace-write + on-request`) | Généralement exécutées automatiquement | Demande d'approbation ou refus selon la politique |
| Read-only | Les actions en lecture seule s'exécutent ; l'écriture est bloquée | Demande de droits plus larges ou refus |
| Full access | Les limites sur les fichiers, les commandes et le réseau sont fortement élargies | On ne s'appuie en général plus sur une approbation étape par étape ; à réserver aux environnements de confiance |
| Configuration gérée par l'organisation | Les réglages de l'administrateur font foi et peuvent être plus stricts que ci-dessus | L'utilisateur ne peut pas contourner le socle imposé par l'organisation |

Les options proposées dans la demande d'approbation et leur durée de validité changent avec la version, les règles et la politique de l'organisation. **N'accordez pas d'autorisation durable à une commande que vous ne comprenez pas ni à un préfixe trop large.** Une action déjà permise dans le bac à sable actuel ne déclenche généralement aucune demande supplémentaire : « aucune fenêtre » ne veut donc pas dire « aucun effet de bord ».

## Niveaux de bac à sable (conceptuels)

| Intention du niveau | Adapté à |
|---|---|
| `read-only` | Examiner du code non fiable, contrôler en lecture seule |
| `workspace-write` | Dépôts de développement quotidien ; écriture limitée au workspace |
| Full access / danger-full-access | Uniquement dans un environnement de confiance, pour une tâche qui l'exige clairement, et conformément à la politique de l'entreprise |

Le bac à sable peut limiter :

- Le périmètre de répertoire inscriptible
- L'accès à d'autres projets sous `$HOME`
- Les capacités sous-processus et réseau

Configuration : [Configuration CLI](/fr/guide/cli/configuration/) · matrice : [matrice des permissions](/fr/guide/reference/permission-matrix/)

## Interactif vs non interactif

| Mode | Comportement d'approbation |
|---|---|
| `codex` interactif | Humain présent ; juger chaque demande |
| `exec` non interactif | Pas d'humain ; resserrer bac à sable + prompt fixe à l'avance |

La CI doit lire : [mode non interactif](/fr/guide/cli/non-interactive-mode/) · [modèles d'approbation humaine](/fr/cases/workflows/human-approval-patterns/)

Principes CI recommandés :

- Chemins lecture seule ou écriture limitée
- Interdire `curl` arbitraire téléversant le contenu du dépôt
- Sortie non nulle en échec ; conserver les logs

## Règles allow/deny

Les Rules, expérimentales, permettent dans les [règles d'autorisation et de refus](/fr/guide/customization/rules/allow-and-deny-patterns/) de décider si une commande sortant du bac à sable relève de allow, prompt ou forbidden. Elles ne gèrent pas l'ensemble des droits sur les chemins, le réseau ou MCP, et ne remplacent pas le bac à sable.

## Erreurs courantes

- « Auto-approuver tout le shell » globalement puis travailler sur des dépôts clients
- Approuver par erreur `sudo`, suppression de dépôt ou changements `~/.ssh`
- CI utilisant la même config assouplie que votre machine de dev
- Supposer que le bac à sable remplace la revue de code — il bloque les erreurs, pas l'injection de prompt malveillante

## Idées reçues courantes

### Beaucoup de prompts ne signifie pas toujours une mauvaise configuration

En apprenant la CLI, plus d'approbations peut être plus sûr — elles vous forcent à lire chaque étape.

Le vrai danger est d'approuver sans lire — pas la fréquence des demandes.

### Assouplir une fois ne rend pas les exécutions futures sûres

Ne transportez pas un profil grand ouvert d'une tâche pratique vers d'autres dépôts et tâches.

Les limites de sécurité doivent suivre le risque de la tâche — pas la commodité de la dernière fois.

## Liste de contrôle d'acceptation

- [ ] Peut expliquer ce que ferait la dernière demande d'approbation
- [ ] Sait où changer le niveau de bac à sable et redémarrer la session
- [ ] La doc d'équipe indique les commandes interdites et ce qui peut passer automatiquement

Commencer conservateur sur les approbations et le bac à sable CLI est généralement plus stable. Élargissez seulement quand vous savez ce que vous ouvrez.

## Références
- [OpenAI : Sandboxing](https://learn.chatgpt.com/docs/sandboxing)
- [OpenAI : Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)
