---
title: Utilisation, durée et choix du modèle
description: Distinguez quota d’abonnement, frais API, attente et reprises manuelles ; choisissez le modèle sur des tâches comparables, sans confondre consommation et qualité.
contentType: guide
audiences: [beginner, creator, developer, team]
level: intermediate
outputs: [csv]
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-09-18"
  summary: Les indications officielles sur l’utilisation, les tarifs API et la facturation du raisonnement ont été vérifiées ; les modèles de relevé et les estimations sont conçus pour l’apprentissage, sans mesure réelle de vitesse, de coût ou d’économies par modèle.
  evidence:
    - label: Utilisation et tarifs officiels de Codex
      href: https://learn.chatgpt.com/docs/pricing
    - label: Tarifs officiels de l’API
      href: https://developers.openai.com/api/docs/pricing
    - label: Documentation des modèles de raisonnement
      href: https://developers.openai.com/api/docs/guides/reasoning
assets:
  - path: /downloads/usage-log/usage-log-1.0.0.zip
    purpose: Deux modèles pour relever coûts et durées d’exécution ainsi que les instantanés de quota, avec leurs sources
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: 'b859055'
translation_status: draft
translated_at: 2026-11-30
---

Commencez par définir ce que vous mesurez : le quota restant du compte, le coût d’un appel API, le temps d’attente ou les reprises manuelles. Ces grandeurs n’ont pas les mêmes unités et ne sont pas interchangeables.

[Télécharger les modèles de relevé](/downloads/usage-log/usage-log-1.0.0.zip) · [Consignes de saisie](/downloads/usage-log/README.md)

## Tenir quatre relevés distincts

| Indicateur | Base du relevé | Erreur d’interprétation courante |
|---|---|---|
| Quota d’abonnement | Fenêtre, pourcentage restant et heure de réinitialisation affichés dans l’interface actuelle | Convertir directement le pourcentage restant en dollars ou en nombre fixe de tâches |
| Frais API | Utilisation réelle de l’appel, modèle et tarif applicable ; rapprochement avec la facture | Remplacer le tarif API par le prix de l’abonnement ou prendre une estimation pour un débit réel |
| Temps d’attente | Début, fin, file d’attente et nouvelles tentatives d’une même tâche | Ne relever que le dernier essai réussi et omettre le temps des échecs |
| Travail humain | Chronométrer séparément revue et reprises | Compter toute l’attente du modèle comme du travail humain économisé |

La documentation tarifaire officielle précise que l’utilisation dépend du modèle, du contexte, du raisonnement, des outils et du cache ; les estimations en nombre de messages ne constituent pas un plafond fixe. Le panneau d’utilisation fait foi pour le quota actuel ; dans une session CLI, consultez `/status`. L’utilisation avec une API key est facturée aux tarifs API. [Documentation officielle](https://learn.chatgpt.com/docs/pricing)

Un instantané de quota peut inclure d’autres tâches et des réinitialisations de fenêtre. Une baisse de 5 % entre deux relevés ne prouve pas que cette tâche consomme systématiquement 5 % ; elle ne permet surtout pas de promettre un nombre d’exécutions restantes.

## Confirmer les règles de facturation avant toute estimation API

Recherchez le tarif correspondant au modèle, à la catégorie entrée/cache/sortie et aux conditions de service, puis calculez à partir de l’utilisation réelle. Comptabilisez séparément les autres postes facturables. Cette page ne maintient pas une seconde grille de prix fixes par modèle. [Tarifs API](https://developers.openai.com/api/docs/pricing)

Les Token de raisonnement sont facturés comme des Token de sortie. Vérifiez si les champs de mesure incluent déjà le raisonnement pour éviter de le compter deux fois. Vérifiez aussi les niveaux de raisonnement effectivement pris en charge par chaque modèle. [Documentation des modèles de raisonnement](https://developers.openai.com/api/docs/guides/reasoning)

Exemple pédagogique : avec 10 000 Token d’entrée, 2 000 de sortie, sans cache ni autres frais, et des tarifs **fictifs** de 2 dollars par million en entrée et de 10 dollars en sortie, l’estimation vaut 0,04 dollar. Ce calcul illustre uniquement la conversion d’unités ; il ne correspond à aucun tarif de modèle ni à une facture réelle.

## Comparer les réglages sur les mêmes tâches

Sélectionnez des tâches dont les critères d’acceptation sont explicites, puis établissez une référence avec les réglages disponibles. Gardez les mêmes entrées, permissions d’outils, instructions de projet et méthodes d’évaluation. Ne changez à chaque essai qu’un facteur principal : modèle ou réglage de raisonnement.

Comparez exactitude, cas limites, preuves et reprises, pas seulement la rapidité de réponse. Si un réglage plus léger ne satisfait pas régulièrement les critères, cherchez d’abord si les échecs viennent de données manquantes, d’un périmètre flou ou d’un raisonnement insuffisant avant de relever le niveau. Un réglage supérieur ne remplace ni la vérification des sources ni les tests.

Il s’agit d’une méthode d’évaluation recommandée par ce manuel, pas d’une conclusion expérimentale donnant un modèle gagnant. Utilisez les [trois jeux de prompts comparatifs](/fr/prompts/comparison-lab/) et les [échantillons d’évaluation de workflow](/fr/guide/quality/workflow-evaluation/) pour consigner vos observations.

## Consigner les conditions d’échantillonnage

Le [tableau des exécutions](/downloads/usage-log/runs.csv) relève le hachage d’entrée, le libellé réel du modèle, le client, le réglage de raisonnement, le mode de facturation, les durées, les nouvelles tentatives, le résultat et les justificatifs de coût. Le [tableau des instantanés de quota](/downloads/usage-log/allowance-snapshots.csv) consigne séparément fenêtres et réinitialisations.

Conservez échecs et interruptions ; relevez séparément revue humaine et reprises. Laissez les champs inconnus vides et expliquez-les, plutôt que d’inscrire 0 comme si aucune ressource n’avait été consommée. Utilisez des alias de compte et excluez clés, identifiants de compte et journaux privés des documents publics.

Les tableaux téléchargeables ne contiennent actuellement aucune mesure réelle. Sans référence humaine comparable, ne calculez pas de pourcentage d’économies ; sans échantillons répétés, ne revendiquez pas un avantage de vitesse stable. Une attente plus courte peut perdre tout intérêt si elle entraîne davantage de reprises.

## Que faire à l’approche d’une limite

Sauvegardez d’abord les livrables actuels, les points ouverts et le point de reprise. Vérifiez si la tâche multiplie les tentatives identiques ou lit des documents sans rapport. Réduisez le périmètre non essentiel selon l’objectif, tout en conservant les contrôles de qualité et de sécurité ; ne supprimez pas de vérification critique pour finir avant l’épuisement du quota.

Pour poursuivre, vérifiez votre quota actuel et le mode de facturation avant de choisir. Cette page ne bascule pas automatiquement vers la facturation API, n’achète pas de quota et ne modifie pas les réglages du compte. En équipe, le [parcours pilote de deux semaines](/fr/guide/learning-paths/team/) aide à documenter les raisons d’adoption et les conditions de retour arrière.

Pour les modèles actuels, les différences entre interfaces et les conseils par tâche : [Choisir un modèle : trouver un point de départ selon la tâche](/fr/guide/reference/model-selection/).

En équipe, poursuivez avec les [garde-fous de coût et d’utilisation](/fr/guide/team-enterprise/cost-and-usage-guardrails/) pour relier les journaux aux budgets de tâche, conditions d’arrêt et décisions hebdomadaires ; les questions de règles se traitent par la revue de [maintenance des instructions partagées](/fr/guide/team-enterprise/shared-instructions-maintenance/).
