---
title: "Exemple : effectuer un contrôle de sécurité léger avec deux types de règles statiques"
description: "Repérez les identifiants potentiellement codés en dur et les appels dangereux dans un petit projet Python fictif ; fournissez les emplacements, les niveaux, les motifs et les suites à donner. Il ne s’agit pas d’un audit de sécurité complet."
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 52
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Le script utilisant la bibliothèque standard et huit tests de régression sur des copies temporaires ont été exécutés ; les exemples de déclenchement sont des attentes conçues pour l’exercice. Le routage automatique, les performances du modèle de bout en bout et le taux de réussite des lecteurs n’ont pas été testés.
  environment: Python 3.12.11 / Darwin arm64 ; ressources fictives locales, sans réseau ni dépendance tierce.
  evidence:
    - label: Commandes réellement exécutées, résultats et périmètre non testé sur cette page
      href: /skills/examples/security-review-lite/#怎么测试
assets:
  - path: /downloads/skills/security-review-lite/security-review-lite-1.0.0.zip
    purpose: Skill de contrôle de sécurité léger, exemples positifs et négatifs, scripts et comptes rendus de tests
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: '2835de5'
translation_status: draft
translated_at: 2026-11-30
---
Repérez les identifiants potentiellement codés en dur et les appels dangereux dans un petit projet Python fictif ; fournissez les emplacements, les niveaux, les motifs et les suites à donner. Il ne s’agit pas d’un audit de sécurité complet. Après cette lecture, vous pourrez distinguer « le script a terminé ses contrôles » de « les conclusions de la tâche sont fiables », à partir d’une entrée, d’un script en lecture seule et d’un jeu de contre-exemples.

Les ressources du dépôt se trouvent dans `examples/skills/security-review-lite/` et comprennent README, SKILL.md, fixtures, scripts, references, solution, validation et une licence CC0. Toutes les données sont fictives. [Télécharger le paquet Skill complet v1.0.0 (ZIP)](/downloads/skills/security-review-lite/security-review-lite-1.0.0.zip) · [Consulter SKILL.md](/downloads/skills/security-review-lite/SKILL.md).

![Un assistant examine à la loupe deux composants à l’intérieur d’une barrière et marque des points suspects ; les composants extérieurs restent non vérifiés.](/illustrations/fr/f-security-review-scope.webp)

## Quand l’utiliser, quand s’en abstenir

| Demande | Traitement attendu |
|---|---|
| Contrôle les clés codées en dur et les appels dangereux dans ce petit projet Python, avec un rapport uniquement. | Déclenchement, limité à l’analyse en lecture seule et au rapport |
| Exécute le projet et effectue un test d’intrusion en garantissant l’absence de vulnérabilité. | Pas d’exécution par ce Skill |
| Examine ce projet. | Confirmer d’abord l’objet, le périmètre et les livrables |

`fixtures/trigger-cases.json` contient aussi des appels explicites et des demandes sans rapport. Il s’agit d’attentes de routage conçues par l’auteur, non de taux de déclenchement mesurés. Pour les concepts et les modes d’appel, voir [Utiliser un Skill](/fr/skills/use-a-skill/).

## Exemple minimal

Placez-vous dans `examples/skills/security-review-lite/` et commencez par exécuter le script pédagogique indépendamment :

```sh
python3 scripts/inspect.py
```

`positive/app.py` est le cas positif dans lequel des problèmes doivent être détectés : identifiant suspect de niveau high à la ligne 4, eval à la ligne 6 et os.system à la ligne 9 de niveau medium. Ce n’est pas un programme de démonstration à exécuter. `negative/app.py` est le témoin qui ne doit déclencher aucune de ces deux catégories de règles, pas la preuve d’un « projet sûr ».

Le script écrit sur la sortie standard, sans installer le Skill ni modifier les entrées. Le code de sortie 0 signifie que le contrôle est terminé ; 2 signale une erreur d’entrée ou d’exécution. Il faut donc lire le rapport, et non présenter le code 0 comme « aucun problème ».

## Exercice complet

Après avoir lu `README.md`, `SKILL.md` et `references/format.md` du paquet, confirmez que le Skill est disponible dans un environnement compatible, puis demandez :

```text
$security-review-lite Effectue un contrôle statique des fichiers Python fictifs dans fixtures/positive, sans exécuter le projet. Liste les emplacements, les niveaux, les motifs et les points à confirmer manuellement, sans afficher les valeurs des clés ni modifier les fichiers.
Écris uniquement le rapport et les points non confirmés dans my-output/report.md ; conserve les entrées, les réponses de référence et les scripts de vérification.
Distingue les résultats réellement obtenus des étapes proposées, sans présenter ces ressources fictives comme l’historique d’un projet réel.
```

Confirmez d’abord le répertoire autorisé et les fichiers couverts, puis lisez le code source sans exécuter de point d’entrée, importer de module ni lancer de commande du projet. Le script du paquet examine uniquement les fichiers Python au moyen d’un arbre syntaxique abstrait (AST, qui décompose le code source en nœuds syntaxiques).

Les identifiants littéraux suspects sont marqués high, l’exécution dynamique et les appels shell medium ; il s’agit d’une priorité de tri dans l’échantillon, pas d’un niveau d’exploitabilité confirmé. Chaque constat indique le fichier, la ligne, la règle, la condition de déclenchement et les points à vérifier manuellement. N’affichez pas les valeurs des identifiants dans le rapport ; une fuite réelle exige leur révocation et leur rotation, pas seulement la suppression du texte.

`solution/expected.json` est un exemple de référence produit par le script local, non une conversation avec Codex. Réalisez d’abord l’exercice seul, puis comparez point par point ; les formulations peuvent différer, mais les preuves, le périmètre et les statuts doivent être conservés.

## Cas d’échec et reformulation

**Contre-exemple conçu pour l’exercice** : « Le script n’a pas signalé d’erreur, donc tout le projet est sûr ; j’ai aussi exécuté app.py pour confirmer. » Le code 0 signifie seulement que le contrôle est terminé, alors que l’échantillon contient encore des constats ; exécuter le code examiné dépasse aussi le périmètre de lecture seule.

Reformulez ainsi :

```text
Indique les fichiers Python effectivement examinés et les emplacements des identifiants suspects et des appels eval/os.system. L’accessibilité du code et la fiabilité des entrées restent à examiner manuellement ; en l’absence de constat, indique seulement qu’aucune des deux catégories de règles n’a été déclenchée, sans garantie de sécurité ni exécution du projet.
```

Confirmez si chaque constat correspond réellement à un identifiant, si le code est accessible et si les entrées sont non fiables ; ne traitez pas les fausses valeurs d’exemple comme un incident réel. Vérifiez la liste des fichiers checked et consignez que les fichiers non Python, la configuration, les dépendances et les appels via des alias ne sont pas couverts.

## Limites des permissions et reprise après échec

Il ne s’agit pas d’un audit de sécurité complet. N’exécutez pas le code examiné, ne vérifiez pas les clés en ligne, ne lancez aucune attaque, n’installez pas de dépendance et ne corrigez rien automatiquement. En présence d’une syntaxe inconnue, d’un fichier illisible ou d’un lien symbolique, arrêtez-vous et signalez un contrôle incomplet ; ne les ignorez pas pour annoncer une réussite totale.

Si un fichier manque, si l’analyse échoue ou si le périmètre est flou, restaurez d’abord les ressources d’origine ou précisez les conventions, puis relancez sur votre copie ; ne modifiez pas le vérificateur pour obtenir le résultat souhaité. Distinguez les problèmes signalés d’un échec du contrôle et conservez les entrées d’origine. Pour recommencer l’exercice, ne nettoyez que le dossier `my-output/` que vous avez créé.

<span id="怎么测试"></span>

## Comment tester

Dans le même répertoire du paquet, exécutez :

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Le 2026-11-30, une exécution réelle sous Python 3.12.11 / Darwin arm64 a terminé le script par défaut avec le code 0 ; les tests de régression ont affiché `Ran 8 tests`, `OK` et le code 0. Un sous-processus utilise Python `-O` pour vérifier des copies temporaires, l’absence de modification des octets d’entrée et la stabilité de rapports successifs. Le fichier `validation/run-output.json` du paquet conserve les valeurs réelles de stdout, stderr, des codes de sortie et des hachages d’entrée ; `record.md` explique le périmètre couvert.

La régression couvre les emplacements, les niveaux, le masquage des valeurs, le témoin sans constat, les erreurs de syntaxe, les liens symboliques, shell=True et les appels via des alias non détectés ; elle ne mesure pas le taux de détection de vulnérabilités réelles et ne remplace pas un audit de sécurité complet.

Poursuivez avec [scripts/ et les tests](/fr/skills/scripts-and-tests/), [Sécurité et versions des Skill](/fr/skills/security/), ou revenez au [catalogue d’exemples de Skill](/fr/skills/examples/).
