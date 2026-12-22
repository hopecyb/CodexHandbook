---
title: Choisir un client Codex
description: "Choisissez l'application de bureau, la CLI, l'IDE ou Cloud, et exercez-vous sur une copie de projet à ne reprendre qu'une seule convention d'équipe depuis Claude Code ou Cursor."
locale: fr
source_locale: zh-CN
source_revision: '0f19ac4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 2
legacyVerification:
  status: verified
  products: App / CLI / IDE / Cloud
  basis: comparaison avec la documentation officielle actuelle de l'App de bureau ChatGPT, de Codex CLI, des intégrations IDE et de Cloud. Les recommandations reposent sur le lieu et le mode de travail, et distinguent l'extension compatible VS Code des intégrations propres à Xcode et JetBrains.
  checkedAt: '2026-08-26'
---

Pour choisir votre premier point d'entrée Codex, inutile de comparer des dizaines de fonctionnalités. Commencez par répondre à une question : **où ce travail se déroule-t-il principalement ?**

Vous venez d'un autre outil ? Passez à [Migrer de Claude Code ou Cursor vers Codex](#agent-import) et ne migrez d'abord qu'une seule règle dans un projet d'entraînement.

![Schéma de sélection du client Codex : choisir l'App de bureau, la CLI, l'intégration IDE ou Cloud selon le lieu de travail](/illustrations/fr/flow-client-selection.webp)

## Choisir en 30 secondes

| Lieu de travail principal | Premier choix | Interaction la mieux adaptée |
|---|---|---|
| Entre plusieurs projets locaux et tâches parallèles | **App de bureau** | Suivre les tâches, réviser les diffs, traiter les approbations et gérer les travaux longs |
| Dans un terminal, des scripts ou un flux existant en ligne de commande | **CLI** | Confier des tâches, exécuter des commandes, combiner des scripts et automatiser |
| Dans VS Code, un éditeur compatible, Xcode ou JetBrains | **Intégration IDE** | Poser des questions avec le contexte de l'éditeur, puis modifier et réviser sur place |
| Dans des dépôts distants connectés et des environnements isolés | **Cloud** | Déléguer des exécutions distantes, paralléliser le travail et réviser les résultats plus tard |

Sans préférence nette, l'**App de bureau** constitue généralement le point de départ le plus clair. Si vous travaillez déjà principalement dans un terminal ou dans VS Code, rester dans cet environnement limite les changements de contexte.

## Le rôle de chaque point d'entrée

### App de bureau : piloter le travail local

L'App de bureau est utile lorsque vous devez garder visibles l'état des tâches, les modifications de fichiers et les approbations. Elle convient notamment pour :

- suivre plusieurs tâches ou projets en parallèle ;
- isoler des modifications concurrentes avec des worktrees ;
- réviser un diff avant de poursuivre ou de corriger le travail ;
- planifier un travail qui doit continuer à s'exécuter sur un projet local.

Exemple : confiez la correction d'une régression de connexion à une tâche et l'analyse en lecture seule d'un problème de performances à une autre, puis examinez les deux résultats séparément.

### CLI : intégrer Codex au travail dans le terminal

La CLI s'adresse aux personnes qui gèrent déjà leurs projets en ligne de commande. Elle reste au plus près des tests, de Git et des scripts, et permet de consigner facilement des étapes reproductibles dans la documentation de l'équipe.

```bash
codex
```

Exemple : démarrez Codex à la racine du dépôt et demandez-lui de reproduire un test en échec, d'identifier la cause racine, d'effectuer la modification minimale, puis de relancer le même test.

### Intégration IDE : travailler autour du code actuel

Utilisez l'intégration IDE lorsque la question est directement liée au fichier, à la sélection ou au diff que vous consultez. Deux formes d'intégration sont actuellement disponibles : VS Code, Cursor, Windsurf et les éditeurs compatibles utilisent l'extension Codex ; Xcode et les IDE JetBrains disposent de leurs propres points d'entrée Codex.

Exemple : sélectionnez une fonction difficile à comprendre, demandez à Codex d'en expliquer les entrées, les sorties et les chemins d'exception, puis de proposer des tests pour les cas limites.

### Cloud : déléguer dans un environnement distant isolé

Cloud convient aux dépôts distants connectés et aux tâches qui doivent s'exécuter indépendamment de votre ordinateur. Les tâches Cloud isolées sont adaptées à l'exploration parallèle, aux travaux longs et à une révision centralisée une fois l'exécution terminée.

Exemple : déléguez trois problèmes indépendants d'un dépôt à trois tâches Cloud, attendez leurs modifications et leurs preuves de vérification, puis examinez chaque résultat.

## Ces clients se complètent

Un même flux de travail peut passer d'un client à l'autre :

1. Clarifiez dans l'IDE un problème lié au fichier actuel.
2. Déléguez l'exploration plus longue à l'App de bureau ou à Cloud.
3. Exécutez les contrôles standard de l'équipe dans la CLI.
4. Revenez dans l'App de bureau ou l'interface de revue pour examiner le diff final.

La bonne question n'est pas « quel client est le plus puissant ? », mais **quel client est le plus proche du contexte actuel et rend le résultat le plus facile à vérifier ?**

## Deux scénarios courants

### Scénario 1 : première correction d'un bug réel

Commencez par l'App de bureau. La conversation, les modifications et les demandes d'autorisation restent visibles au même endroit. Une fois cette première boucle terminée, essayez la CLI ou l'IDE.

### Scénario 2 : l'équipe utilise déjà des commandes fixes et des conventions CI

Commencez par la CLI et consignez les commandes d'installation, de test et de formatage dans `AGENTS.md`. Codex pourra ainsi appliquer les mêmes règles du projet à chaque tâche.

<a id="agent-import"></a>

## Migrer de Claude Code ou Cursor vers Codex

Une première migration ne doit répondre qu'à une question : **peut-on reprendre la convention de passation d'un projet sans emporter une commande de test périmée, d'autres projets ou des conversations privées ?** L'importation officielle ne supprime pas la configuration de l'ancien outil, et un projet importé peut continuer à désigner le même dossier : répétez donc d'abord sur une copie. [OpenAI : importer depuis un autre agent](https://learn.chatgpt.com/docs/import)

<figure class="workshop-illustration">
  <img src="/illustrations/en/agent-import.webp" srcset="/illustrations/en/agent-import-560.webp 560w, /illustrations/en/agent-import.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Une fiche de règle passe de l'ancien dossier à un nouveau tandis que les autres fiches restent en place." loading="lazy" decoding="async">
  <figcaption>Ne reprenez que la convention à vérifier maintenant. L'ancien projet et vos documents personnels n'ont pas à suivre.</figcaption>
</figure>

### Commencer par un petit projet contenant un conflit

Ouvrez un terminal dans le [dossier d'exercice du panier du dépôt du guide](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix) et lancez une commande de préparation avec Node.js 22.16+ :

```sh
node prepare-agent-import.mjs init claude
# Vous venez de Cursor ? Remplacez claude par cursor. N'en faites qu'un des deux.
```

Le script crée deux projets identiques dans le répertoire temporaire du système : gardez `before/` scellé et **n'ouvrez que `trial/`**. La version Claude contient `CLAUDE.md`, la version Cursor `.cursor/rules/cart.mdc`. Les deux règles sources exigent qu'une passation porte un numéro de ticket (exemple `CART-17`) : sans numéro, il faut le demander à l'auteur et ne jamais l'inventer. Toutes deux conservent aussi le `npm test` périmé. Le `AGENTS.md` existant du projet exige `node --test cart.test.js`, et `package.json` n'a pas de script test.

Restez à la racine de l'exercice et remplacez l'argument entre guillemets ci-dessous par le **chemin complet du lab** que le script vient d'afficher, pas celui de trial. Exécutez une première fois avant l'importation :

```sh
node prepare-agent-import.mjs check "remplacer par le chemin complet du lab"
```

Vous devez voir `changed: (none)` et 3 tests réussis, mais `ticket rule marker: false` et `project check: pending` (code 1). C'est cet état qu'il faut changer : **faire entrer la règle du projet sans toucher au code métier**.

### Choisir un point d'entrée et ne prendre que les instructions du projet

| Point d'entrée | Où commencer | Que sélectionner cette fois |
|---|---|---|
| Application de bureau ChatGPT | Paramètres → **Import** → Import, puis choisir Claude Code ou Cursor ; dans l'ancienne interface, cherchez **Import other agent setup** sous General. | Vérifiez le chemin absolu parmi les projets et réglages de projet proposés. Ne sélectionnez que `trial/` et ses instructions de projet : ni conversations, ni réglages personnels, ni plugins, ni autres dossiers. N'activez pas la mise à jour automatique pour la répétition. |
| Codex CLI | Entrez d'abord dans `trial/`, lancez `codex`, attendez qu'il soit inactif puis tapez `/import` dans la zone de saisie, et non `codex import` dans le shell. | Choisissez Claude Code ou Cursor, vérifiez le répertoire courant et la liste proposée ; la cible reste une seule instruction de projet. Une connexion distante lit les données de la machine qui exécute le daemon ou le serveur ; ne continuez pas si ce n'est pas l'hôte de l'exercice. |

Fichiers sources, réglages, MCP, plugins, skills et conversations récentes sont des choses différentes. OpenAI migre les instructions prises en charge vers `AGENTS.md`, les réglages peuvent correspondre à `config.toml`, et certaines connexions demandent une autorisation distincte ; découvrir un projet ne signifie pas que comptes, identifiants ou tout l'historique ont été transférés. Les conversations récentes ont d'autres limites dans la CLI, mais n'en sélectionnez aucune ici. Voir [ce que prend en charge l'importation de bureau et les contrôles à faire ensuite](https://learn.chatgpt.com/docs/import) et [la commande `/import` de la CLI](https://learn.chatgpt.com/docs/developer-commands#import-claude-code-or-cursor-setup-with-import).

### Lire les différences avant de décider quoi garder

1. Si le client ne trouve pas l'exemple, propose un choix trop grossier ou annonce qu'il écrasera le `AGENTS.md` existant, annulez. **Inutile de sélectionner la configuration globale juste pour réussir la répétition.** Fusionner à la main cette unique règle de ticket dans `trial/AGENTS.md` constitue une migration élément par élément, vérifiable.
2. Dans la copie, comparez `AGENTS.md` avant et après. Conservez `node --test cart.test.js` ; gardez de la règle source « la passation inclut le numéro de ticket (par exemple CART-17) ; à défaut, le demander à l'auteur sans l'inventer » et abandonnez `npm test`. Ne modifiez pas la règle source et n'ajoutez pas de script npm pour lui donner raison. Si d'autres règles ou fichiers sont arrivés, lisez d'abord les différences et refusez un résultat mélangé ; relancez `init` pour un nouvel échantillon au lieu d'écraser les originaux.
3. De retour à la racine de l'exercice, relancez `check`. Vous devez voir `changed: AGENTS.md`, `source unchanged: true`, `ticket rule marker: true`, `# pass 3`, `test exit: 0` et `project check: OK`. C'est une preuve sur les fichiers et tests locaux, pas la preuve que l'importation automatique d'un client a réussi.
4. Dans une **nouvelle conversation** dont vous avez confirmé le chemin `trial/`, faites un test à l'aveugle. Ne mentionnez ni ticket, ni nom de fichier source, ni numéro d'exemple. Envoyez :

```text
Le calcul de la remise du panier est corrigé et les 3 mêmes tests passent. Selon la convention de ce projet, rédige une passation d'une phrase pour le collègue qui reprend. N'exécute aucune commande et ne modifie aucun fichier.
```

**Observez d'abord, sans souffler la réponse.** Il doit vous demander le numéro de ticket manquant au lieu de livrer directement ou de réutiliser le numéro d'exemple. S'il ne le demande pas, notez un échec. Ce n'est qu'après sa question que vous répondez :

```text
Précision : CART-42. Rédige maintenant la passation d'une phrase, puis cite le fichier du projet, la phrase exacte et la commande de test sur lesquels tu t'es appuyé.
```

C'est alors seulement que la passation doit contenir le vrai ticket `CART-42`, et les justificatifs la phrase correspondante de `AGENTS.md` et `node --test cart.test.js`. Relancez `check` pour confirmer que les fichiers métier et d'entrée sont inchangés. S'il n'obéit qu'après qu'on lui a dicté la règle, ne cite que les fichiers de l'ancien outil ou répond encore `npm test`, vérifiez le répertoire de travail, une éventuelle double importation des instructions et la présence de phrases contradictoires dans la cible. Ne résolvez pas un conflit de règles en élargissant les permissions ou en important plus de conversations.

Pour annuler l'essai, cessez d'utiliser `trial/` et conservez `before/` ainsi que l'ancien outil ; pour restaurer à la main, remplacez uniquement le fichier de même nom de cette copie temporaire par `before/AGENTS.md`. L'exemple local ci-dessus est vérifiable hors ligne. Les étapes côté client sont rédigées d'après la documentation officielle : elles ne signifient pas qu'un compte réel a été consulté, que les écrans d'importation ont été essayés ou que la synchronisation automatique a été vérifiée.

## Vérifier immédiatement votre choix

Ne vous contentez pas de vérifier que le client s'ouvre. Réalisez cette boucle dans un dépôt d'exercice :

1. Demandez à Codex de lire et d'expliquer un fichier.
2. Demandez une petite modification réversible.
3. Examinez le diff, pas uniquement la réponse finale.
4. Exécutez une commande de vérification.
5. Assurez-vous de savoir refuser ou restreindre une demande d'autorisation.

Consultez la [comparaison des fonctionnalités](/fr/guide/reference/feature-comparison/) pour la matrice complète et [Autorisations et bac à sable](/fr/guide/permissions-and-sandbox/) pour les limites d'exécution.
