---
caseCategory: office
directoryOrder: 120
contentType: case
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Cette page est un exercice d'introduction à faible risque du manuel : modification limitée à un seul fichier, interdiction du réseau, lecture du diff et vérification point par point selon les critères d'acceptation ; les chapitres préalables (installation, projet d'exercice, vérification) ont été recoupés, le contenu ne dépend pas de détails de version produit."
  checkedAt: "2026-07-26"
title: Première tâche
description: Réalisez une petite modification avec un prompt clair et apprenez à vérifier le résultat.
locale: fr
source_locale: zh-CN
source_revision: '5d823cf'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
---


L'exemple ci-dessous suppose l'**application de bureau** par défaut ; le CLI et l'IDE acceptent le même prompt.

## Métadonnées

| Champ | Contenu |
|---|---|
| Public visé | Débutants |
| Client | Application de bureau (recommandé) |
| Durée estimée | 15–20 minutes |

## 1. Objectif et contexte

**Objectif :** Effectuer une modification de fichier sûre dans un projet d'exercice.

**Critères de succès :** Seul le fichier indiqué est modifié, le résultat correspond à la description d'acceptation, et vous comprenez le diff.

## 2. Préparation

- Client installé et connecté
- Ouvrez un dossier d’exercice jetable et vérifiez que `hello.md` s’y trouve. C’est le seul fichier que vous autorisez Codex à modifier.

## 3. Prompt recommandé

```text
Objectif : ajouter à la fin de hello.md une section « Exercice du jour » avec une liste de trois points clés.
Contraintes : ne modifier que hello.md ; ne pas supprimer le contenu existant ; ne pas lancer de requêtes réseau.
Acceptation : le titre et exactement trois éléments de liste apparaissent à la fin du fichier.
Si des informations manquent, demandez-moi d'abord, ne devinez pas.
```

## 4. Exécution et vérification

1. Avant d’envoyer la tâche, vérifiez le répertoire de travail et le nom du fichier. Gardez le texte original pour la comparaison.
2. Une écriture ordinaire peut se faire sans demande d’approbation. Si une demande apparaît, vérifiez qu’elle se limite à l’exercice. Les différents modes sont décrits dans [Approbations et bac à sable](/fr/guide/cli/approvals-and-sandbox/).
3. Comparez les deux versions : seul `hello.md` doit avoir changé. Le texte initial doit être intact, suivi du titre demandé et d’exactement trois éléments de liste.

## 5. Étapes suivantes

- [Bases des prompts](/fr/prompts/basics/)
- [Vérification](/fr/guide/quality/)
- [Commencer ici](/fr/guide/start-here/)
