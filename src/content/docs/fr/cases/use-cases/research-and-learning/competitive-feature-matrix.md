---
caseCategory: creation
directoryOrder: 85
contentType: case
level: beginner
audiences: [creator, team]
outputs: [markdown]
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "La réponse proposée a été vérifiée case par case à partir des sept extraits fictifs. Ni les réponses du modèle ni le taux de réussite de lecteurs indépendants n’ont été testés."
assets:
  - path: /downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip
    purpose: "Trois documents fictifs datés, un tableau vierge de six cases, un corrigé et des notes de vérification."
    license: CC0-1.0
    version: 1.0.0
title: "Cas : matrice comparative de fonctionnalités"
description: "Comparez les commentaires, l’historique des versions et l’export de deux produits fictifs. Citez chaque réponse et distinguez les faits établis des points à confirmer."
locale: fr
source_locale: zh-CN
source_revision: "f57773f"
translation_status: reviewed
translated_at: "2026-11-30"
reviewed_at: "2026-11-30"
---

Votre équipe cherche un outil de gestion des tâches. Un invité peut-il commenter ? Combien de jours les anciennes versions sont-elles conservées ? Peut-on exporter directement la liste des tâches au format CSV ? Il ne s’agit pas de classer des produits, mais de remettre un **tableau de deux produits et trois questions** : vos collègues pourront vérifier chaque réponse et savoir quoi demander au fournisseur.

[Télécharger l’exercice hors ligne (ZIP)](/downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip) · [Lire les extraits](/downloads/competitive-feature-matrix/starter/sources.md) · [Ouvrir le tableau vierge](/downloads/competitive-feature-matrix/starter/matrix.md)

## 1. Préparer sa feuille de travail

Décompressez l’archive, copiez `starter/` dans un nouveau dossier `work/` et ouvrez uniquement `work/`. Vous y trouverez `sources.md` (sept extraits numérotés issus de trois documents) et `matrix.md` (le tableau vierge). Laissez le corrigé de côté. Vous pouvez travailler dans un éditeur de texte, avec ou sans Codex ; l’exercice ne nécessite pas de connexion.

Les documents, en chinois, sont datés du 2026-11-30. Comparez seulement les éditions Équipe fictives de **纸桥 2.0** et **页舟 3.1**. La date plus récente d’un texte ou la possibilité de convertir un fichier sont des indices, pas des engagements de l’éditeur.

## 2. Remplir une case et appliquer la même règle aux cinq autres

Q1 autorise les invités à commenter, mais pas à modifier le corps de la tâche. On peut donc écrire pour 纸桥 : **« Confirmé : les invités peuvent commenter, mais pas modifier le texte de la tâche [Q1]. »** Écrire qu’ils peuvent modifier les tâches serait faux, même avec le bon identifiant.

| Ce que disent les sources | Que mettre dans la case ? |
|---|---|
| Une phrase répond explicitement pour cette version et ce rôle | Inscrivez « Confirmé », puis oui, non ou la valeur, avec l’identifiant et les conditions applicables. |
| Deux documents se contredisent sur la même question | Inscrivez « Sources contradictoires — à confirmer » ; citez les deux affirmations et leurs identifiants. Ne tranchez pas d’après les dates. |
| La fonction est évoquée, mais la réponse manque | Inscrivez « Informations insuffisantes — à confirmer ». Précisez ce qui manque et citez l’extrait le plus pertinent. |

Depuis `work/`, vous pouvez demander :

```text
Lis uniquement sources.md et remplis uniquement matrix.md. Compare les éditions Équipe de 纸桥 2.0 et 页舟 3.1. Reste hors ligne et n’ouvre pas le corrigé.
Dans chaque case, indique le statut, la réponse ou l’information manquante, et l’identifiant de l’extrait. Conserve les précisions sur les invités, les administrateurs et l’export direct.
En cas de conflit, cite les deux phrases et leurs identifiants. N’invente pas de durée de conservation.
Sous le tableau, formule une question précise à poser au fournisseur pour chaque point à confirmer.
```

## 3. Remonter aux citations avant de remettre le tableau

Pour chacune des six cases, retrouvez la phrase d’origine dans `sources.md`. Pouvoir restaurer une version prouve-t-il combien de jours elle est conservée ? « XLSX uniquement » et « le CSV n’est pas mentionné » permettent-ils la même conclusion ? Si deux textes sur la même version se contredisent, avez-vous gardé les deux ?

Ouvrez ensuite le [corrigé commenté](/downloads/competitive-feature-matrix/solution/matrix.md) : **4 réponses confirmées, 1 contradiction et 1 information insuffisante**. Le décompte ne suffit pas : chaque extrait doit étayer la réponse, et chacun des deux points en suspens doit donner lieu à une question précise. Si vous avez transformé « non précisé » en « non pris en charge », corrigez uniquement cette case et notez ce que démontre vraiment l’extrait.

Remettez votre propre `work/matrix.md`, et non le corrigé. Vous évaluez ici la qualité des références et des déductions, pas la supériorité d’un produit.

## Facultatif : utiliser des produits réels

Fixez la version, l’offre, le rôle et la date de consultation. Remplacez les extraits fictifs par des sources officielles en conservant l’URL et le nom de la section. Notez les observations de vos essais internes séparément des documents publics ; laissez les questions ouvertes jusqu’à la réponse du fournisseur. Pour réutiliser cette méthode, consultez le [Skill de recherche avec sources](/fr/skills/examples/research-skill/) et la [vérification des sources](/fr/guide/quality/validate-sources/).
