---
title: Questions fréquentes
description: Trouvez la suite selon votre problème d’installation, de connexion, d’exécution, de résultat, de permissions, de coût ou de confidentialité, en 30 réponses courtes.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Les rubriques du site sur l’installation, l’authentification, les comptes, les permissions et la vérification ont été recoupées ; cette page oriente les questions, sans annoncer de prix fixes ni de permissions par défaut. Les comptes, installations et interfaces clients n’ont pas été testés en conditions réelles.
  evidence:
    - label: Installer la CLI
      href: /guide/getting-started/install-cli/
    - label: Connexion et authentification
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Comptes, abonnements et accès
      href: /guide/getting-started/account-plans-and-access/
    - label: Vérification et revue humaine
      href: /guide/foundations/verification-and-human-review/
sidebar:
  order: 20
locale: fr
source_locale: zh-CN
source_revision: 'ad6a8ea'
translation_status: draft
translated_at: 2026-11-30
---

Cette page renvoie chaque question vers sa page de référence, sans remplacer les instructions complètes. Repérez le symptôme, puis suivez le lien de la réponse courte ; avec un message d’erreur complet, consultez directement la [référence des erreurs et messages](/fr/guide/reference/error-reference/).

![Des signaux de panne passent par un répartiteur vers une boîte à outils, une serrure et une loupe ; seul le canal correspondant s’allume](/illustrations/fr/e-faq-routing.webp)

## Problèmes d’installation

**1. Quel client installer pour commencer ?**

Choisissez selon votre lieu de travail : gérer les tâches sur le bureau, exécuter des commandes dans le terminal, collaborer dans l’éditeur ou travailler sur un dépôt dans le Cloud. Voir [Choisir un client](/fr/guide/choose-your-client/) ; inutile de tout installer.

**2. Le terminal affiche `command not found: codex` : faut-il se reconnecter ?**

Vérifiez d’abord l’installation et le `PATH` du shell actif ; tant que la commande reste introuvable, l’authentification n’est pas la première piste. Voir [Installer la CLI](/fr/guide/getting-started/install-cli/).

**3. Une commande d’installation trouvée en ligne convient-elle à tous les systèmes ?**

Ne transposez pas les commandes d’un système à l’autre. Choisissez la méthode officielle selon le système et le gestionnaire de paquets, puis vérifiez la version. Voir [Installer la CLI](/fr/guide/getting-started/install-cli/).

**4. Une extension IDE qui ne s’ouvre pas équivaut-elle à un échec d’installation CLI ?**

Examinez d’abord l’éditeur, l’extension et la connexion de l’interface concernée, sans réinstaller tous les clients. Voir [Dépannage IDE](/fr/guide/ide/troubleshooting/) ; pour l’application de bureau, voir [Dépannage de l’application de bureau](/fr/guide/desktop-app/troubleshooting/).

## Problèmes de connexion

**5. Peut-on confondre connexion ChatGPT et connexion par API key ?**

Leurs périmètres de facturation et d’administration diffèrent. Confirmez d’abord l’identité et l’interface actives, puis consultez la page du compte. Voir [Connexion et authentification](/fr/guide/getting-started/sign-in-and-authentication/).

**6. Pourquoi une fonctionnalité reste-t-elle inaccessible malgré mon compte ?**

Être connecté ne donne pas tous les accès ; vérifiez abonnement, espace de travail, siège, rôle et règles administrateur. Voir [Comptes, abonnements et accès](/fr/guide/getting-started/account-plans-and-access/).

**7. La connexion réussit, mais le compte semble différent : que vérifier d’abord ?**

Vérifiez compte actif, espace de travail ou organization API ; ne confondez pas espace personnel et espace d’équipe associés à la même adresse e-mail. Voir [Connexion et authentification](/fr/guide/getting-started/sign-in-and-authentication/).

**8. Mon API key fonctionne localement mais pas dans Cloud : est-ce une panne ?**

Pas nécessairement. La page d’authentification du site indique que Cloud nécessite une connexion ChatGPT ; vérifiez aussi abonnement et permissions de l’espace de travail. Les exigences actuelles sont celles de la documentation officielle. Voir [Comptes et accès](/fr/guide/getting-started/account-plans-and-access/).

## Problèmes d’exécution

**9. Le client démarre mais ne trouve jamais les fichiers : faut-il modifier le prompt ?**

Confirmez d’abord répertoire de travail réel, chemins relatifs et existence des fichiers d’entrée, sans laisser l’Agent deviner leur contenu. Voir [Dépannage CLI](/fr/guide/cli/troubleshooting/).

**10. Une longue tâche ralentit et oublie les conditions précédentes : que faire ?**

Préparez une courte passation avec objectif, conclusions confirmées et étapes restantes, puis réduisez l’entrée du prochain tour. Voir [Garder un contexte ciblé](/fr/guide/context/keep-context-focused/) et [Compression du contexte](/fr/guide/context/compaction/).

**11. Où chercher si une tâche Cloud bloque pendant la préparation de l’environnement ?**

Lisez d’abord les journaux de préparation pour distinguer dépendances, accès au dépôt et problèmes d’exécution. Voir [Dépannage Cloud](/fr/guide/web-and-cloud/troubleshooting/) ; ne concluez pas d’emblée à un échec du modèle.

**12. Un modèle est indisponible : faut-il changer de client ?**

Vérifiez d’abord les accès du compte, l’interface et la documentation du modèle, sans déduire sa prise en charge de son nom. Voir [Choix du modèle](/fr/guide/reference/model-selection/) ; les options disponibles dépendent de la documentation officielle et de la page du compte.

**13. Peut-on mettre directement une tâche interactive dans la CI ?**

Décrivez d’abord entrées, périmètre autorisé, sorties et conditions d’échec, puis concevez les permissions de l’exécution sans surveillance. Voir [Mode non interactif](/fr/guide/cli/non-interactive-mode/) ; ne recopiez pas toute une conversation telle quelle.

## Résultats incorrects

**14. Si Codex annonce « terminé », les tests ont-ils réussi ?**

Non. Examinez commandes réelles, statuts de sortie, sorties et diff ; listez séparément les contrôles non exécutés. Voir [Vérification et revue humaine](/fr/guide/foundations/verification-and-human-review/).

**15. Comment récupérer des fichiers qui n’auraient pas dû être modifiés ?**

Arrêtez d’étendre les modifications, gardez le diff, distinguez travail préexistant et changements de cette tâche, puis annulez de façon ciblée. Voir [Annuler et récupérer](/fr/guide/getting-started/undo-and-recover/) ; ne videz pas tout l’espace de travail.

**16. Comment reformuler au minimum un prompt trop vague ?**

Remplacez « répare tout » par « lis les fichiers désignés, ne modifie que le périmètre indiqué, valide avec la commande donnée et signale les points non vérifiés ». Voir [Structure d’une bonne tâche](/fr/prompts/task-anatomy/) et [Dépannage des prompts](/fr/prompts/prompt-debugging/).

**17. Si `AGENTS.md` n’agit pas, faut-il recoller tout son contenu ?**

Vérifiez d’abord répertoire de démarrage, fichiers applicables, règles de remplacement et conflits ; après modification des instructions, vérifiez leur provenance dans une nouvelle session. Voir [Portée et priorité](/fr/guide/customization/agents-md/scope-and-precedence/).

**18. Pourquoi le résultat change-t-il après migration de règles d’un autre outil ?**

Le contenu des règles peut migrer, mais chargement, permissions et état de session ne sont pas équivalents par défaut. Voir [Migrer depuis d’autres outils](/fr/guide/reference/migrate-from-other-tools/) ; migrez d’abord une règle et réalisez un test de fumée.

## Blocages de permissions

**19. Approbation et bac à sable désignent-ils la même chose ?**

Non. L’approbation définit quand demander confirmation ; le bac à sable limite l’exécution. L’environnement et les règles de l’organisation interviennent aussi. Voir [Permissions et approbations](/fr/guide/foundations/permissions-and-approvals/) et [Bac à sable et réseau](/fr/guide/foundations/sandbox-and-network/).

**20. Écrire « toutes les opérations sont autorisées » supprime-t-il les blocages ?**

Les instructions de projet ne remplacent pas la configuration effective des permissions et ne lèvent pas les limites imposées par un environnement géré. Voir [Qu’est-ce que AGENTS.md ?](/fr/guide/customization/agents-md/what-is-agents-md/).

**21. Le fichier est modifiable mais le réseau est refusé : est-ce anormal ?**

Accès aux fichiers et accès réseau sont deux périmètres distincts. Identifiez d’abord l’étape qui nécessite le réseau et le domaine cible. Voir [Bac à sable et réseau](/fr/guide/foundations/sandbox-and-network/) et, pour Cloud, [Accès Internet](/fr/guide/web-and-cloud/internet-access/).

**22. Si les outils MCP n’apparaissent pas, suffit-il d’accorder toutes les permissions ?**

Distinguez configuration, démarrage, authentification et appel d’outil. Les connexions Model Context Protocol (MCP) dépendent aussi des permissions des services externes. Voir [Dépannage MCP](/fr/skills/mcp/debugging-mcp/).

## Utilisation et coûts

**23. L’abonnement ChatGPT inclut-il un quota API équivalent ?**

Ne traitez pas ces deux facturations comme un même quota ; confirmez connexion et facturation de cette utilisation. La page du compte fait foi pour les droits précis. Voir [Comptes, abonnements et accès](/fr/guide/getting-started/account-plans-and-access/).

**24. Quel est le prix mensuel actuel et combien d’utilisations sont possibles ?**

Cette page ne fige ni prix ni quotas ; consultez [Choisir un abonnement et trouver les prix](/chatgpt-pricing/), puis vérifiez la [page tarifaire officielle à jour](https://learn.chatgpt.com/docs/pricing) et votre page de compte.

**25. Réinstaller aide-t-il après une limite d’utilisation ?**

Vérifiez d’abord identité active, utilisation et fenêtre de limite ; ne traitez pas un problème de quota comme un défaut d’installation. Voir [Comptes et accès](/fr/guide/getting-started/account-plans-and-access/) ; l’heure de rétablissement est celle indiquée sur le compte.

**26. Comment réduire la consommation inutile ?**

Réduisez les tâches, confirmez d’abord entrées et critères d’acceptation, puis choisissez le modèle selon la tâche, sans promettre un taux d’économie fixe. Voir [Utilisation, durée et choix du modèle](/fr/guide/quality/usage-time-and-model-choice/).

## Données et confidentialité

**27. Une exécution locale signifie-t-elle que toutes les données restent sur la machine ?**

Le lieu d’exécution ne suffit pas à décrire tous les flux de données ; vérifiez aussi service du modèle, accès réseau et outils externes. Voir [Bac à sable et réseau](/fr/guide/foundations/sandbox-and-network/) et [Sécurité en équipe](/fr/guide/team-enterprise/security/).

**28. Peut-on coller un fichier de connexion ou une API key dans un ticket ?**

Ne soumettez ni ne collez d’identifiants secrets. Expurgez d’abord les journaux et ne gardez que l’erreur et son étape. Voir [Sécurité des identifiants dans Connexion et authentification](/fr/guide/getting-started/sign-in-and-authentication/).

**29. Les données du projet servent-elles à l’entraînement et combien de temps sont-elles conservées ?**

Ne le déduisez pas du nom du client ; vérifiez mode de connexion, paramètres de données du compte et règles de l’organisation. Documentation officielle et page du compte font foi. Voir les [ressources officielles d’authentification et de politique des données](https://learn.chatgpt.com/docs/auth) et la [politique d’utilisation acceptable en équipe](/fr/guide/team-enterprise/governance/acceptable-use/).

**30. Après ajout d’un Plugin ou de MCP, faut-il encore vérifier la destination des données ?**

Oui. Vérifiez chaque origine de connexion, portée d’autorisation et action externe ; installation ne signifie pas revue effectuée. Voir [Risques liés aux Plugin et à MCP](/fr/guide/team-enterprise/security/plugin-and-mcp-risk/).

## Comment poser une question si le problème persiste

Exemple minimal : « La CLI affiche l’aide, mais ne trouve pas le fichier d’entrée. Le répertoire courant est une copie d’exercice ; le chemin relatif d’entrée est `starter/input.md`. » Complétez le relevé avec version du client, système, commande et journaux expurgés, résultats attendu et réel, et l’unique changement déjà essayé.

Mauvais exemple : « Tout est cassé, réinstalle tout. » Reformulation : « Conserve la configuration actuelle ; identifie d’abord si l’échec concerne l’installation, l’authentification ou l’exécution. Ne change qu’une variable à la fois, puis vérifie le résultat avant de continuer. »

Vérifiez les résultats réels selon la page spécialisée, pas le ton de la réponse. Après un échec, gardez les preuves d’origine, annulez les tentatives inefficaces, puis revenez à l’[index de dépannage](/fr/guide/reference/troubleshooting/) pour choisir la piste suivante.
