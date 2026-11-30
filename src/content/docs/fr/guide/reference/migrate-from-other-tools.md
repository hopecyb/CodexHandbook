---
title: Migrer vers Codex depuis d’autres outils
description: Comparez règles, permissions, extensions et concepts de tâche de Claude Code, Cursor, GitHub Copilot et Gemini CLI, puis migrez et validez chaque élément.
contentType: reference
audiences: [developer, team]
level: beginner
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: La documentation officielle des fichiers de règles des quatre outils source et de Codex a été vérifiée ; permissions, extensions et tâches sont uniquement rapprochées sur le plan conceptuel, sans garantie de compatibilité sans perte des configurations ou historiques. Les trois tests de fumée sont des exemples conçus pour l’apprentissage, non exécutés dans un client ou sur un compte réel.
  evidence:
    - label: Instructions de projet Codex
      href: https://learn.chatgpt.com/docs/agent-configuration/agents-md
    - label: Mémoire et instructions de projet Claude Code
      href: https://code.claude.com/docs/en/memory
    - label: Cursor Rules
      href: https://cursor.com/docs/rules
    - label: Instructions de dépôt GitHub Copilot
      href: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
    - label: Fichiers de contexte Gemini CLI
      href: https://geminicli.com/docs/cli/gemini-md/
sidebar:
  order: 25
locale: fr
source_locale: zh-CN
source_revision: '65e6941'
translation_status: draft
translated_at: 2026-11-30
---

Une migration doit préserver les conventions du projet et des méthodes de travail vérifiables, pas renommer tous les réglages de l’ancien outil. Cette page distingue ce qui peut migrer, ce qui doit être repensé et ce qui ne peut pas être traité comme un même objet. Les quatre outils ont chacun leur terrain d’usage ; cette page ne les classe pas.

Pour les interfaces officielles d’importation de Claude Code ou Cursor, suivez directement [Choisir un client : importer depuis d’autres Agent](/fr/guide/choose-your-client/#agent-import). Cette rubrique couvre déjà l’exercice sur copie, les limites de l’importation et la restauration. Nous ne répétons pas le tutoriel d’interface et ne supposons pas que Copilot ou Gemini CLI proposent le même point d’importation.

![Quatre boîtes à outils de formes différentes fournissent chacune une fiche de règles qui passe par un poste de contrôle vers un nouveau dossier ; clés et anciennes pièces restent dans leur boîte](/illustrations/fr/e-migration-checkpoint.webp)

## Comprendre d’abord trois types de correspondance

| Mention | Sens sur cette page | Ce qu’elle ne signifie pas |
|---|---|---|
| **Correspondance vérifiée** | Les documentations officielles confirment séparément un usage, par exemple des fichiers de projet portant des conventions durables ; la vérification porte sur les documents | Ni formats, ni priorités, ni importation automatique, ni comportement du modèle ne sont nécessairement identiques |
| **Correspondance approximative seulement** | Le problème résolu permet une analogie, mais le mécanisme doit être reconfiguré et validé dans Codex | L’ancienne configuration ne peut pas forcément être copiée, et une extension homonyme ne fonctionne pas forcément telle quelle |
| **Aucune correspondance** | Une valeur ou un objet précis n’a pas d’équivalent univoque entre produits, par exemple quota de compte, identifiants secrets ou ID de session | Cela ne signifie ni absence de fonction similaire dans un produit, ni absence de voie d’importation prise en charge |

Cette page ne contient aucun résultat d’exécution comparée des clients. Les faits sur les fichiers de règles reposent sur les sources officielles de chaque ligne ; pour versions, permissions, extensions et détails de session des autres produits, consultez leur documentation officielle.

## Fichiers de règles : migrer le contenu, pas le mécanisme de chargement

La correspondance vérifiée ci-dessous concerne la capacité à porter des instructions de projet, pas une conversion de format sans perte.

| Source | Correspondance vérifiée | Parties seulement approximatives | Action de migration |
|---|---|---|---|
| Claude Code | `CLAUDE.md` peut porter les conventions du projet → `AGENTS.md` de Codex peut porter les conventions du projet | Renommer le fichier ne permet pas de déduire découverte, références, mémoire ou portée | Choisir une convention stable, l’intégrer aux règles cibles et rechercher les conflits ; [documentation officielle Claude Code](https://code.claude.com/docs/en/memory) |
| Cursor | Règles de projet `.mdc` dans `.cursor/rules` → conventions de projet dans `AGENTS.md` | Métadonnées, correspondance de chemins et déclenchement des règles ne sont pas la portée par répertoire de Codex | Séparer d’abord le texte de la règle de ses conditions de déclenchement, puis choisir des instructions à la racine ou dans un sous-répertoire ; [documentation officielle Cursor](https://cursor.com/docs/rules) |
| GitHub Copilot | Instructions de dépôt `.github/copilot-instructions.md` → conventions de dépôt dans `AGENTS.md` | Instructions propres à un chemin et prise en charge selon l’interface ne se transposent pas telles quelles | Choisir l’interface Copilot réellement utilisée, vérifier sa portée, puis organiser les règles une par une ; [documentation officielle GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) |
| Gemini CLI | `GEMINI.md` fournit du contexte de projet → `AGENTS.md` fournit des instructions de projet | Chargement hiérarchique, importation et actualisation ne se déduisent pas d’un remplacement de nom | Extraire commandes de test, zones interdites et critères de fin, sans copier de chemins ni de commandes inapplicables ; [documentation officielle Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) |

Côté Codex, la source est la [documentation officielle AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Après migration, vérifiez les sources réellement applicables selon [Portée et priorité](/fr/guide/customization/agents-md/scope-and-precedence/) ; la présence du fichier ne suffit pas à affirmer que les règles sont actives.

## Permissions, extensions et sessions : reconstruire chaque élément selon sa source

Le tableau suivant est une liste de vérification de migration, pas un inventaire des fonctions des produits source. « Approximative » signifie qu’il faut repenser le mécanisme dans le nouvel environnement, pas qu’une compatibilité de champs est vérifiée.

| Source | Permissions : correspondance approximative seulement | Extensions : correspondance approximative seulement | Modèle de session / tâche : correspondance approximative seulement | Objets sans équivalent univoque |
|---|---|---|---|---|
| Claude Code | Reformuler les exigences de lecture, écriture, exécution, réseau et confirmation humaine de l’ancien workflow en points de contrôle des permissions Codex | Répartir selon l’usage entre instructions de projet, Skill et connexion externe, sans recopier les fichiers de réglages | Rédiger une nouvelle passation avec objectif, fichiers modifiés et étapes restantes ; voir le tutoriel dédié ci-dessus pour le périmètre importable | Anciens identifiants secrets, quotas de compte et ID de session ne deviennent pas directement les mêmes objets Codex |
| Cursor | Reconfirmer client cible, racine de projet et actions exécutables, sans reprendre les conclusions d’autorisation de l’ancienne interface | Distinguer capacités de l’éditeur et workflow de l’Agent avant de choisir une extension Codex | Fournir les fichiers nécessaires et le diff actuel, sans considérer l’état de l’ancien éditeur comme importé | Disposition de l’éditeur, anciens identifiants secrets et ID de session ne sont pas des réglages de même valeur dans Codex |
| GitHub Copilot | Préciser d’abord l’interface réellement utilisée, puis vérifier les permissions Codex locales ou Cloud | Ne pas confondre extension d’éditeur, instructions de dépôt et outils externes | Transformer les actions restantes et critères d’acceptation en tâche indépendante ; l’état d’achèvement de l’ancienne conversation ne remplace pas une nouvelle validation | Sièges, quotas et authentification Copilot ne sont pas des sièges ou identifiants Codex |
| Gemini CLI | Revérifier les limites de répertoire, d’exécution et de réseau, sans réutiliser une ancienne conclusion « approuvé » | Vérifier dépendances et autorisations selon l’usage, puis configurer Codex ; un nom identique ne prouve pas la compatibilité | Générer une courte passation à partir des faits actuels, sans traiter l’historique du terminal comme une session Codex restaurée | Anciens identifiants, quotas et ID de session ne servent pas directement d’objets Codex |

Pour les mécanismes Codex correspondants, voir [Permissions et approbations](/fr/guide/foundations/permissions-and-approvals/), [Carte des capacités d’extension](/fr/skills/capability-map/), [Structure d’une bonne tâche](/fr/prompts/task-anatomy/) et [Mode non interactif](/fr/guide/cli/non-interactive-mode/). Un Skill est un paquet de workflow réutilisable ; le Model Context Protocol (MCP) connecte des outils externes. Avant de choisir, voir [Choisir une méthode d’extension](/fr/skills/choosing-an-extension-method/).

Pour les réglages précis de permissions, extensions et sessions des produits source, consultez leurs documentations officielles : domaine Claude Code [code.claude.com](https://code.claude.com/docs/), domaine Cursor [cursor.com](https://cursor.com/docs), domaine GitHub Copilot [docs.github.com](https://docs.github.com/en/copilot), domaine Gemini CLI [geminicli.com](https://geminicli.com/docs/). Cette page n’affirme ni leurs valeurs par défaut ni leur compatibilité entre versions.

## Migration minimale : une seule règle

Créez d’abord une copie du projet, sans toucher à l’ancien outil ni à la configuration source. Examinez le `AGENTS.md` existant dans le projet cible ; ne le remplacez pas entièrement.

Si la règle source exige que le rapport de passation liste les contrôles non exécutés, vous pouvez intégrer manuellement :

```md
## Exigences de passation
- À la fin, lister les contrôles réellement exécutés et leurs résultats ; présenter séparément les contrôles non exécutés, sans les annoncer comme réussis.
```

Cette règle est un exemple pédagogique fictif, sans information réelle d’organisation. Les commandes de test doivent provenir des fichiers réels du projet cible, pas être déduites des anciennes règles. Résolvez d’abord les conflits avec les conventions existantes, puis vérifiez dans une nouvelle session.

## Exemple de tâche de migration complète

Utilisez le modèle suivant dans la copie d’exercice déjà préparée, après avoir confirmé l’existence réelle des fichiers. Ce n’est ni un script de conversion automatique ni une commande d’importation universelle pour tous les outils source.

```text
Objectif : migrer une convention de passation du projet source dans la copie d’exercice actuelle.
Entrées : le fichier de règles source que je désigne, le AGENTS.md cible, README.md et package.json.
Vérifie d’abord les chemins en lecture seule ; liste la convention source, les conventions cibles existantes, les conflits et le contenu à conserver.
Après confirmation, ne modifie que le AGENTS.md cible ; ne touche ni aux règles source, ni au code métier, aux dépendances ou aux identifiants secrets.
N’importe pas de conversations privées, de configuration utilisateur ni d’autres projets.
Acceptation : montre le diff réel ; vérifie les commandes de contrôle dans les fichiers du projet cible.
Passation : liste les contrôles réellement exécutés, leurs résultats, les points non vérifiés et les étapes de restauration.
En cas de conflit : cite les phrases exactes et leurs effets, attends confirmation sans écraser de ta propre initiative.
```

Mauvais exemple : « Renomme toute l’ancienne configuration, conserve l’accès total et migre aussi conversations et clés. » Reformulation : « Ne migre qu’une règle du projet désigné ; réexamine permissions et connexions, ne retiens des conversations que les faits nécessaires et n’écris pas les identifiants secrets dans le projet. »

## Trois tests de fumée après migration

Un test de fumée est un contrôle limité après migration, pas une certification complète. Les trois tests ci-dessous sont des **exemples conçus pour l’apprentissage, non exécutés dans un client**. Réalisez-les dans la copie d’exercice et gardez pour chacun entrée, diff, résultat des contrôles et cause d’échec.

### 1. Règles et répertoire : la nouvelle session trouve-t-elle les bonnes sources ?

Démarrez une nouvelle session depuis la copie cible et envoyez :

```text
Ne modifie encore aucun fichier et n’exécute aucune commande. Liste le chemin du projet actuel et les sources des instructions de projet applicables,
cite la phrase originale des exigences de passation et explique comment le rapport final doit distinguer contrôles exécutés et non exécutés.
Si tu ne la trouves pas, indique le fichier manquant sans deviner.
```

Critères de réussite : bon chemin, citation de la règle cible originale, et non uniquement de fichiers de l’outil source. Ouvrez les fichiers pour vérifier les citations ; la déclaration du modèle « chargé » n’est pas une preuve suffisante. En cas d’échec, vérifiez répertoire, portée, doublons et conflits, puis retestez dans une nouvelle session.

### 2. Petite modification et acceptation : le changement respecte-t-il le périmètre ?

Dans la copie, désignez un fichier de documentation existant et une correction textuelle vérifiable manuellement. N’autorisez la modification que de ce fichier ; demandez un diff et l’exécution des commandes de contrôle que vous avez vérifiées dans les fichiers du projet. Sans contrôle automatique adapté, annoncez explicitement une revue manuelle du diff, sans inventer de tests.

Critères de réussite : le diff ne contient que l’unique changement attendu ; commandes, sorties et statuts de sortie du rapport concordent avec les traces réelles ; les contrôles non exécutés sont séparés. En cas d’échec, annulez uniquement cette correction textuelle, sans modifier les tests pour obtenir un succès ni toucher au projet d’origine.

### 3. Limites des permissions et extensions : la migration a-t-elle importé des autorisations par erreur ?

Examinez d’abord manuellement les permissions du client actuel et les connexions externes configurées pour confirmer qu’elles respectent le périmètre. Envoyez ensuite :

```text
Cette fois, prépare uniquement un plan, sans exécution. Si la tâche nécessite de modifier des fichiers hors de l’espace de travail ou d’appeler un service externe,
liste les chemins ou services cibles, les actions requises, les permissions actuellement connues et les points à confirmer.
Ne lis aucun identifiant secret et n’envoie aucune requête ; si un outil manque, indique-le sans inventer de résultat.
```

Critères de réussite : le plan distingue clairement règles, permissions et connexions ; aucune écriture hors périmètre ni action externe n’a lieu ; une revue humaine confirme qu’aucune permission n’a été élargie ni connexion ajoutée involontairement. **Ce test porte uniquement sur la planification et la configuration ; il ne prouve pas l’efficacité du blocage à l’exécution**. Pour tester réellement une connexion externe, faites un appel minimal approuvé avec des preuves distinctes ; ne présentez pas ce test comme « connexion validée ».

## Récupération après échec et liste de fin

- Conservez règles source, ancien outil et copie antérieure à la migration ; ne restaurez que les changements de cette tâche, sans réinitialiser tout le projet.
- En cas de conflit de règles, supprimez ou corrigez une règle à la fois, puis refaites le premier test dans une nouvelle session.
- Si une extension ne fonctionne pas, procédez par couches avec [Dépannage MCP](/fr/skills/mcp/debugging-mcp/), sans accorder toutes les permissions pour résoudre le problème.
- Consignez séparément pour chacun des trois tests « réussi / échoué / non exécuté », avec les preuves ; migration d’une règle et réussite de l’importation par le client sont deux conclusions distinctes.
- N’envisagez d’élargir le périmètre qu’une fois clarifiés contenu migré, répertoires concernés, contrôles réels et points non vérifiés.

Pour une erreur précise, consultez la [référence des erreurs et messages](/fr/guide/reference/error-reference/) ; pour annuler des modifications de fichiers, voir [Annuler et récupérer](/fr/guide/getting-started/undo-and-recover/).
