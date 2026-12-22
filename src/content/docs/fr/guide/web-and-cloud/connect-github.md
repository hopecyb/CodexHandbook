---
title: Connecter GitHub
description: Configurez l'accès de Codex Cloud à GitHub avec le périmètre de dépôts le plus restreint possible.
locale: fr
source_locale: zh-CN
source_revision: '2655bfd'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 10
legacyVerification:
  status: verified
  products: Cloud, GitHub
  checkedAt: '2026-11-19'
---

Codex Cloud se connecte à GitHub ou à GitLab (Beta) avant de créer un environnement pour un dépôt. Le périmètre de l'autorisation GitHub détermine les dépôts visibles. Un clone local et les modifications non poussées restent hors de ce périmètre.

## Établir la connexion

1. Ouvrez Codex Cloud et connectez-vous avec un compte ChatGPT.
2. Connectez GitHub lorsque le produit vous le demande.
3. Dans l'autorisation GitHub, sélectionnez l'organisation et **uniquement les dépôts requis**.
4. Revenez dans Codex, sélectionnez le dépôt et créez un environnement Cloud.
5. Vérifiez le checkout, la branche et le diff avec une tâche en lecture seule ou une petite modification.
6. Pour utiliser la révision de PR, activez Code review pour le dépôt dans les paramètres Codex.

N'autorisez que les dépôts nécessaires au travail. Pour un dépôt d'équipe, vérifiez que l'organisation permet l'intégration, que votre compte possède les droits requis et que la protection des branches reste active.

## Avant et après la connexion

- [ ] La cible n'est pas un fork involontaire portant le même nom.
- [ ] La branche par défaut et le point de départ de la tâche sont connus.
- [ ] Pour un lancement direct depuis le web ou un dépôt distant, les modifications locales nécessaires ont été poussées ; pour un handoff depuis l'IDE, les modifications locales du code source autorisées à être envoyées ont été examinées.
- [ ] Les écritures directes et non révisées sur la branche principale sont bloquées.
- [ ] L'environnement ne contient aucun identifiant de production sans restriction.
- [ ] La première tâche ne modifie qu'un fichier à faible risque.

## Deux flux de travail GitHub

### Laisser Cloud implémenter une tâche

Sélectionnez l'environnement du dépôt et la branche de départ dans Codex Cloud, puis décrivez l'objectif. Examinez le diff avant de créer une PR.

### Demander à Codex de réviser une PR

Après avoir activé Code review, ajoutez ce commentaire à la PR :

```text
@codex review
```

Codex publie une revue GitHub standard. La révision automatique doit être activée séparément dans les paramètres Codex. Les équipes peuvent ajouter leurs règles propres au dépôt sous `## Code Review Rules` dans `AGENTS.md`.

## Diagnostiquer les erreurs d'autorisation

- Dépôt absent : examinez le périmètre de dépôts GitHub autorisé.
- Un dépôt d'organisation renvoie 403 : examinez la politique de l'organisation, le SSO et l'installation de l'intégration.
- La révision automatique ne peut pas être activée : vérifiez les droits GitHub requis pour pousser ou administrer le dépôt.
- Une tâche web ou sur dépôt distant ne voit pas un commit qui n'existe que sur votre machine : poussez-le d'abord sur une branche explicite ; le handoff depuis l'IDE est un autre chemin, qui peut emporter les modifications locales du code source présentes dans le contexte actuel.

N'accordez pas l'accès à tous les dépôts privés pour résoudre un seul code 403. Identifiez d'abord la cible exacte et l'autorisation manquante.

## Sources officielles

- [Démarrage rapide de Codex Cloud](https://learn.chatgpt.com/docs/cloud)
- [Révision de pull request GitHub](https://learn.chatgpt.com/docs/third-party/github)
- [Prompting : handoff depuis l'IDE](https://learn.chatgpt.com/docs/prompting)
