---
title: Garde-fous de coût et d’utilisation
description: Distinguez l’utilisation incluse dans l’abonnement de la facturation API et évitez les relances sans limite grâce aux budgets des tâches, aux conditions d’arrêt et aux rapports hebdomadaires d’équipe.
contentType: guide
audiences: [team]
level: intermediate
outputs: [markdown, csv]
sidebar:
  order: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Les sources officielles de facturation ont été vérifiées ; les décisions budgétaires, les agrégations et les branches d’erreur des journaux synthétiques ont été exécutées. Aucun compte ni aucune facture réels n’ont été consultés et aucun modèle n’a été exécuté. Les conditions d’arrêt sont une conception d’équipe, pas des plafonds stricts de la plateforme.
  environment: Darwin / arm64, Python 3.12.11, bibliothèque standard.
  evidence:
    - label: Exécution réelle des éléments synthétiques et limites de vérification
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
    - label: Documentation officielle sur l’utilisation de Codex
      href: https://learn.chatgpt.com/docs/pricing
    - label: Facturation distincte de ChatGPT et de l’API
      href: https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform
    - label: Tarifs officiels de l’API
      href: https://developers.openai.com/api/docs/pricing
locale: fr
source_locale: zh-CN
source_revision: '98caa29'
translation_status: draft
translated_at: 2026-11-30
---

Limiter les pertes en équipe ne consiste pas à demander « un peu moins cher », mais à préciser avant de commencer : au bout de combien de temps sans validation faut-il s’arrêter, combien de reprises sont autorisées et qui peut approuver une relance ? À la fin de cette page, vous saurez définir le budget d’une tâche et utiliser un rapport hebdomadaire incluant les échecs pour décider de poursuivre, de réduire le périmètre ou de suspendre le travail.

Pour le suivi individuel et la comparaison des modèles, consultez [Utilisation, durée et choix du modèle](/fr/guide/quality/usage-time-and-model-choice/) ; reprenez le [modèle de journal d’utilisation](/downloads/usage-log/README.md). Le calendrier du pilote figure dans le [parcours d’équipe sur deux semaines](/fr/guide/learning-paths/team/). Cette page complète uniquement la prise de décision collective, sans reproduire de classement des modèles ni de grille tarifaire.

![Des plateaux de tâches avancent sur un rail ; une barrière près d’un sablier se ferme lorsque le budget est atteint, et les éléments inachevés restent dans une boîte de sauvegarde](/illustrations/fr/c-task-budget-stop.webp)

## Identifier d’abord où sont comptabilisés les dépenses et l’utilisation

Les informations produit ci-dessous ont été vérifiées le **2026-11-30**. Les prix, les quotas, les permissions du compte et les points d’accès disponibles peuvent changer : référez-vous à la page du compte.

| Mode d’accès | À vérifier | Déductions à éviter |
|---|---|---|
| Utilisation de Codex incluse dans l’abonnement | Fenêtre d’utilisation, solde et heure de réinitialisation du compte actuel | Promettre un nombre fixe de tâches à partir du nombre de messages, ou convertir directement le pourcentage restant en montant API |
| Crédits supplémentaires ou facturation de l’espace de travail | Règles applicables au forfait actuel et enregistrements vérifiés | Assimiler toute consommation de Codex à un même quota d’abonnement |
| Accès par API key | Organisation API, modèle et fonctionnalités réellement utilisés, détail d’utilisation et factures | Remplacer les tarifs API par le prix de l’abonnement, ou présenter une estimation comme un débit réel |
| Mode d’accès inconnu | Confirmation par une personne autorisée à consulter le compte | Remplacer une case vide par zéro, ou changer soi-même de mode d’accès pour continuer |

La documentation officielle demande de consulter le tableau de bord d’utilisation pour vérifier les limites actuelles et les heures de réinitialisation ; l’utilisation par API key est facturée aux tarifs API. Cet article ne donne ni quota fixe ni conseil d’achat. [Documentation sur l’utilisation de Codex](https://learn.chatgpt.com/docs/pricing)

ChatGPT et la plateforme API utilisent des systèmes de facturation séparés ; les crédits associés à une organisation API ne correspondent pas non plus au solde de crédits dans ChatGPT. Les frais API dépendent du modèle, des Tokens utilisés et des postes applicables, tels que les outils ou le stockage. Vérifiez les tarifs et factures actuels sans supposer que l’abonnement couvre les dépenses API. [Documentation officielle sur la facturation](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform), [Tarifs API](https://developers.openai.com/api/docs/pricing)

Ne demandez pas aux exécutants de partager leur compte ou leurs identifiants. Le rapport hebdomadaire utilise des alias de comptes et des références à des preuves expurgées ; les personnes autorisées vérifient les enregistrements originaux. Si les informations affichées sont incomplètes, écrivez « référez-vous à la page du compte ».

## Budget minimal : vérifier les conditions avant toute relance

Inscrivez le budget dans le brief de la tâche. Il s’agit d’un accord d’équipe : l’écrire dans un Prompt ne le transforme pas en plafond strict automatiquement appliqué par la plateforme. Lors d’une longue exécution, l’exécutant doit aussi vérifier la progression et le responsable confirmer l’arrêt effectif.

```text
Objectif : livrer un résultat vérifiable ; les critères d’acceptation ne diminuent pas si le budget manque.
Périmètre autorisé : <entrées, fichiers modifiables, actions permises>.
Budget : attente cumulée du modèle <secondes> ; reprises manuelles cumulées <minutes> ; au plus <nombre> relances après l’exécution initiale.
Après chaque tour, enregistrer les résultats, les causes d’échec, la durée réelle et le budget restant.
Dès qu’un budget est atteint ou que le mode de facturation est inconnu, arrêter toute exécution supplémentaire et livrer les résultats actuels avec le point de reprise.
Terminer dès l’acceptation ; toute poursuite exige que le responsable confirme la raison, le nouveau périmètre et le budget. Ne rien acheter et ne pas changer de facturation de sa propre initiative.
```

Consignez séparément l’attente, la revue humaine et les reprises. Si la date limite de livraison compte aussi, fixez en plus un délai écoulé entre le début et la livraison. L’attente peut chevaucher le travail humain : les additionner ne donne pas la durée totale du travail. De même, additionner les durées de tâches parallèles ne donne pas le temps réellement écoulé.

## Exemple complet : trois tâches sans relances illimitées parce que « c’est presque fini »

Les éléments sont communs avec la [maintenance des règles partagées](/fr/guide/team-enterprise/shared-instructions-maintenance/) dans `examples/complete-workflows/team/shared-instructions/`. Lisez `brief.md`, `starter/budgets.json` et `starter/runs.csv`, puis utilisez `prompts/03-budget-review.md` pour produire votre propre rapport hebdomadaire. Toutes les lignes d’exécution ont été synthétisées manuellement ; ce ne sont pas des mesures de durée de Codex.

Le budget synthétique prévoit une attente cumulée de **900 secondes**, **10 minutes** de reprises et au plus **1 relance** après l’exécution initiale. Ces nombres sont des paramètres d’exercice, pas des prix, des quotas ni des recommandations universelles. Arrêtez dès que le plafond de temps ou de reprises est atteint ; une fois le nombre de relances épuisé, ne commencez pas de nouveau tour.

| Tâche | Observation | Décision |
|---|---|---|
| T01 | Deux tours en échec, 900 secondes d’attente cumulée, 1 relance déjà effectuée | Arrêter les exécutions supplémentaires ; rechercher d’abord la cause de l’échec, sans lancer de troisième tour |
| T02 | Un tour accepté, 240 secondes d’attente, aucune reprise | Terminer après acceptation, sans continuer à peaufiner au seul motif qu’il reste du budget |
| T03 | Un tour suspendu, mode de facturation unknown | Arrêter les exécutions supplémentaires ; le responsable confirme d’abord le mode d’accès, sans comptabiliser un coût nul |

Les quatre enregistrements totalisent 1 320 secondes d’attente, 8 minutes de revue humaine et 9 minutes de reprises. Les éléments ne contiennent ni captures du compte, ni factures API, ni référence de travail manuel : ils ne permettent donc aucune conclusion sur les montants, les quotas restants, les économies ou l’efficacité des modèles.

Exécutez dans le dossier des éléments :

```sh
python3 validation/check.py
# PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# Affiche aussi SELF-TEST: PASS (15 cases)
```

Le script vérifie l’agrégation des journaux fixes, les décisions d’arrêt et les branches de valeurs inconnues ou invalides. Il ne surveille pas les tâches en cours et n’interrompt pas Codex de lui-même. `solution/weekly-report.md` est un texte de référence dont les explications restent à vérifier manuellement. Si vous modifiez vos budgets, adaptez aussi la validation et les résultats attendus ; la réussite sur un échantillon fixe ne prouve pas la justesse de n’importe quelle règle d’entreprise.

## Les conditions d’arrêt doivent préciser qui prend le relais

| Condition | Ce que l’exécutant conserve | Ce que le responsable confirme avant la reprise |
|---|---|---|
| Budget de temps ou de reprises atteint, ou nombre de relances épuisé | Version des entrées, livrables actuels, sorties d’échec et cumuls | Le manque d’informations, le périmètre ou la méthode expliquent-ils l’échec ? Faut-il réduire la tâche ou la confier à une personne ? |
| Même erreur répétée sans nouvelle preuve | Reproduction minimale et différences avant/après | Corriger d’abord le blocage, sans renvoyer simplement le Prompt original à l’identique |
| Mode de facturation, quota ou preuves de coût incertains | Journaux expurgés et points inconnus | Une personne autorisée confirme les informations du compte, puis le budget est approuvé de nouveau |
| Anomalie de permissions, de périmètre des données ou d’actions externes | Tâches actives, files d’attente et effets déjà produits | Suivre les [dispositions de repli en cas d’anomalie](/fr/guide/learning-paths/team/) existantes, sans assouplir les règles pour gagner du temps |

Après avoir arrêté les nouvelles demandes, vérifiez aussi si des processus existants, des tâches Cloud ou des files d’attente continuent de s’exécuter. Sauvegarder les résultats n’annule pas les effets externes déjà produits ; cet exercice synthétique n’apporte aucune preuve d’arrêt de processus réels ni de plafonnement des dépenses.

## Lire les journaux : les échecs avant les totaux

Conservez la structure existante de `usage-log/runs.csv`, avec une ligne par exécution. Regroupez les exécutions d’une même tâche par `task_id` et reliez les relances avec `retry_of` ; ne transformez pas chaque échec en nouvelle tâche indépendante réussie. Le fichier `starter/runs.csv` de l’exercice est un tableau réduit pour faciliter la pratique, pas un remplacement du modèle complet.

Pour le bilan hebdomadaire, filtrez d’abord les échecs, les interruptions, les relances et les modes d’accès inconnus. Évaluez ensuite leur comparabilité selon la version des entrées, la difficulté, l’étiquette du modèle et la version des règles. Examinez séparément les montants API par devise et conditions de facturation ; ne mélangez pas valeurs vérifiées, estimées et inconnues en un seul total. Les captures d’utilisation de l’abonnement doivent tenir compte des réinitialisations de fenêtre et des tâches parallèles ; l’écart entre deux captures ne peut pas être attribué directement à une seule tâche.

**Mauvais exemple :** « Trois réussites cette semaine, le quota a un peu baissé, le coût est faible ; relançons les échecs jusqu’à réussir. » Cela omet les échecs dans le décompte, les preuves de facturation et les limites d’arrêt.

**Reformulation :** « Cette semaine : trois tâches, quatre tours d’exécution, dont un accepté, deux en échec et un suspendu. T01 s’est arrêtée au plafond, le mode d’accès de T03 reste à vérifier ; sans preuve de coût, aucun montant n’est annoncé. La semaine prochaine, seules les reproductions des échecs seront complétées, sans élargir les permissions ni le périmètre des échantillons. »

## Modèle de rapport hebdomadaire et décision de reprise

```markdown
# Rapport hebdomadaire d’utilisation · <dates de début et de fin, fuseau horaire>
- Responsable, périmètre des tâches et versions des entrées/règles :
- Nombre de tâches / exécutions / relances / acceptations / échecs / interruptions :
- Critères d’acceptation et échantillons non comparables :
- Secondes d’attente / minutes de revue humaine / minutes de reprises :
- Fenêtre d’abonnement, réinitialisation, tâches parallèles et preuves par captures :
- Montants API vérifiés et devises / hypothèses d’estimation / inconnues :
- Conditions d’arrêt atteintes, livrables actuels, confirmation d’arrêt des tâches actives :
- Catégories de causes, points en suspens et point de reprise :
- Poursuite/réduction/suspension la semaine prochaine, ajustement unique, responsable et date du bilan :
- Éléments non testés et absence de référence de travail manuel :
```

Reprendre ne signifie pas augmenter le budget : le responsable doit d’abord lire les preuves d’échec, choisir de compléter les informations, de corriger les règles, de diviser la tâche ou de la faire terminer manuellement, puis définir le nouveau budget, la personne chargée de la revue et le point d’arrêt. Si les instructions partagées sont en cause, soumettez la modification à la revue selon le [processus de maintenance des instructions partagées](/fr/guide/team-enterprise/shared-instructions-maintenance/), au lieu d’empiler une exception temporaire à chaque tâche.
