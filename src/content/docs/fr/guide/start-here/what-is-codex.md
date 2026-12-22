---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Cette page explique uniquement ce qu'est Codex, les tâches adaptées et la manière de collaborer avec lui ; ses liens internes et notions ont été vérifiés, sans conserver de valeurs par défaut détaillées susceptibles de changer."
  checkedAt: "2026-07-26"
title: Qu'est-ce que Codex ?
description: Une présentation simple de ce que Codex peut faire, de ses limites et de ses points d'accès.
locale: fr
source_locale: zh-CN
source_revision: 'fd73011'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 2
---

Codex est l'**agent de programmation et de travail IA d'OpenAI**. Donnez-lui un objectif : il peut utiliser les fichiers du projet, des outils et vos approbations pour lire et modifier du contenu, exécuter des commandes et produire un résultat. Il vous présente ensuite le processus et les changements pour vérification.

Il ressemble à un collègue numérique capable d'utiliser des outils. Vous définissez l'objectif, les limites et les critères d'acceptation ; il recherche, modifie des fichiers et exécute les étapes. La décision finale vous revient.

Pour la documentation officielle du produit, consultez [OpenAI Codex](https://developers.openai.com/codex). Ce manuel est un guide communautaire open source pour apprendre et pratiquer, pas un remplacement de la documentation officielle.

![Illustration : vous remettez une fiche de tâche à Codex, qui avance entre ordinateur, documents et terminal en cochant chaque étape](/illustrations/fr/what-is-codex.webp)

## Quelle différence avec une conversation IA ordinaire ?

Beaucoup voient d'abord Codex comme « une IA conversationnelle plus puissante ». La principale différence est sa capacité à agir.

| Outil habituel | Une façon de le comprendre |
|---|---|
| Robot conversationnel ordinaire | Donne des conseils, explique des notions, rédige du texte |
| Codex | En plus de répondre, peut **lire et modifier des fichiers, exécuter des commandes et créer des livrables** |

Les outils conversationnels répondent surtout. Codex peut agir directement dans les limites que vous autorisez.

## Quelles tâches lui conviennent ?

Si une tâche demande plus qu'une discussion — lire des documents, modifier quelque chose, exécuter des étapes ou produire un résultat — Codex peut vous aider.

Si vous souhaitez seulement une explication, une idée courte ou un conseil général, une IA conversationnelle classique peut suffire.

<span id="choose-human-script-or-codex"></span>

## Confier à Codex, écrire un script ou le faire soi-même ?

Imaginons qu'un avis d'événement doive partir demain. Passer la date de mercredi à jeudi, repérer les identifiants en double dans la liste d'inscription et tirer une présentation de dix entretiens ressemblent tous à « traiter du texte », mais ce qui vaut la peine d'être délégué n'est pas le même.

<figure class="workshop-illustration">
  <img src="/illustrations/en/choose-human-script-or-codex.webp" srcset="/illustrations/en/choose-human-script-or-codex-560.webp 560w, /illustrations/en/choose-human-script-or-codex.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Trois postes de travail : écrire à la main sur une feuille, tamponner avec un gabarit fixe, et assembler divers matériaux en un brouillon." loading="lazy" decoding="async">
  <figcaption>Une petite retouche se fait soi-même, une règle répétée convient à un script, et un brouillon qui demande des arbitrages revient à un humain pour relecture.</figcaption>
</figure>

| Posez-vous les questions dans l'ordre | Si la réponse est « oui » | Comment valider |
|---|---|---|
| ① Une erreur aurait-elle un effet externe, ou n'existe-t-il aucun moyen fiable de juger ? | **Un humain décide.** Codex peut extraire des éléments ou rédiger un brouillon, mais il ne fixe pas la date, ne promet rien et n'envoie pas l'avis à votre place. | Le responsable vérifie les propos d'origine et les destinataires ; si c'est invérifiable, laissez la question ouverte et ne publiez pas. |
| ② La règle est-elle claire et réutilisée souvent ? | **Écrivez-la en script.** Par exemple, un dédoublonnage quotidien par identifiant d'inscription ; Codex peut aider à l'écrire, sans redeviner la règle chaque jour. | Préparez deux identifiants identiques, un différent et un vide, comparez à l'attendu écrit d'avance ; produisez d'abord la liste sur une copie. |
| ③ La règle est difficile à énumérer, mais on peut désigner les preuves et annuler la modification ? | **Demandez à Codex un brouillon relisible.** Par exemple trois points tirés de dix entretiens, chacun avec son numéro de paragraphe. | Ouvrez vous-même ces paragraphes, vérifiez le sens et qu'aucun contre-exemple n'est omis ; gardez les originaux. |
| ④ Aucun de ces cas, ou expliquer et vérifier prend plus de temps que faire ? | **Faites-le vous-même.** Modifier une date confirmée ne justifie aucune automatisation. | Prévisualisez la ligne avant publication et comparez avec le calendrier ou le programme. |

**Un même livrable peut aussi être découpé.** Un script dédoublonne les inscrits par identifiant ; Codex rédige un paragraphe à partir du résultat et signale les identifiants vides ; le responsable décide s'ils comptent, puis s'il faut envoyer. On sépare ainsi « peut-on vérifier » de « qui a le droit de décider » : un chiffre juste ne vaut pas autorisation d'envoyer un avis à la place de quelqu'un.

Pour la part confiée à Codex, vous pouvez écrire :

```text
À partir du seul récapitulatif des inscriptions et des extraits d'entretiens, rédige une présentation de l'événement. Indique la ligne du tableau pour chaque chiffre et le numéro de paragraphe pour chaque affirmation.
En cas d'identifiant vide ou de sources contradictoires, liste-les sous « À confirmer » sans trancher à ma place. Enregistre le brouillon à part, sans écraser les originaux et sans rien envoyer.
```

## À quoi peut-il servir ?

Même si vous ne programmez pas, pensez à ces exemples :

- **Lire et organiser des informations :** résumer documents, comptes rendus, captures d'écran et tableaux
- **Rédiger et réviser :** améliorer un article, compléter un sommaire, modifier une documentation
- **Créer de petits projets :** construire une page, changer une configuration, ajouter un modèle
- **Chercher et corriger un problème :** localiser une erreur et déterminer quoi examiner ensuite
- **Automatiser un travail répétitif :** lui confier une première exécution d'un processus établi

Les développeurs peuvent l'intégrer à leur travail ; les autres peuvent l'utiliser comme assistant capable d'exécuter des étapes.

## Que peut-il faire ?

- **Comprendre :** résumer les informations de dépôts, documents, tableaux et captures
- **Créer et modifier :** rédiger, changer du code, générer des pages et des configurations
- **Exécuter :** lancer des commandes, chercher et naviguer avec votre autorisation
- **Collaborer :** poursuivre des tâches entre App, CLI, IDE et Cloud
- **Étendre :** relier des processus répétitifs et des systèmes externes avec Skills, Plugins, MCP et Hooks (les chapitres avancés seront complétés ensuite)

## Que ne peut-il pas faire ? (Important)

- Remplacer votre responsabilité finale sur les faits, la sécurité et les décisions métier
- Garantir un résultat parfait du premier coup ; le résultat doit être vérifiable
- Contourner sans autorisation le bac à sable, le réseau ou les règles de l'organisation
- Servir de « chaîne de publication automatique sans vérification »

## Une règle de jugement simple

Utilisez Codex comme assistant sans lui céder la responsabilité.

Laissez-le rechercher ou modifier, puis confirmez :

- A-t-il modifié le bon endroit ?
- A-t-il mal compris votre objectif ?
- Les faits qu'il donne sont-ils fiables ?
- Ses changements peuvent-ils avoir des effets secondaires ?

## Un déroulement courant

Le processus ressemble souvent à ceci :

1. Vous énoncez un objectif.
2. Codex répond ou propose un plan.
3. S'il doit modifier des fichiers ou exécuter des commandes, il peut demander votre approbation.
4. Une fois terminé, il indique ce qui a changé.
5. Vous vérifiez que le résultat correspond à vos attentes.

Un exemple complet figure dans [Exécuter sa première tâche](/fr/guide/getting-started/run-your-first-task/).

## Principaux points d'accès

| Point d'accès | Adapté à |
|---|---|
| Application de bureau | Choix de départ pour les débutants ; projets, tâches et revue des différences en mode visuel |
| CLI | Utilisateurs du terminal, scripts et automatisation |
| Extension IDE | Travail sur les fichiers ouverts et les sélections dans l'éditeur |
| Web / Cloud | Dépôts connectés, environnements cloud et longues tâches |
| Mobile et accès distant | Surveillance, approbations et suivi léger |

Consultez le [comparatif des fonctions](/fr/guide/reference/feature-comparison/) et la [carte des capacités](/fr/guide/start-here/) pour relier les notions.

## Pour continuer

Si vous ne retenez que trois points :

1. Codex ne se limite pas à discuter ; il peut agir après autorisation.
2. Définissez l'objectif, les limites et les critères de fin d'une tâche.
3. Vérifiez chaque résultat au lieu de lui faire confiance aveuglément.

Continuez avec :

1. [Choisir un client Codex](/fr/guide/choose-your-client/)
2. [Terminologie pour débutants](/fr/guide/start-here/terminology-for-beginners/)
3. [Exécuter sa première tâche](/fr/guide/getting-started/run-your-first-task/)
