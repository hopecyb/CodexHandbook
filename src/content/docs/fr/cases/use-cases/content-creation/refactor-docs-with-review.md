---
title: Refactorisation de site de docs avec revue
description: "Refondre par petites étapes un site de documentation Astro/Starlight ; avec une page chinoise et deux traductions, s'exercer à les marquer périmées, corriger le texte et vérifier un téléchargement partagé."
locale: fr
source_locale: zh-CN
source_revision: '6873734'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Darwin arm64, bibliothèque standard de Python 3.12.11."
  summary: "Seul l'exercice de dérive des traductions a été exécuté. Le cas fautif sort avec le code 1, puis 0 après relecture page par page ; trois tests de régression réussissent. Les étapes de construction du site sont des exemples ; ni relecture indépendante ni essai client."
  evidence:
    - label: "Commandes de contrôle hors ligne, échecs attendus et résultats réels"
      href: /downloads/translation-drift/validation/run.md
assets:
  - path: /downloads/translation-drift/translation-drift-1.0.0.zip
    purpose: "Une page chinoise, deux traductions volontairement fautives, un vérificateur hors ligne et des références de relecture page par page"
    license: CC0-1.0
    version: 1.0.0
caseCategory: development
directoryOrder: 75
contentType: case
---

Ce cas illustre une tâche d'**ingénierie de contenu** : Markdown multi-fichiers, configuration de barre latérale, validation de build. La pile technique est proche de ce manuel, mais le scénario est transférable à tout site statique.

Vous voulez seulement vous exercer à mettre à jour des traductions ? Allez à l'[exercice hors ligne avec une page et deux traductions](#translation-drift), sans construire de site.

## Métadonnées

| Élément | Valeur |
|---|---|
| Domaine | Création de contenu / Ingénierie documentaire |
| Point d'entrée | CLI ou IDE |
| Risque | Moyen (nombreux liens et navigation) |
| Durée | 1–3 heures (selon l'échelle) |

Modèle : [Modèle de cas](/fr/cases/use-cases/case-study-template/)

## Contexte

Après l'ajout d'un chapitre au site de documentation, il faut :

1. Mettre à jour les slugs de barre latérale dans `astro.config`
2. Corriger les liens relatifs dans le texte
3. `npm run build` sans erreur

Les slugs sont faciles à oublier manuellement ; l'agent convient pour **exécution par checklist + validation de build**.

## Préparation

- [ ] Branche git propre
- [ ] `npm run build` fonctionne en local
- [ ] Liste des nouveaux chemins de page et position cible dans la sidebar

## Prompt de tâche (exemple)

```text
Objectif : ajouter environment-variables.md à 12-reference et l'intégrer à la barre latérale et aux liens index.
Contraintes : ne modifier que src/content/docs et astro.config.mjs ; ne pas mettre à jour les dépendances.
Acceptation : npm run build réussit ; aucun lien mort.
Étapes : d'abord config, puis md, enfin mise à jour de 12-reference/index.md.
```

## Points d'exécution

- **Config avant contenu** : éviter les erreurs de slug manquant au build
- Commit par lots de 3–5 fichiers pour faciliter la revue
- Utiliser [Explorer—Planifier—Exécuter—Vérifier](/fr/cases/workflows/explore-plan-execute-verify/)

## Contrôles

- [ ] Chaque slug de la barre latérale a un fichier correspondant
- [ ] Les liens internes suivent la convention de chemins relatifs
- [ ] Aucun avertissement Starlight dans les journaux de build (si l'équipe exige zéro avertissement)

<a id="translation-drift"></a>

## La source chinoise a changé : comment éviter que les autres langues enseignent l'ancienne méthode ?

Un support chinois sur le panier vient de remplacer « modifiez l'original » par « copiez d'abord, ne modifiez que la copie », et la liste à télécharger passe en v2. Les lecteurs anglais abîmeront toujours l'original, les lecteurs japonais cliqueront à la dernière étape sur une liste qui n'existe pas. Les deux pages se construisent ; `reviewed` indique seulement que quelqu'un les avait lues la fois précédente.

<figure class="workshop-illustration">
  <img src="/illustrations/en/translation-drift.webp" srcset="/illustrations/en/translation-drift-560.webp 560w, /illustrations/en/translation-drift.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Trois cartes aux marques différentes, reliées à un dossier source et à un bac de téléchargement ; une loupe vérifie les liaisons." loading="lazy" decoding="async">
  <figcaption>Un repère de version invite à vérifier ; quel fichier modifier et où télécharger se contrôle dans le texte.</figcaption>
</figure>

[Télécharger l'exercice hors ligne avec une page et deux traductions (ZIP, v1.0.0)](/downloads/translation-drift/translation-drift-1.0.0.zip). Décompressez-le et ouvrez un terminal dans le dossier contenant `drift.py` ; il faut seulement Python 3.10+ et 20 à 30 minutes. Lancez les commandes une à une ; sous Windows, `python3` peut devenir `py -3`. Les pages de l'exercice sont en chinois, anglais et japonais.

```sh
python3 drift.py init
python3 drift.py check
python3 drift.py mark-stale
```

La première crée seulement un nouveau `work/` et garde les originaux. La deuxième doit sortir avec **1** : l'anglais signale `EDIT_TARGET`, le japonais `DOWNLOAD`, et les deux `REVIEW`. Comparez `input/zh-before.md.txt` et `work/zh.md` pour distinguer « le fichier à modifier a changé » de « la liste a changé ». La troisième marque les deux traductions `stale` et **conserve l'ancien `source_revision`** ; changer une étiquette n'est pas changer la traduction.

| Page | Dans la copie, ne changez que ceci | Relecture |
|---|---|---|
| `work/en.md` | À l'étape 2, `starter/cart.js` → `work/cart.js` | Lisez la traduction : copie-t-on d'abord pour ne modifier que la copie ? N'omettez pas « seulement » et ne désignez jamais l'original comme fichier à modifier. |
| `work/ja.md` | Cible de téléchargement `/ja/downloads/cart-check-v2.txt` → `/downloads/cart-check-v2.txt` | Un fichier partagé n'a pas de préfixe de langue. Ouvrez `work/public/downloads/cart-check-v2.txt` et vérifiez que c'est la nouvelle liste. |

Corrigez d'abord l'anglais et lancez `python3 drift.py check` : l'erreur de cible disparaît mais `stale` doit rester. Après vérification phrase par phrase, confirmez une langue à la fois ; mettez la date réelle de relecture :

```sh
python3 drift.py review en --date 2026-11-30
python3 drift.py check
# Corrigez le japonais seulement maintenant et ouvrez la liste pour relire.
python3 drift.py review ja --date 2026-11-30
python3 drift.py check
```

À mi-parcours : `en: OK`, le japonais encore rouge, code **1** ; à la fin seulement : `en: OK` et `ja: OK`, code **0**. Chaque relecture met à jour `source_revision`, `translation_status` et `reviewed_at`. Conservez les sorties rouge et verte et les deux différences de texte. `review` échoue sans correction, et il ne faut pas « éteindre le rouge » en rafraîchissant les versions en masse.

**Ne laissez pas un voyant vert lire la traduction à votre place.** Si « only » devenait « never », les chemins seraient inchangés et le vérificateur pourrait passer. Il ne contrôle que les chemins, les liens et les relectures de cet exercice. `reference/` contient deux résultats de référence ; `python3 test_drift.py` rejoue tout dans un dossier temporaire sans toucher à votre copie. Sur votre propre site, reprenez la méthode « lister les pages touchées → les marquer périmées → corriger et relire à la main → confirmer langue par langue », pas le script d'exercice comme tampon pour tout le site.

## Reprise après échec

| Problème | Traitement |
|---|---|
| Erreur de slug sidebar | Consulter la doc astro, corriger le slug ou compléter le md |
| Lien mort | `grep` le chemin cible ; corriger le lien ou ajouter la page |
| OOM au build | Modifications par lots ; augmenter la mémoire Node en local |

## Rétrospective

- Au troisième « nouveau chapitre + sidebar » similaire, capitaliser en Skill
- Cocher les éléments terminés dans ROADMAP pour éviter le décalage doc/plan

## Sources de référence
- Flux réel d'itération documentaire M2 de ce dépôt
