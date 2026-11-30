---
title: Référence des erreurs et messages
description: Orientez les échecs courants avec une reproduction minimale, des critères de diagnostic et une seule correction à la fois, sans catalogue de codes d’erreur non vérifiés.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Les rubriques de dépannage du site ont été lues ; codex --help, codex exec --help et codex --version (0.162.1) ont été exécutés localement. Aucun incident d’authentification, réseau, Cloud ou MCP n’a été reproduit ; les noms de symptômes ne sont pas présentés comme des messages d’erreur fixes.
  evidence:
    - label: Dépannage CLI
      href: /guide/cli/troubleshooting/
    - label: Mode non interactif
      href: /guide/cli/non-interactive-mode/
    - label: Dépannage MCP
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 100
locale: fr
source_locale: zh-CN
source_revision: 'a2ed8d4'
translation_status: draft
translated_at: 2026-11-30
---

Cette page aide à choisir la prochaine vérification à partir d’un échec consigné. Sauf mention explicite d’un message du terminal, les tableaux donnent des **catégories de symptômes, pas des messages d’erreur dont l’apparition serait garantie**. N’en déduisez ni code de sortie fixe ni interprétation certaine d’une erreur serveur.

## Conserver d’abord une reproduction minimale

Relevez client, version, système, répertoire de travail, entrée, erreur exacte et résultat attendu. Ne gardez que la tâche minimale qui déclenche le problème ; retirez des journaux les identifiants secrets et les contenus privés.

Vous pouvez d’abord vérifier l’aide locale sans appeler le modèle :

```sh
codex --version
codex --help
codex exec --help
```

Lors de cette révision, ces trois commandes ont réellement été exécutées : la version affichait `codex-cli 0.162.1`, les deux aides affichaient leur syntaxe et les trois codes de sortie valaient 0. Le bac à sable a aussi émis un avertissement sur l’impossibilité de créer des alias PATH. Le succès de l’aide ne prouve pas que l’installation, la connexion et les tâches du modèle fonctionnent toutes. Les reproductions ci-dessous sont des **vérifications proposées, sans incident déclenché sur un compte réel**.

## Installation, répertoire, paramètres et configuration

| Message ou symptôme | Reproduction minimale / entrée à vérifier | Critère de diagnostic | Correction et nouveau contrôle |
|---|---|---|---|
| `command not found: codex` | Exécuter `codex --help` dans un nouveau terminal | Le shell ne trouve pas encore la commande ; ce n’est pas un échec de tâche du modèle | Vérifier installation et `PATH` avec [Installer la CLI](/fr/guide/getting-started/install-cli/), puis relancer la même aide |
| L’aide fonctionne, mais un fichier est introuvable ou le mauvais projet est modifié | Dans une copie d’exercice, vérifier le répertoire courant et le chemin relatif d’un fichier connu | Le répertoire de démarrage est-il celui du projet cible ? Le fichier existe-t-il ? | Aller dans le bon répertoire ; l’aide locale confirme que `-C` / `--cd <DIR>` définit la racine de travail. Voir [Dépannage CLI](/fr/guide/cli/troubleshooting/) |
| Paramètre inconnu | Comparer la commande originale avec `codex --help` et `codex exec --help` | À quelle interface appartient le paramètre ? La version locale le liste-t-elle ? | Ne garder que les paramètres de l’aide locale, sans recopier ceux d’un autre outil ou d’une autre version. Voir [Mode non interactif](/fr/guide/cli/non-interactive-mode/) |
| Démarrage ou chargement anormal après modification de la configuration | Garder une copie antérieure et comparer uniquement le dernier changement de configuration | Hiérarchie des fichiers, syntaxe et options prises en charge concordent-elles ? | Annuler ce seul changement, puis ajouter les options une par une selon les [bases de la configuration](/fr/guide/customization/configuration/config-basics/) ; ne pas supprimer tout le répertoire de configuration |

Voici une commande minimale dont les paramètres ont été confirmés par l’aide locale ; **seuls les paramètres ont été vérifiés, la tâche du modèle ci-dessous n’a pas été exécutée**. Utilisez-la après avoir confirmé que le répertoire courant est une copie d’exercice :

```sh
codex exec --cd . --sandbox read-only "Lis README.md, résume son utilité et cite des phrases originales ; ne modifie aucun fichier et n’accède pas au réseau."
```

L’instruction « ne pas modifier » définit une contrainte de tâche ; `--sandbox read-only` impose une limite d’exécution. Ni l’une ni l’autre ne coupe toute communication avec le service du modèle. Pour le périmètre réseau, voir [Bac à sable et réseau](/fr/guide/foundations/sandbox-and-network/).

## Authentification, utilisation et permissions

| Message ou symptôme | Reproduction minimale / entrée à vérifier | Critère de diagnostic | Correction et nouveau contrôle |
|---|---|---|---|
| Échec de connexion ou d’authentification | Vérifier `codex login status` selon la page d’authentification du site et relever le message expurgé | La commande est-elle installée ? L’identité active correspond-elle à l’interface visée ? | Suivre [Connexion et authentification](/fr/guide/getting-started/sign-in-and-authentication/) ; ne pas mettre de Token dans les journaux |
| Aucun accès après connexion ou limite d’utilisation atteinte | Consulter compte actif, espace de travail, abonnement et message d’utilisation | S’agit-il d’accès ou de quota plutôt que d’installation ? | La page du compte et les règles administrateur font foi ; voir [Comptes et accès](/fr/guide/getting-started/account-plans-and-access/), sans réinstallations répétées |
| Écriture ou appel d’outil refusé | Dans la copie, garder l’étape refusée, le chemin cible et la description des permissions actives, sans élargir le test | Limite de fichiers, refus d’approbation ou règle de l’organisation ? | Se limiter aux chemins autorisés ou arrêter l’action ; voir [Permissions et approbations](/fr/guide/foundations/permissions-and-approvals/) et [Approbations et bac à sable CLI](/fr/guide/cli/approvals-and-sandbox/) |
| Échec d’accès réseau | Relever le domaine nécessaire à l’action et l’étape de l’échec, sans tester de sites sans rapport | Le droit d’écrire un fichier n’autorise pas forcément le réseau ; distinguer aussi local, Cloud et service externe | Consulter [Bac à sable et réseau](/fr/guide/foundations/sandbox-and-network/) ou [Accès Internet Cloud](/fr/guide/web-and-cloud/internet-access/), sans désactiver toutes les limites |

`codex login status` est mentionné sur la base de la page d’authentification du site ; cette révision ne l’a pas exécuté et n’a pas lu d’identifiants secrets. Vérifiez les codes d’état retournés par un service avec le corps de la réponse et la documentation officielle ; cette page n’attribue pas une cause unique à un nombre.

## Cloud, extensions et résultats des tâches

| Message ou symptôme | Reproduction minimale / entrée à vérifier | Critère de diagnostic | Correction et nouveau contrôle |
|---|---|---|---|
| Cloud n’accède pas au dépôt | Choisir une cible normalement autorisée et relever les journaux expurgés de l’étape d’autorisation du dépôt | Échec de connexion au dépôt ou de préparation de l’environnement ? | Vérifier l’autorisation avec [Connecter GitHub](/fr/guide/web-and-cloud/connect-github/), puis consulter [Dépannage Cloud](/fr/guide/web-and-cloud/troubleshooting/) |
| Variables ou dépendances manquantes dans Cloud | Comparer noms de variables nécessaires, étape de configuration et journaux, sans afficher les valeurs | Incohérence de nom, de portée ou de préparation de l’environnement ? | Corriger un élément selon [Secrets et variables](/fr/guide/web-and-cloud/secrets-and-variables/), puis relancer la même tâche |
| Échec de création d’une PR ou de push | Garder branche cible et message original de refus, sans répéter le push | Permissions du dépôt, protection de branche ou exigences du processus peuvent intervenir | Vérifier avec [Créer une Pull Request](/fr/guide/web-and-cloud/create-pull-requests/), sans modifier les protections pour effacer l’erreur |
| MCP ne démarre pas, outils absents ou délai dépassé | Ne garder qu’un serveur à examiner à la fois ; relever chemin de commande, journaux de démarrage et étape de connexion | Distinguer configuration, transport, authentification et exécution d’outil | Vérifier couche par couche selon [Dépannage MCP](/fr/skills/mcp/debugging-mcp/) ; dépendance manquante et délai d’outil dépassé sont deux pannes distinctes |
| Contexte confus ou contraintes oubliées | Recommencer une tâche avec une seule entrée et un objectif explicite | La nouvelle tâche échoue-t-elle aussi ? L’ancien contexte contient-il des contradictions ? | Préparer une courte passation ; voir [Garder le cap](/fr/guide/context/keep-context-focused/) et [Compression](/fr/guide/context/compaction/) |
| exec se termine avec un code non nul, ou la réponse annonce un succès mais le résultat est non conforme | Garder commande, statut de sortie, journaux et livrables réels ; procéder à une vérification indépendante | Distinguer échec du processus et échec d’acceptation du contenu, sans se fier à la réponse finale seule | Voir [Mode non interactif](/fr/guide/cli/non-interactive-mode/) et [Vérification et revue humaine](/fr/guide/foundations/verification-and-human-review/) ; ne corriger qu’un point localisé par les preuves |

## Exemple de relevé complet et reformulation

Voici un modèle de rapport fictif, pas le journal d’un incident réel de cette révision :

```text
Interface et version : CLI, renseigner la sortie réelle de codex --version
Système et répertoire : renseigner le système ; le répertoire courant est une copie d’exercice
Entrée minimale : README.md ; résumer uniquement son utilité, sans écrire de fichier
Commande : coller la commande réellement exécutée, sans identifiants secrets
Attendu : citer des phrases originales de README.md
Réel : coller l’erreur exacte, le statut de sortie et l’étape ; indiquer « non démarré » si nécessaire
Changement récent : seul le répertoire de démarrage a changé
Nouveau contrôle : revenir à la bonne copie et réessayer ; consigner le résultat, pas « devrait passer »
```

Mauvais exemple : « En cas d’échec de permission, passer en accès total, changer le modèle, réinstaller et effacer la configuration. » Reformulation : « Garder l’erreur, confirmer d’abord la cible refusée et la règle active ; ajuster uniquement le périmètre de la tâche, puis réessayer la même entrée minimale. »

## Acceptation et restauration après correction

1. Réessayer l’entrée minimale d’origine dans les mêmes conditions ; vérifier le résultat attendu, pas seulement la disparition de l’erreur.
2. Consigner l’unique changement, la commande, le statut de sortie, les livrables et les points non vérifiés. Indiquer « non exécuté » pour tout contrôle non lancé.
3. Si la tentative échoue, restaurer la configuration qui vient de changer ou la copie d’exercice, sans écraser le travail préexistant ; voir [Annuler et récupérer](/fr/guide/getting-started/undo-and-recover/) pour les fichiers.
4. Si la cause reste inconnue, consulter les [ressources officielles](/fr/guide/reference/official-resources/) avec le relevé expurgé, ou revenir au [triage par symptôme](/fr/guide/reference/troubleshooting/).
