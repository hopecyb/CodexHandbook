---
title: "Corriger un Bug : par où commencer"
description: "Choisissez une entrée pour diagnostiquer, reproduire ou préparer la revue avant fusion ; le cas complet est maintenu sur la page de correction avec vérification."
contentType: case
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "Cette page est désormais un point de navigation ; le chemin du cas de référence a été contrôlé. Elle ne duplique pas les fichiers exécutables et ne prétend pas avoir revérifié ce cas."
locale: fr
source_locale: zh-CN
source_revision: '677624e'
translation_status: draft
translated_at: 2026-11-30
---

Cette page est un point d’entrée court. **Le cas complet de référence se trouve dans [Corriger un Bug avec vérification](/fr/cases/use-cases/software-development/fix-a-bug-with-verification/)** : le brief, le code initial, les prompts par étape, les tests rouges puis verts et la récupération après échec y sont maintenus ensemble. Cette page ne répète ni les étapes ni les résultats chiffrés des tests.

## Choisir une entrée selon la situation

| Votre situation actuelle | Étape suivante |
|---|---|
| Vous savez seulement que « le résultat est incorrect », sans reproduction stable | [Diagnostiquer avant de corriger](/fr/cases/workflows/diagnose-before-fixing/) |
| Vous pouvez reproduire le problème et voulez le localiser puis le corriger | [Corriger un Bug avec vérification : le cas complet de référence](/fr/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| Vous connaissez mal les modules concernés | [Comprendre une base de code](/fr/cases/understand-a-codebase/) |
| Les tests échouent de façon intermittente et les résultats sont instables | [Exécuter les tests](/fr/guide/quality/run-tests/) |
| La correction est terminée et vous préparez la fusion | [Examiner une PR](/fr/cases/review-a-pr/) |

Dans le cas complet, conservez les originaux, puis reproduisez l’échec, appliquez une correction minimale et vérifiez le rétablissement dans une même copie de travail. Si vous n’obtenez pas d’abord un test rouge, contrôlez les entrées et les tests : un seul résultat vert ne prouve pas la correction.
