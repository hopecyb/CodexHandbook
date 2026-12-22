---
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "La question de jugement avant livraison a été vérifiée avec les mots exacts de M04 dans la réunion d'exercice ; les deux choix sont justifiés point par point."
  evidence:
    - label: "Compte rendu d'origine des actions de la réunion"
      href: /downloads/meeting-actions/starter/notes.md
title: Définition de terminé
description: Une liste de critères de fin commune aux personnes et aux équipes.
locale: fr
source_locale: zh-CN
source_revision: 'd9fec34'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
---
Une « définition de terminé » consiste simplement à préciser à l'avance ce qui doit être accompli pour considérer la tâche comme finie.

Sans cela, une situation fréquente se présente :

- Vous pensez qu'il reste quelque chose à faire.
- Codex pense avoir terminé.
- Aucun des deux n'a forcément tort : les critères n'étaient pas alignés.

<span id="delivery-verdict"></span>

## Livreriez-vous ce résultat tel quel ?

Vous allez envoyer à l'équipe les [actions de la réunion](/fr/cases/workflows/artifact-first-work/#meeting-actions). Voici la phrase d'origine et une ligne prête à partir. **Choisissez d'abord un verdict, puis ouvrez l'option pour lire la raison.**

<figure class="workshop-illustration">
  <img src="/illustrations/en/delivery-verdict.webp" srcset="/illustrations/en/delivery-verdict-560.webp 560w, /illustrations/en/delivery-verdict.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Une enveloppe pas encore postée, deux cartes d'options côte à côte et un stylo pas encore posé sur le papier." loading="lazy" decoding="async">
  <figcaption>Vérifiez d'abord la ligne à envoyer avec les mots d'origine, puis choisissez.</figcaption>
</figure>

> M04 陈屿：小卡如果要印，可能请林舟问印厂；他今天没来，还没答应。
>
> (Chen Yu : si l'on imprime les petites cartes, on pourrait demander à Lin Zhou de voir avec l'imprimeur ; Lin Zhou n'était pas là aujourd'hui et n'a pas accepté.)

La ligne garde les en-têtes et valeurs en chinois : 事项 (tâche) 询问印厂 « consulter l'imprimeur », 状态 (statut) 已承诺 « engagé », 负责人 (responsable) 林舟, 期限 (échéance) 未定 « non fixée », 依据 (source).

| 事项 | 状态 | 负责人 | 期限 | 依据 |
| --- | --- | --- | --- | --- |
| 询问印厂 | 已承诺 | 林舟 | 未定 | M04 |

<details name="delivery-choice">
<summary>Envoyer : la ligne cite déjà sa source</summary>

N'envoyez pas encore. Le numéro prouve qu'on retrouve la phrase, pas que le jugement du tableau est juste. Chen Yu a dit « on pourrait demander » et Lin Zhou était absent ; inscrire ce nom sous « 已承诺 » peut faire croire à l'équipe que l'imprimeur a déjà été contacté.

</details>

<details name="delivery-choice">
<summary>Renvoyer : cette ligne ne peut pas encore compter comme un engagement</summary>

Les mots d'origine vous donnent raison. Passez le statut à « 待确认 » (à confirmer), mettez « 未定 » pour le responsable et l'échéance, gardez M04 ; notez comme suite « si l'on décide d'imprimer, demander à Lin Zhou s'il est possible de s'en charger ». Inutile de supprimer la piste, et inutile d'accepter à la place de Lin Zhou.

</details>

## Pourquoi c'est important

Bien des reprises de travail viennent de critères de « terminé » mal définis au départ.

Par exemple :

- Suffit-il de modifier le texte, ou faut-il aussi vérifier l'aperçu de la page ?
- Suffit-il que la compilation réussisse, ou faut-il vérifier manuellement que le bouton fonctionne ?
- Suffit-il que la fonctionnalité marche, ou faut-il aussi compléter la documentation ?

Si ces points ne sont pas précisés au départ, chacun peut juger le résultat selon ses propres critères.

Exemple de définition de terminé minimale pour une personne :

- [ ] Diff examiné
- [ ] Critères d'acceptation vérifiés un par un
- [ ] Tests ou vérification manuelle effectués
- [ ] Aucun secret ajouté au dépôt
- [ ] Points à suivre consignés

Une version destinée aux équipes sera développée lors d'un prochain jalon de gouvernance.

## Idées reçues

### 1. La définition de terminé n'a pas besoin d'être formelle ou compliquée

Au début, trois points suffisent déjà :

- Ce qu'il faut modifier
- Comment valider le résultat
- Dans quels cas la tâche n'est pas terminée

### 2. Ce n'est pas la même chose que l'objectif

On peut les distinguer ainsi :

- **Objectif** : le résultat souhaité
- **Définition de terminé** : la manière de prouver que ce résultat est atteint

Par exemple :

- Objectif : corriger le texte du bouton de la page d'accueil
- Définition de terminé : ne modifier que la page d'accueil ; afficher le nouveau texte sur le bouton ; vérifier que l'aperçu de la page est correct

### 3. Inutile d'écrire un long texte à chaque fois

Ce n'est pas nécessaire.

La clarté compte davantage que la longueur.

## Un modèle court

Vous pouvez commencer par ceci :

```text
Critères de fin :
1. Ne modifier que le périmètre indiqué
2. Produire un résultat conforme à mes exigences
3. Effectuer les vérifications et m'indiquer comment contrôler le résultat
```

La définition de terminé sert surtout à expliciter le niveau de travail attendu, afin que vous et Codex évaluiez le résultat de la même manière.
