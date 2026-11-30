---
legacyVerification:
  status: "verified"
  products: "Offre organisation / fonctions d’équipe (selon le forfait)"
  basis: "Le centre d’aide actuel d’OpenAI et les documentations des Plugins et applications continuent de souligner que le déploiement de Codex/ChatGPT en équipe nécessite des mécanismes de gouvernance : accès par rôle, activation des Plugins, approbation des actions, périmètre des données et responsabilité d’audit. Cette page sert uniquement de navigation pour le chapitre Équipes et entreprises ; elle présente le modèle de gouvernance et l’ordre de lecture, sans dépendre d’un parcours précis dans l’interface d’administration."
  checkedAt: "2026-07-26"
title: Équipes et entreprises
description: Adoption, standards, administration et sécurité pour déployer Codex à grande échelle sans perdre le contrôle.
sidebar:
  order: 70
locale: fr
source_locale: zh-CN
source_revision: '62b8606'
translation_status: draft
translated_at: 2026-11-30
---

Le chapitre **Équipes et entreprises** s’adresse aux responsables d’ingénierie et aux équipes plateforme et sécurité. Il explique comment passer d’un Codex utilisable individuellement à un usage collectif maîtrisé, auditable et analysable a posteriori. À lire avec le [parcours d’apprentissage · Équipe](/fr/guide/learning-paths/team/), ce chapitre privilégie la gouvernance et le déploiement.

Si vous utilisez encore Codex seul ou découvrez ses fonctions de base, vous pouvez remettre ce chapitre à plus tard. Il traite surtout des limites, des processus et des responsabilités à clarifier lorsque plusieurs personnes l’utilisent ensemble.

Voici les principales questions abordées :

- Qui peut l’utiliser ?
- Jusqu’où peut-il agir ?
- Comment retracer un incident ?
- Comment approuver les extensions à haut risque ?

![Une équipe et plusieurs Agents collaborent autour de règles communes, entourés de garde-fous ; une personne signe la validation au bureau de revue](/illustrations/fr/team-guardrails.webp)

## Contenu du chapitre

- [Maintenance des instructions partagées et des Skills](/fr/guide/team-enterprise/shared-instructions-maintenance/) : revue, versions, retrait des éléments obsolètes et bilan trimestriel.
- [Garde-fous de coût et d’utilisation](/fr/guide/team-enterprise/cost-and-usage-guardrails/) : budgets des tâches, conditions d’arrêt et rapports hebdomadaires d’équipe.

- Parcours du pilote en petite équipe au déploiement dans l’organisation
- Sécurité, conformité et risques des extensions (Plugin/MCP)
- Renvois vers les autres chapitres du manuel

## À qui s’adresse ce chapitre ?

| Rôle | Lectures conseillées pour commencer |
|---|---|
| EM / Responsable | [Modèle de menace](/fr/guide/team-enterprise/security/threat-model/) · [Utilisation acceptable](/fr/guide/team-enterprise/governance/acceptable-use/) |
| Ingénierie plateforme | [Règles d’équipe](/fr/guide/customization/rules/team-rules/) · [Hooks](/fr/skills/hooks/hooks-overview/) |
| Sécurité | [Risques des Plugins et de MCP](/fr/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Injection de Prompt](/fr/guide/team-enterprise/security/prompt-injection/) |

## Modèle de gouvernance (concept)

```text
Politiques (gestion par l’organisation, AUP)
    ↓
Standards (AGENTS.md, liste des extensions approuvées)
    ↓
Exécution (règles, bac à sable, Hooks, CI)
    ↓
Observation (audit, indicateurs, retours d’expérience)
```

## Navigation dans le chapitre (premiers pas)

| Thème | Pages |
|---|---|
| Sécurité | [Modèle de menace](/fr/guide/team-enterprise/security/threat-model/) · [Risques des Plugins/MCP](/fr/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Injection de Prompt](/fr/guide/team-enterprise/security/prompt-injection/) |
| Gouvernance | [Politique d’utilisation acceptable](/fr/guide/team-enterprise/governance/acceptable-use/) |

La feuille de route prévoit des rubriques comme adoption, administration et deployment-patterns ; voir [chapter-outline](https://github.com/hopecyb/CodexHandbook/blob/main/docs/planning/chapter-outline.md) (document de planification du dépôt).

## Lien avec la personnalisation

- La couche gérée par l’organisation dans [la priorité d’AGENTS.md](/fr/guide/customization/agents-md/scope-and-precedence/)
- [Stratégie de règles d’équipe](/fr/guide/customization/rules/team-rules/)

## Erreurs fréquentes

- Acheter des licences sans formation ni standards
- Faire de l’assouplissement d’un bac à sable individuel la valeur par défaut de l’organisation
- Approuver tous les Plugins communautaires sans tenir de liste

## Liste de vérification

- [ ] Une AUP écrite, ou une politique équivalente, existe.
- [ ] Les extensions à haut risque suivent un processus d’approbation.
- [ ] Les contacts en cas d’incident sont identifiés (sécurité/plateforme).

## Malentendus fréquents

### 1. J’utilise Codex seul : dois-je déjà lire ce chapitre ?

Une lecture approfondie n’est pas forcément nécessaire tout de suite.  
Sachez toutefois que, lorsque Codex passe du statut d’outil individuel à celui de système d’équipe, les questions à traiter ne se limitent plus à la rédaction des Prompts.

### 2. Pourquoi autant parler d’audit, de gouvernance et de politiques ?

Dans une équipe, le risque majeur est que les limites deviennent de plus en plus floues lorsque de nombreuses personnes utilisent l’outil ensemble sur la durée.

### 3. Par quoi commencer pour simplement comprendre les concepts ?

Vous pouvez commencer par :

- [Risques des Plugins et de MCP](/fr/guide/team-enterprise/security/plugin-and-mcp-risk/)
- [Politique d’utilisation acceptable](/fr/guide/team-enterprise/governance/acceptable-use/)

Si votre priorité est la prise en main individuelle, remettez ce chapitre à plus tard ; revenez-y au moment de déployer Codex en équipe, de gérer les permissions ou de maîtriser les risques.
