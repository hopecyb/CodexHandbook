---
caseCategory: office
directoryOrder: 70
title: Transformer des données mensuelles en un graphique et une conclusion en une phrase
description: Cette page traite des graphiques et conclusions trompeurs, même lorsque les calculs sont exacts.
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 35
outputs: [markdown, csv, svg]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: L’implémentation de référence utilisant la bibliothèque standard, la validation indépendante et les cas d’échec conçus pour l’exercice ont été exécutés ; aucun essai auprès des lecteurs, seconde revue humaine ou contrôle visuel dans un navigateur n’a été effectué.
  environment: Darwin arm64 / Python 3.12.11 ; bibliothèque standard hors ligne, sans dépendance à un client Codex particulier.
  evidence:
    - label: Résumé d’exécution de cette page et compte rendu dans les ressources
      href: /cases/turn-data-into-charts/#verification
assets:
  - path: /downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip
    purpose: Données mensuelles fictives, graphiques de référence, script de vérification indépendant et cas d’échec
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: '5fac425'
translation_status: draft
translated_at: 2026-11-30
---

Cette page traite des graphiques et conclusions trompeurs, même lorsque les calculs sont exacts. Vous apprendrez à transformer six mois de données fictives en un graphique et une conclusion vérifiable en une phrase, sans confondre nombre de vues et nombre de personnes, ni transformer des variations corrélées en causes.

Il faut pouvoir fournir les ressources locales à Codex ; la lecture et les contrôles manuels ne nécessitent pas de programmer, mais les scripts de référence du paquet exigent Python 3.10+. La durée indiquée est une estimation éditoriale, sans chronométrage auprès des lecteurs.

![Six barres partent de la même ligne de base à zéro ; une loupe compare la hauteur de chaque barre aux données d’origine](/illustrations/fr/b-chart-zero-baseline.webp)

## Voir d’abord le résultat minimal

L’entrée couvre six mois calendaires complets avec respectivement 1 200, 1 500, 1 350, 1 800, 1 650 et 2 100 vues. La conclusion minimale est :

> Le nombre total de vues en juin 2026 est de 2 100, soit 900 de plus qu’en janvier (+75 %), sans hausse continue d’un mois sur l’autre pendant la période.

Il ne s’agit ni du cumul des six mois, ni des performances par contenu. Le dictionnaire précise que les vues du mois peuvent provenir de contenus publiés auparavant : diviser les vues totales par le nombre de contenus publiés ce mois-là ne permet donc pas d’évaluer leur qualité individuelle.

## Ressources et livrables

Répertoire des ressources dans le dépôt : `examples/complete-workflows/creator/turn-data-into-charts/`. Ouvrez ce répertoire et lisez `README.md` et `brief.md`. Les ressources sont publiées sous CC0 1.0 et toutes les données sont fictives ; [Télécharger le paquet complet de l’exercice v1.0.0 (ZIP)](/downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip), ou consultez uniquement le [README](/downloads/turn-data-into-charts/README.md).

| Répertoire ou fichier | Usage |
|---|---|
| `input/monthly.csv`, `input/data-dictionary.md` | Tableau source de six mois, conventions de mesure et contraintes du graphique |
| `prompts/01-inspect.md` à `03-verify.md` | Trois étapes : lecture des ressources, production et contrôle indépendant |
| `solution/` | Générateur utilisant la bibliothèque standard, graphique de référence, données CSV et page de rapport |
| `validation/` | Contrôle indépendant, tests d’échec, hachages des entrées, liste de contrôle manuelle et compte rendu d’exécution |

Les livrables finaux sont `my-output/chart.svg`, `chart-data.csv` et `report.md`. Le SVG est un graphique vectoriel consultable hors ligne dans un navigateur ; cet exemple n’installe aucune bibliothèque graphique et n’accède pas au réseau. Les mois et les valeurs du graphique sont générés avec précision pour l’exercice : ce n’est pas une illustration conceptuelle.

## 1. Choisir le graphique, puis fixer les axes

Un diagramme en barres permet de comparer les totaux mensuels d’une seule série ; une courbe peut aussi exprimer la tendance temporelle. Cet exercice utilise des barres pour faciliter leur contrôle individuel. Les mois ne sont pas des parts d’un tout : n’utilisez pas de camembert. Les nombres de publications et de vues n’ont pas la même unité : ne les placez pas sur un même axe vertical et n’exagérez pas leur corrélation avec un double axe.

L’axe vertical va de 0 à 2 400 vues, par pas de 600 ; l’axe horizontal suit l’ordre de janvier à juin. Chaque barre porte sa valeur d’origine et le titre précise la période et la mesure. Cette limite supérieure convient à l’échantillon actuel ; avec d’autres données, vérifiez à nouveau que le graphique tient dans la zone de dessin.

Confiez la tâche minimale à Codex :

```text
Lis brief.md, input/monthly.csv et input/data-dictionary.md, sans consulter solution.
Commence par lister les mois, les unités, les contrôles des valeurs manquantes et des doublons ; explique le choix d’un diagramme en barres.
Écris chart.svg, chart-data.csv et report.md dans un nouveau dossier my-output/.
L’axe vertical part de 0, avec une limite de 2400 et un pas de 600 ; indique la valeur d’origine de chaque barre.
Rédige une seule phrase de conclusion étayée par les données, avec sa source et sa méthode de mesure, sans expliquer les causes de la croissance.
Ne modifie pas input, solution ni validation ; signale d’abord tout conflit.
```

Le processus complet utilise les trois prompts de `prompts/`. Faites d’abord confirmer la lecture des six lignes, puis produire le graphique ; ne fournissez pas d’abord une conclusion en demandant ensuite d’en chercher la « preuve ».

## 2. Vérifier indépendamment le graphique, le tableau et la conclusion

Dans le répertoire des ressources, exécutez :

```sh
python3 validation/check.py --output my-output
```

Le vérificateur n’importe pas les fonctions de génération : il lit indépendamment le tableau source, vérifie le CSV, analyse la hauteur et la ligne de base des barres du SVG, puis contrôle les chiffres essentiels de la conclusion. Il vise le format fixe de cet exercice, pas l’examen de n’importe quel SVG.

Refaites les calculs manuellement : 2 100 − 1 200 = 900 ; 900 ÷ 1 200 = 75 %. Mars compte 150 vues de moins que février, et mai 150 de moins qu’avril : la « hausse continue » est donc fausse. Les vues ne correspondent pas à un nombre de personnes dédupliqué, et les données n’expliquent pas les causes des variations.

## 3. Exemple d’erreur et reformulation

**Contre-exemple conçu pour l’exercice, pas un dialogue de modèle** : « Fais commencer les barres à 600 pour rendre la croissance plus visible ; conclus à une hausse continue chaque mois qui prouve l’amélioration de la qualité des contenus. »

Reformulez : « Rétablis la ligne de base à 0 et conserve tous les mois ; compare seulement le premier et le dernier mois, en précisant les baisses intermédiaires et sans expliquer leurs causes. » Le test négatif réduit la hauteur des barres d’une longueur équivalant à 600 vues sur une copie temporaire et confirme le rejet par le vérificateur. Voir `validation/failure.md`.

## 4. Reprise après échec et liste de livraison

| Symptôme | Action de reprise |
|---|---|
| Entrée introuvable | Revenir au répertoire des ressources et vérifier les fichiers, sans laisser le modèle inventer les six mois de données |
| Caractères chinois illisibles ou graphique tronqué | Ouvrir le SVG dans un navigateur et vérifier les polices locales et la position des libellés ; corriger uniquement la copie générée |
| Valeurs identiques mais graphique trompeur | Vérifier ensemble la ligne de base à zéro, les hauteurs, les graduations et les libellés, puis régénérer le graphique |
| Validation en échec | Corriger my-output d’après les erreurs, sans modifier le tableau source ni le vérificateur |

- [ ] Les six mois sont présents et le CSV du graphique correspond au tableau source point par point.
- [ ] Les barres partent de zéro, l’unité est le nombre de vues et le graphique est lisible dans un navigateur.
- [ ] La conclusion précise la période de référence sans affirmer une croissance continue, un nombre de personnes dédupliqué ni une cause.
- [ ] Le compte rendu d’exécution et la revue humaine sont conservés séparément ; les hachages des entrées restent inchangés.

Pour recommencer, conservez l’ancien `my-output/` comme point de comparaison et générez dans un nouveau répertoire, sans écraser le tableau source. Poursuivez avec le [cas du rapport hebdomadaire des ventes](/fr/cases/analyze-a-spreadsheet/) pour comprendre le nettoyage et l’agrégation ; cette page se concentre sur la représentation graphique et ne répète pas le nettoyage des transactions.

<a id="verification"></a>

## Compte rendu d’exécution et périmètre

Le 2026-11-30, l’auteur a exécuté sous Darwin arm64 / Python 3.12.11 l’implémentation de référence, `python3 validation/check.py` et `python3 validation/test_failures.py`, tous avec le code de sortie 0. Sortie du contrôle indépendant :

```text
CHECK PASS: 6 bars; zero baseline; 900 / 1200 = 75%
```

Dans les cas d’échec, les sous-commandes de validation ou d’exécution ont renvoyé le code 1 attendu ; le script de test a confirmé ces refus et s’est terminé avec le code 0. Les commandes complètes, les sorties littérales et les codes figurent dans `validation/record.md` des ressources. Les SHA-256 des entrées figurent dans `validation/input-manifest.json`.

Aucune compilation du site, tâche dans un client réel ou mesure de durée auprès des lecteurs n’a été effectuée ; le rendu visuel des graphiques, les jugements en langue naturelle et les illustrations restent à valider manuellement. La réussite des scripts ne couvre que les ressources fixes et la structure convenue de cet exercice.
