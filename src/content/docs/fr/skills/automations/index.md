---
legacyVerification:
  status: "verified"
  products: "ChatGPT Web / application mobile / application de bureau ; CLI et IDE servent seulement à préparer et tester, sans interface de gestion"
  checkedAt: "2026-11-19"
title: Automations et Scheduled tasks
description: Exécuter dans ChatGPT une tâche déjà vérifiée, selon un horaire ou des événements d’applications prises en charge.
locale: fr
source_locale: zh-CN
source_revision: 'f31f352'
translation_status: draft
translated_at: '2026-12-22'
---

Les Automations peuvent s’exécuter selon un horaire, ou être déclenchées, sur les comptes éligibles, par des événements d’applications prises en charge. Elles conviennent aux rapports périodiques, aux suivis continus et à des flux d’événements délimités ; elles ne valent toujours pas un webhook quelconque ni une automatisation CI générale.

![Illustration : un convoyeur en boucle sous une grande horloge et un calendrier — une tâche validée s'exécute à l'heure et produit un rapport, qu'un relecteur humain approuve et peut mettre en pause à tout moment](/illustrations/fr/automations-schedule.webp)

## Vérifier d’abord si ce mécanisme convient

| Adapté | Peu adapté |
|---|---|
| Sources d’entrée stables et sortie vérifiable | Problème à redéfinir à chaque exécution |
| Déclenchement par heure ou intervalle, ou événements d’une App prise en charge | Webhook personnalisé quelconque, événements de dépôt non pris en charge |
| Contrôles en lecture seule, résumés et brouillons | Fusion non supervisée sur la branche principale ou suppressions en masse |
| Condition claire pour « aucun changement » et pour l’arrêt | Nouvelles tentatives sans limite après un échec |

## Points d’entrée actuels pour la gestion

- Créez et gérez les tâches depuis les points d’entrée actuellement disponibles dans ChatGPT Web, sur mobile ou dans l’application de bureau ; le point d’entrée exact dépend du compte, de l’abonnement et du déploiement.
- Codex CLI et l’extension IDE n’ont pas d’interface de gestion des Scheduled tasks ; ils sont utiles pour tester d’abord un prompt, un Skill ou un script.
- L’application de bureau peut faire travailler une tâche dans un projet local ou un worktree isolé, à condition que la machine soit allumée, que l’application fonctionne et que le projet soit encore sur le disque.
- Une tâche planifiée sur le Web peut utiliser un contexte téléversé, des outils connectés, des Skills et des Plugins, mais n’accède pas directement à un dossier local de l’ordinateur.

## Trois limites de déclenchement

| Type | Exemple | Point d’entrée adapté |
|---|---|---|
| Déclenchement horaire | Produire un rapport chaque lundi | Scheduled task |
| Événement d’une App prise en charge | GitHub : PR review, comment, commit update, merge ; événements pris en charge de Gmail/Slack, etc. | Automation / Team Task, selon le menu actuel du connecteur |
| Événement quelconque de dépôt ou de système | Webhook personnalisé, pipeline sur n’importe quel push | CI, GitHub Actions, webhook ou SDK |

## Dans cette section

- [Guide complet des tâches planifiées](/fr/skills/automations/scheduled-tasks/) : choisir le mode d’exécution, rédiger un prompt durable, définir permissions et critères d’acceptation.

## Sources officielles

- [OpenAI : Scheduled tasks](https://learn.chatgpt.com/docs/automations)
- [OpenAI : What’s new](https://learn.chatgpt.com/docs/whats-new)
