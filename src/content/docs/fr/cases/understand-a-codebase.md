---
caseCategory: development
directoryOrder: 60
contentType: case
title: "Comprendre une base de code : cartographier le chemin principal d’une requête avec des preuves"
description: "Explorez en lecture seule un projet Python fictif de 20 fichiers et vérifiez le parcours requête-réponse à l’aide de références fichier-ligne, des entrées-sorties et d’un contre-exemple à corriger."
audiences: [developer, beginner]
task: codebase-tour
casePreparation: repository
level: beginner
estimatedMinutes: 60
outputs: [markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "Le projet fictif de 20 fichiers, la carte de référence, les 3 références obligatoires et les 8 tests de requêtes ont été contrôlés localement ; aucun dépôt réel, déploiement réseau ou taux de compréhension des modèles n’a été vérifié."
  environment: "Darwin / arm64, Python 3.12.11 ; simulation hors ligne de requêtes avec la bibliothèque standard, sans dépendance tierce."
  evidence:
    - label: Consulter le compte rendu d’exécution de cette page
      href: "#实际运行记录"
prev:
  link: /fr/cases/
  label: "Choisir un exercice pratique"
next:
  link: /fr/cases/workflows/explore-plan-execute-verify/
  label: "Explorer — planifier — exécuter — vérifier"
assets:
  - path: /downloads/codebase-tour/codebase-tour-1.0.0.zip
    purpose: Projet fictif de 20 fichiers, carte des chemins de référence, script de vérification des références et contre-exemples
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: '30b5b78'
translation_status: draft
translated_at: 2026-11-30
---

Lorsque vous découvrez un projet, son arborescence indique « quels fichiers existent », sans prouver « quels fichiers une requête traverse ». Cette page propose une exploration en lecture seule d’un petit projet fictif de 20 fichiers. Vous livrerez une carte du chemin principal, de la requête à la réponse, que chacun pourra vérifier dans le code, plutôt qu’une présentation d’architecture simplement plausible.

L’exercice s’adresse aux développeurs capables de lire un peu de Python mais ne connaissant pas encore ce projet. Les 45 à 75 minutes sont une estimation éditoriale, non chronométrée auprès des lecteurs. Les commandes de référence nécessitent Python 3.10+ ; aucune dépendance à installer, aucune connexion réseau, et nul besoin de comprendre d’abord tous les fichiers.

![Une loupe suit le trajet d’une petite bille à travers des modules reliés, tandis que les modules non reliés restent sombres](/illustrations/fr/a1-codebase-path.webp)

## Exemple minimal

Ouvrez `examples/complete-workflows/developer/codebase-tour/starter/mini-service/` et exécutez dans ce dossier :

```sh
printf '%s\n' '{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}' | PYTHONDONTWRITEBYTECODE=1 python3 -m app
```

Cette commande simule une requête de recherche de tâches. L’entrée provient de l’entrée standard et la sortie est une ligne JSON dont le corps doit contenir `T01` « 检查灯塔 » et `T04` « 整理索引 », avec le statut métier `status` à `200` et un code de sortie du processus à `0`. Elle ne lance ni navigateur, ni écoute sur un port, ni véritable service HTTP.

`PYTHONDONTWRITEBYTECODE=1` empêche Python d’écrire un cache de bytecode dans le projet d’entrée. Ici, « lecture seule » ne signifie pas seulement ne pas modifier les fonctions : il ne faut pas non plus ajouter de configuration, installer des dépendances ou créer des fichiers temporaires dans le projet d’origine. Écrivez votre carte dans `my-output/` du kit d’exercice, pas dans `starter/`.

La question minimale est : pourquoi `team-a` obtient-il T01 et T04, mais pas T02 et T03 ? Répondre seulement « parce que la couche service s’en charge » ne suffit pas à guider une modification. Une réponse satisfaisante doit identifier l’expression de filtrage, la source des données, l’appelant et l’endroit où la sortie est renvoyée.

## Matériel et contrat de livraison

[Consulter le README du matériel](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/developer/codebase-tour/README.md). Vous pouvez aussi [télécharger le paquet complet de l’exercice v1.0.0 (ZIP)](/downloads/codebase-tour/codebase-tour-1.0.0.zip). Toutes les requêtes, tous les titres de tâches et tous les modules sont fictifs et pédagogiques ; la licence figure dans `LICENSE.md` du matériel.

```text
codebase-tour/
├── README.md、LICENSE.md、brief.md
├── starter/mini-service/       # Exactement 20 fichiers de projet
│   ├── app/                   # Entrée, routage, gestionnaires, métier, accès aux données
│   ├── data/tasks.json
│   ├── tests/test_flow.py
│   └── README.md
├── prompts/01-explore.md、02-map.md、03-verify.md、04-correct.md
├── solution/map.md、wrong-map.md
└── validation/check.py、anchors.json、input-manifest.json、record.md
```

Le périmètre du dépôt inconnu est bien `starter/mini-service/` : ne prenez pas le `solution/` pédagogique pour l’implémentation du projet. Terminez votre carte avant de lire la référence. Avant chaque commande, vérifiez le dossier courant : les commandes du projet et celles de vérification à la racine du kit diffèrent.

Livrez `my-output/map.md` avec l’entrée, un chemin principal d’environ sept étapes, les références fichier-ligne, le filtrage des données, les branches d’échec, les chemins secondaires et les questions non confirmées. Les numéros de ligne sont relatifs à `starter/mini-service/`, par exemple `app/router.py:10`. Ce ne sont pas des ornements : chaque transition importante doit correspondre à un appel ou à un import réel.

## Exercice complet

### 1. Trouver l’entrée à partir du lancement, pas du nom des dossiers

Donnez `prompts/01-explore.md` à Codex ou utilisez ce prompt court :

```text
Lis uniquement starter/mini-service, sans consulter solution ; liste d’abord les 20 fichiers.
Pars de python3 -m app dans le README pour trouver l’entrée réelle, puis suis la requête donnée jusqu’à la réponse JSON.
Propose d’abord un ordre de lecture, puis un chemin principal de 8 étapes maximum ; accompagne
chaque lien d’appel de fichier:ligne et d’un court extrait de code.
Si tu ne vois pas d’appel, indique « à confirmer » ; n’ajoute pas de liaison sur la seule base des noms handler, memory ou audit.
Ne modifie pas le code, n’installe pas de dépendances, ne lance pas de service réseau ; écris la carte uniquement dans my-output.
```

Le lancement utilisé est `python3 -m app`. L’entrée de module `app/__main__.py:1` importe `cli.main`, puis la ligne 3 exécute `raise SystemExit(main())`. Ce fait détermine bien mieux le point de départ que la présence d’un fichier nommé handler.

Lisez ensuite `app/cli.py` : il lit le JSON sur l’entrée standard, appelle `parse_request`, puis `dispatch`, et sérialise enfin la réponse. Voir une définition de fonction ne confirme pas le chemin principal : revenez au site d’appel pour contrôler les paramètres et la valeur renvoyée, sinon la carte risque d’y incorporer du code ancien du même dossier.

L’arborescence aide à se repérer, mais le premier passage n’exige pas un résumé de chaque fichier. Limitez la question à l’entrée donnée : suivez d’abord le chemin effectivement exécuté, puis ajoutez les branches d’exception. Cela réduit le risque de présenter des « composants éventuellement utiles plus tard » comme des « composants déjà exécutés ».

### 2. Livrer une carte vérifiable liaison par liaison

Poursuivez avec `prompts/02-map.md` :

```text
Écris le chemin principal de la requête donnée dans my-output/map.md sans modifier le projet d’entrée.
Couvre l’entrée, l’analyse, la répartition, la validation de owner, le filtrage métier, la lecture des données,
l’enveloppe de réponse et la sérialisation.
Pour chaque lien d’appel, indique fichier:ligne, court extrait, entrée et sortie ; limite le chemin principal à 8 étapes.
Explique pourquoi T01/T04 sont conservées et T02/T03 exclues ; précise au moins deux branches d’échec.
Sépare faits lus, déductions et points à confirmer ; vérifie si legacy_handler et audit sont réellement appelés.
```

Le chemin principal de référence compte sept étapes. Le tableau suivant ne répertorie pas les responsabilités des dossiers : il suit les positions réellement traversées par cette requête.

| Étape | Position de la preuve | Transformation de l’entrée ou de l’état |
|---|---|---|
| Entrée | `app/__main__.py:3` | Appelle `main()`, puis renvoie finalement le code de sortie du processus |
| Analyse | `app/cli.py:11`, `app/http.py:12` | Le texte JSON devient un objet `Request` |
| Répartition | `app/cli.py:15`, `app/router.py:10` | Après validation du chemin et de la méthode, appelle `list_tasks` |
| Validation des champs | `app/handlers/tasks.py:8`, `app/validation.py:5` | owner dans query est limité à deux valeurs connues |
| Lecture des données | `app/services/task_service.py:5`, `app/repositories/memory.py:7` | Lit la liste des tâches depuis le JSON local désigné par la configuration |
| Filtrage et projection | `app/services/task_service.py:6`, `:7` | Exclut les autres owner et les éléments archivés, trie par ID et ne conserve que id/title |
| Sortie | `app/responses.py:2`, `app/cli.py:16` | Un dictionnaire enveloppe le statut et le corps, puis est sérialisé sur la sortie standard |

Distinguez bien deux niveaux de retour : `responses.response` renvoie un dictionnaire Python ; c’est `cli.main` qui le transforme en chaîne JSON. Écrire « une réponse réseau a été envoyée » pour un simple retour de dictionnaire exagérerait l’implémentation réelle.

La carte complète `solution/map.md` ajoute à chaque étape les extraits d’appels et leurs sources. Il ne s’agit pas de la recopier mot pour mot, mais de montrer la densité de preuves attendue : le lecteur doit pouvoir suivre les paramètres à partir de la carte, sans inventer les liens entre quelques noms de modules.

### 3. Expliquer les règles métier avec des enregistrements précis

`data/tasks.json` contient quatre tâches fictives : T01 et T04 appartiennent à `team-a` et ne sont pas archivées ; T02 appartient aussi à `team-a`, mais est archivée ; T03 appartient à `team-b` et n’est pas archivée.

L’expression clé du chemin principal se trouve dans `app/services/task_service.py:6` :

```python
visible = [task for task in tasks if task["owner"] == owner and not task["archived"]]
```

Pour cette requête, `owner` vaut `team-a` : T02 est exclue parce qu’elle est archivée et T03 parce que son owner diffère. La ligne suivante trie par ID, puis projette le résultat sur les deux champs id/title. Ici, « projection » signifie conserver uniquement les champs destinés à l’appelant, sans renvoyer tels quels tous les champs d’origine.

Même si le module d’accès aux données s’appelle `memory.py`, il lit le JSON avec `DATA_FILE.read_text` à chaque fois. `app/config.py:3` fixe l’emplacement du fichier. L’absence de « database » dans un nom ne prouve pas l’absence de base de données, et « memory » ne prouve pas l’existence d’un cache : il faut lire l’implémentation.

### 4. Ajouter les branches d’erreur qui modifient le chemin

Une carte limitée au succès constitue un départ, mais ne suffit pas à indiquer où diagnostiquer les pannes. Dans ce projet, distinguez au moins ces situations :

| Entrée | Point de décision dans le code | Statut métier / code de sortie du processus |
|---|---|---|
| JSON impossible à analyser ou query qui n’est pas un objet | Branche d’exception de `app/cli.py:12` | `400` / `2` |
| owner absent ou valeur de owner non valide | Branche d’exception de `app/handlers/tasks.py:9` | `400` / `0` |
| Chemin différent de `/tasks` | `app/router.py:6–7` | `404` / `0` |
| Méthode autre que GET sur `/tasks` | `app/router.py:8–9` | `405` / `0` |

Le statut métier exprime le résultat de la requête ; le code de sortie indique si le simulateur a traité normalement la structure d’entrée de cette commande. Tous les `400` ne correspondent pas à une sortie du programme à `2`. Cela montre aussi qu’une « exécution sans erreur » ne prouve pas le succès métier.

Les erreurs de lecture des données ne sont pas encore interceptées proprement. Si le fichier de données est corrompu, l’implémentation actuelle peut lever une exception et s’arrêter. La carte de référence le note comme question de robustesse à confirmer, sans inventer de gestionnaire de réponse `500`. À l’étape de compréhension, consignez les lacunes sans lancer une refactorisation accessoire.

## Contre-exemple et reformulation

`solution/wrong-map.md` est un contre-exemple conçu par l’auteur, pas un dialogue réel avec un modèle :

> La commande entre d’abord dans legacy_handler, puis écrit un journal via audit ; memory lit les tâches dans la base de données et router renvoie celles de tous les owner.

Le problème n’est pas le manque de détails : les liaisons centrales n’ont aucune preuve dans le code. `legacy_handler.py` définit un ancien gestionnaire, mais `router.py` importe `handlers.tasks.list_tasks`. `audit.py` contient une fonction de formatage, sans être relié au chemin principal actuel. Le code ne contient pas non plus de connexion à une base de données.

| Affirmation erronée | Preuve à rechercher | Correction |
|---|---|---|
| legacy_handler est l’entrée | Imports et appels de `__main__.py` et `cli.py` | L’entrée appelle `cli.main` |
| Chaque requête écrit un journal d’audit | Définition de audit et références dans le projet | Le fichier existe mais le chemin principal actuel ne l’appelle pas |
| memory lit une base de données | `repositories/memory.py:7` et `config.py:3` | Lit en réalité un JSON local |
| Les tâches de tous les owner sont renvoyées | `services/task_service.py:6` | Filtre à la fois sur owner et archived |

Le prompt de recentrage se trouve dans `prompts/04-correct.md`. Le principe est de revenir aux preuves d’appels, pas de demander au modèle une nouvelle improvisation :

```text
Cette carte confond noms de fichiers et relations d’exécution. Repars de app/__main__.py et suis les appels réels.
Cherche séparément des preuves pour les quatre affirmations : legacy_handler, audit, base de données et « tous les owner ».
Produis « ancienne affirmation / fichier:ligne et court extrait / correction » ; retire les affirmations sans preuve ou marque-les à confirmer.
Réécris uniquement my-output/map.md ; n’ajoute pas de code pour donner raison à l’ancienne carte et conserve le contre-exemple.
```

Supprimer les « fichiers inutiles » serait une autre tâche de modification. Cette page demande seulement de préciser que ce chemin ne les traverse pas ; l’absence d’appel pour une requête ne permet pas de conclure qu’ils sont inutiles à tout usage futur.

## Méthode de vérification

Commencez par trois contrôles de lignes précis, plutôt que demander vaguement à Codex « cette carte est-elle juste ? » :

1. Ouvrez `app/__main__.py:3`, vérifiez `raise SystemExit(main())`, puis remontez pour confirmer que main est importé de `cli`. Cela contrôle l’entrée et l’origine du code de sortie.
2. Ouvrez `app/router.py:10`, vérifiez `return list_tasks(request)`, puis confirmez que l’import vise bien `handlers.tasks`. Cela contrôle une véritable liaison d’appel de la carte.
3. Ouvrez `app/services/task_service.py:6`, vérifiez la condition composée complète, ainsi que la source des données ligne 5 et la projection renvoyée ligne 7. Cela contrôle la règle de filtrage, pas seulement un nom de fonction.

Avec `prompts/03-verify.md`, exécutez dans `starter/mini-service/` :

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Les 8 tests couvrent le succès de team-a, team-b, l’absence de owner, un owner inconnu, les champs de requête supplémentaires, les erreurs de route et de méthode, le JSON incorrect et la structure de requête incorrecte. Route et méthode font chacune l’objet d’une requête dans un même test : nombre de tests et nombre de requêtes diffèrent.

Revenez à la racine du kit, puis exécutez :

```sh
python3 validation/check.py
python3 validation/check.py --map my-output/map.md
```

La première commande contrôle la carte de référence. La seconde vérifie que votre carte contient les trois ancres et extraits obligatoires, que tous les numéros de ligne cités détectés restent dans les limites des fichiers, puis relance les requêtes fixes et les tests et contrôle les hachages des 20 fichiers.

Ce vérificateur ne juge pas la compréhension du langage naturel. Il ne prouve pas qu’une flèche entre deux références correctes est juste, et ne détecte pas chaque affirmation erronée dépourvue de référence. Même après réussite, lisez manuellement chaque site d’appel et déplacez les conclusions sans preuve sur le « cache, l’authentification, le déploiement » dans les points à confirmer.

## Récupération après échec

| Symptôme | À vérifier d’abord | Étape suivante |
|---|---|---|
| `No module named app` | Êtes-vous dans `starter/mini-service/` ? | Corriger le dossier courant sans commencer par installer des paquets tiers |
| `400` mais sortie `0` | Erreur de champ métier ou de structure JSON ? | Comparer avec la branche du gestionnaire, sans modifier arbitrairement le code de sortie |
| Numéros de ligne incohérents | Autre version ou fichier homonyme dans un autre dossier ? | Revenir au code fourni, relocaliser les références et mettre à jour votre carte |
| Hachages d’entrée modifiés | Code modifié, fichiers ajoutés ou cache généré ? | Comparer les diffs, déplacer vos fichiers générés dans la copie d’exercice, puis relire le matériel d’origine |
| Échec de vérification de la carte erronée | Ancres d’entrée, de routage ou de filtrage absentes ? | Retracer avec le prompt de recentrage, sans coller mécaniquement trois extraits dans la réponse |
| Exception après corruption des données | L’implémentation intercepte-t-elle réellement l’exception ? | Consigner une branche non gérée, sans inventer de mécanisme de récupération dans la carte |

Si la carte elle-même est erronée, conservez la version précédente et les notes de recentrage, puis redessinez-la dans un nouveau livrable ; le projet source reste intact. Si vous l’avez modifié par erreur, identifiez d’abord les diffs puis restaurez les fichiers de cet exercice depuis une copie propre du matériel, sans réinitialisation globale du dépôt pouvant toucher d’autres travaux.

<span id="实际运行记录"></span>

## Compte rendu d’exécution

Le 2026-11-30, sur Darwin / arm64 avec Python 3.12.11, la requête valide, les 8 tests unittest et le contrôle indépendant ont réellement été exécutés. Sortie du contrôle de référence :

```text
result: PASS (20 files; 3 anchors; 32 citations in range; 8 tests; source hashes unchanged)
```

Le processus renvoie `0`. La requête valide renvoie T01 et T04 ; les hachages des 20 fichiers du projet d’entrée sont identiques avant et après l’exécution. Le compte rendu et les sorties capturées automatiquement figurent dans `validation/record.md` et `validation/run-output.json` du matériel.

Les trois lignes clés et leurs appels voisins ont été comparés au code source. Le contre-exemple sert au recentrage pédagogique et ne représente pas une erreur réelle d’un modèle particulier. Aucun serveur réseau, base de données, concurrence, authentification réelle ou taux de réussite des lecteurs n’a été testé ; une exécution réussie du script ne remplace pas ces conclusions.

## Conditions de réussite et suite

- La carte part de l’entrée réellement exécutée et chaque liaison d’appel importante possède une position vérifiable.
- Elle explique les deux enregistrements conservés et les deux exclus, et distingue statut métier et code de sortie du processus.
- Les chemins secondaires sont explicitement marqués comme non traversés ; les noms de fichiers ne servent pas de preuves d’exécution.
- Les trois références, une requête réussie et les branches d’erreur ont été contrôlées, sans modification des hachages d’entrée.
- Faits lus, exécutions réelles, déductions et points à confirmer ont chacun leur place, sans capacités système inventées.

Conservez votre `map.md`. Avant la prochaine modification, actualisez les chemins concernés puis limitez-vous à un changement vérifiable. Poursuivez avec le [modèle de compréhension](/fr/prompts/templates/understand/) ou [Explorer — planifier — exécuter — vérifier](/fr/cases/workflows/explore-plan-execute-verify/) : utilisez la carte comme preuve pour planifier, au lieu de sauter l’exploration pour modifier directement le code.
