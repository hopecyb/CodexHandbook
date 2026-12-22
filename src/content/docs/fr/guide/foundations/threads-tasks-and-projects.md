---
legacyVerification:
  status: verified
  products: App / CLI / IDE / Cloud
  basis: "Aide locale de la CLI sur la reprise de session et documentation officielle de Cloud vérifiées ; fichiers locaux, commits et résultats distants sont validés séparément."
  checkedAt: '2026-11-30'
title: Conversations, tâches et projets
description: Comprendre le lien entre conversations, tâches et espaces de travail.
locale: fr
source_locale: zh-CN
source_revision: '46569b4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
---
Les termes varient légèrement selon les produits. Ce manuel les emploie ainsi :

- **Projet / espace de travail** : le dossier ou la racine du dépôt associé à Codex
- **Conversation / fil** : un échange continu dans lequel le contexte s'accumule
- **Tâche** : un travail ayant un objectif précis, qui peut comporter plusieurs appels d'outils

Ces notions sont souvent confondues. On se demande alors :

- Pourquoi Codex se souvient-il encore de ce que j'ai dit plus tôt ?
- Pourquoi continue-t-il dans l'ancienne direction alors que j'ai changé de question ?
- Pourquoi ouvrir une nouvelle conversation dans le même projet ?

Le projet détermine où Codex travaille, la conversation détermine quel échange il poursuit, et la tâche précise ce que vous lui demandez maintenant. Distinguer ces trois niveaux facilite bien des décisions.

![Illustration : vue en coupe d’une grande boîte projet contenant plusieurs dossiers de tâches, chacun avec quelques fils de conversation](/illustrations/fr/threads-tasks-projects.webp)

## Distinguer les trois niveaux

- **Projet / espace de travail** : le dépôt ou le dossier dans lequel vous faites travailler Codex
- **Conversation / fil** : votre échange continu actuel avec lui
- **Tâche** : un objectif précis au sein de cet échange

Un projet peut comporter plusieurs conversations.
Une conversation peut contenir plusieurs tâches.
Les problèmes apparaissent souvent quand la tâche change, mais que la conversation conserve l'ancien contexte.

<span id="state-after-close"></span>

## Que reste-t-il après la fermeture de la conversation ?

Supposons que vous ayez modifié un avis d'événement avec Codex, fermé la fenêtre, et que le lendemain un collègue dise « je n'ai rien reçu ». Ne faites pas encore tout refaire par Codex. **Fermer une fenêtre n'annule pas ce qui a été écrit sur le disque, et enregistrer sur votre machine n'envoie rien à un collègue.** Remontez les actions réellement faites hier :

<figure class="state-map">
  <figcaption><strong>Un avis, quatre endroits où chercher une trace</strong> · Chaque flèche suppose une action correspondante ; ce ne sont pas quatre copies synchronisées automatiquement.</figcaption>
  <img src="/illustrations/en/state-after-close.webp" srcset="/illustrations/en/state-after-close-560.webp 560w, /illustrations/en/state-after-close.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Sur un bureau, une bulle de dialogue, un dossier et un jeu de fiches reliées, avec à part un plateau suspendu en forme de nuage." loading="lazy" decoding="async">
  <ol>
    <li><strong>Discuté dans une session</strong><span aria-hidden="true"> → </span>Historique de conversation : on y retrouve la demande ; un texte disant « terminé » n'est pas un fichier.</li>
    <li><strong>Écrit dans un fichier</strong><span aria-hidden="true"> → </span>Répertoire de travail réel : ouvrez l'avis pour vérifier ce qui est sur le disque.</li>
    <li><strong>Modifications choisies puis validées</strong><span aria-hidden="true"> → </span>Historique Git local : le commit enregistre les modifications choisies, pas forcément cet avis.</li>
    <li><strong>Délégué séparément à Cloud</strong><span aria-hidden="true"> → </span>Page de la tâche cloud : vérifiez le diff distant ; le consulter ne met pas à jour le répertoire local.</li>
  </ol>
</figure>

| En rouvrant, que cherchez-vous ? | Où regarder d'abord | Quand l'avez-vous trouvé ? |
|---|---|---|
| L'échéance convenue hier | La session d'origine dans le client d'origine ; dans la CLI, `codex resume` permet de choisir parmi les sessions enregistrées | Vous retrouvez la phrase convenue. Ouvrir une conversation vide ne restaure pas l'ancienne. |
| L'avis modifié hier | Le dossier où la tâche a été exécutée ; si vous avez utilisé un worktree séparé, regardez là et pas seulement le répertoire principal | Ouvrez le fichier réel et vérifiez la date. Dans un dépôt Git, `git status --short` montre l'état non validé ; l'absence de sortie ne signifie pas que le fichier n'existe pas. |
| Une version transmissible à quelqu'un | Pour un `notice.md` à la racine du dépôt : lancez `git show HEAD:notice.md` sur la branche visée pour lire cette version ; pour un autre fichier, utilisez son chemin relatif à la racine | Texte et date conformes. Notez la version avec `git rev-parse --short HEAD` ; si un collègue la prend sur le dépôt distant, vérifiez aussi le commit de la branche distante ou de la PR. |
| Un travail en arrière-plan lancé sur le web | La tâche Cloud correspondante : l'état d'abord, puis les journaux et le diff | « En attente d'une réponse », « terminée » et « fusionnée » sont des états différents. Pour utiliser le résultat en local, il faut encore le récupérer ou appliquer les modifications selon le flux choisi. |

**Autotest d'une minute :** dans un dossier d'entraînement que vous venez de créer, demandez à Codex d'écrire une seule ligne d'un avis fictif, sans commit. Notez le chemin, fermez la vue de conversation et rouvrez le fichier avec le gestionnaire de fichiers. Lire cette ligne prouve seulement que le fichier est enregistré ; pas qu'il a été validé ou poussé, ni qu'une tâche en arrière-plan tourne encore. Un tampon d'éditeur non enregistré n'est pas non plus sur le disque.

Pour reprendre dans la CLI, vérifiez d'abord avec `codex resume --help` ; pour le lieu d'exécution dans le cloud, voir [la documentation Cloud d'OpenAI](https://learn.chatgpt.com/docs/cloud). Pour qu'une autre personne reprenne demain, donnez-lui **l'emplacement du fichier, la version et le prochain point non vérifié**, pas un « vois la conversation d'hier ».

## Conseils pratiques

- **Ouvrez une nouvelle conversation** quand le sujet change, pour éviter que l'ancien contexte interfère.
- Pour une longue tâche, définissez des phases et des points de contrôle ; voir [Instructions pour les tâches longues](/fr/prompts/long-running-tasks/).
- Pour poursuivre d'une conversation à l'autre, rédigez un résumé de passation ; voir [Passation et reprise](/fr/guide/agent-work/handoff-and-resume/).

## Idées reçues

### 1. Faut-il toujours garder la même conversation dans un même dépôt ?

Pas nécessairement. Le dépôt peut rester le même alors que la tâche change. Quand le sujet change, l'ancien contexte peut devenir gênant.

### 2. Une nouvelle conversation fait-elle perdre tout le contexte ?

Ce n'est pas forcément un problème. Souvent, il est utile d'écarter le contexte superflu et de ne reprendre que ce qui compte pour la tâche actuelle.

### 3. Tâche et conversation signifient-elles la même chose ?

Non. La conversation est comme un contenant ; la tâche est un travail précis effectué à l'intérieur.

Le projet définit où Codex travaille, la conversation détermine l'historique qu'il conserve, et la tâche précise ce qu'il doit accomplir maintenant.
