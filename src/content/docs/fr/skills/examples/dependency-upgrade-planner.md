---
title: "Exemple : recenser les impacts et les points de retour avant de mettre à jour une dépendance"
description: "Décomposez « passer à cette version » en une liste d’impacts vérifiable, des étapes de validation et des points de retour, sans confondre un plan avec une mise à jour achevée."
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Le script utilisant la bibliothèque standard et huit tests de régression sur des copies temporaires ont été exécutés ; les exemples de déclenchement sont des attentes conçues pour l’exercice. Le routage automatique, les performances du modèle de bout en bout et le taux de réussite des lecteurs n’ont pas été testés.
  environment: Python 3.12.11 / Darwin arm64 ; ressources fictives locales, sans réseau ni dépendance tierce.
  evidence:
    - label: Commandes réellement exécutées, résultats et périmètre non testé sur cette page
      href: /skills/examples/dependency-upgrade-planner/#怎么测试
assets:
  - path: /downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip
    purpose: Skill de planification des mises à niveau en lecture seule, exemples positifs et négatifs, scripts et comptes rendus de tests
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: '44c359e'
translation_status: draft
translated_at: 2026-11-30
---
Décomposez « passer à cette version » en une liste d’impacts vérifiable, des étapes de validation et des points de retour, sans confondre un plan avec une mise à jour achevée. Après cette lecture, vous pourrez distinguer « le script a terminé ses contrôles » de « les conclusions de la tâche sont fiables », à partir d’une entrée, d’un script en lecture seule et d’un jeu de contre-exemples.

Les ressources du dépôt se trouvent dans `examples/skills/dependency-upgrade-planner/` et comprennent README, SKILL.md, fixtures, scripts, references, solution, validation et une licence CC0. Toutes les données sont fictives. [Télécharger le paquet Skill complet v1.0.0 (ZIP)](/downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip) · [Consulter SKILL.md](/downloads/skills/dependency-upgrade-planner/SKILL.md).

![Un assistant suit les liens entre des blocs de dépendances pour repérer les impacts et conserve une copie de leur position avant de les déplacer.](/illustrations/fr/f-dependency-upgrade-plan.webp)

## Quand l’utiliser, quand s’en abstenir

| Demande | Traitement attendu |
|---|---|
| Avant de mettre à jour sample-kit, liste les références, les étapes de validation et les points de retour, sans installer. | Déclenchement, limité à l’analyse en lecture seule et au rapport |
| Ajoute un bouton de filtre à la page de liste. | Pas d’exécution par ce Skill |
| Aide-moi avec les dépendances. | Confirmer d’abord l’objet, le périmètre et les livrables |

`fixtures/trigger-cases.json` contient aussi des appels explicites et des demandes sans rapport. Il s’agit d’attentes de routage conçues par l’auteur, non de taux de déclenchement mesurés. Pour les concepts et les modes d’appel, voir [Utiliser un Skill](/fr/skills/use-a-skill/).

## Exemple minimal

Placez-vous dans `examples/skills/dependency-upgrade-planner/` et commencez par exécuter le script pédagogique indépendamment :

```sh
python3 scripts/inspect.py
```

Le cas positif détecte `src/app.js` et `tests/app.test.js` et reçoit le statut `major-change`. `negative.json` demande une dépendance absente du manifeste : le code de sortie attendu est 2, sans l’inventer silencieusement.

Le script écrit sur la sortie standard, sans installer le Skill ni modifier les entrées. Le code de sortie 0 signifie que le contrôle est terminé ; 2 signale une erreur d’entrée ou d’exécution. Il faut donc lire le rapport, et non présenter le code 0 comme « aucun problème ».

## Exercice complet

Après avoir lu `README.md`, `SKILL.md` et `references/format.md` du paquet, confirmez que le Skill est disponible dans un environnement compatible, puis demandez :

```text
$dependency-upgrade-planner Lis fixtures/positive.json et rédige un plan pour mettre à jour sample-kit de ^1.2.0 vers 2.0.0. Analyse uniquement l’instantané fourni, sans accès réseau ni installation.
Écris uniquement le rapport et les points non confirmés dans my-output/report.md ; conserve les entrées, les réponses de référence et les scripts de vérification.
Distingue les résultats réellement obtenus des étapes proposées, sans présenter ces ressources fictives comme l’historique d’un projet réel.
```

Lisez le manifeste des dépendances, la version cible, le fichier de verrouillage et les références concernées ; si l’utilisateur ne fournit qu’un instantané, précisez ce périmètre sans le traiter comme un dépôt complet. Listez les références directes, les tests, la configuration et les ressources manquantes. Un changement de version majeure n’est qu’un signal à vérifier, pas une preuve de compatibilité.

Pour chaque dépendance, fournissez les versions actuelle et cible, les emplacements affectés, les points de migration à vérifier, les commandes de validation suggérées, les critères de réussite et les points de retour. Sans documentation de migration, indiquez « à vérifier » au lieu d’inventer le comportement de la nouvelle version. Les correspondances textuelles du script ne constituent pas un graphe d’imports : elles peuvent manquer les imports dynamiques et les dépendances transitives.

`solution/expected.json` est un exemple de référence produit par le script local, non une conversation avec Codex. Réalisez d’abord l’exercice seul, puis comparez point par point ; les formulations peuvent différer, mais les preuves, le périmètre et les statuts doivent être conservés.

## Cas d’échec et reformulation

**Contre-exemple conçu pour l’exercice** : « La version majeure est identique, donc mettons à jour directement ; en cas d’échec, rétablissons le manifeste. » Cela transforme un signal de version en garantie de compatibilité et oublie le fichier de verrouillage.

Reformulez ainsi :

```text
Conserve le signal de version majeure, mais indique que la compatibilité reste non confirmée ; liste la documentation de migration à consulter et les tests existants. Enregistre d’abord un même état de référence du manifeste et du fichier de verrouillage ; précise dans le plan qu’ils devront être restaurés ensemble en cas d’échec, sans exécuter cette opération maintenant.
```

Vérifiez chaque emplacement référencé, la lecture effective des documents de migration, le caractère observable des critères de réussite des tests et la couverture du manifeste comme du fichier de verrouillage par le retour arrière. Consignez la source des étiquettes de version ; ne présentez pas une commande à exécuter comme « réussie ».

## Limites des permissions et reprise après échec

N’exécutez aucune installation, aucun script de cycle de vie du gestionnaire de paquets, aucune compilation, aucun commit ni aucune restauration de fichiers. Les commandes du plan de mise à jour sont des suggestions ; leur exécution exige une autre tâche explicite. Le retour arrière doit conserver le même état de référence pour le manifeste et le fichier de verrouillage, pas seulement rétablir package.json.

Si un fichier manque, si l’analyse échoue ou si le périmètre est flou, restaurez d’abord les ressources d’origine ou précisez les conventions, puis relancez sur votre copie ; ne modifiez pas le vérificateur pour obtenir le résultat souhaité. Distinguez les problèmes signalés d’un échec du contrôle et conservez les entrées d’origine. Pour recommencer l’exercice, ne nettoyez que le dossier `my-output/` que vous avez créé.

<span id="怎么测试"></span>

## Comment tester

Dans le même répertoire du paquet, exécutez :

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Le 2026-11-30, une exécution réelle sous Python 3.12.11 / Darwin arm64 a terminé le script par défaut avec le code 0 ; les tests de régression ont affiché `Ran 8 tests`, `OK` et le code 0. Un sous-processus utilise Python `-O` pour vérifier des copies temporaires, l’absence de modification des octets d’entrée et la stabilité de rapports successifs. Le fichier `validation/run-output.json` du paquet conserve les valeurs réelles de stdout, stderr, des codes de sortie et des hachages d’entrée ; `record.md` explique le périmètre couvert.

La régression couvre un changement de version majeure, une version de même majeure, un format de version inconnu, une dépendance inconnue, des entrées manquantes et la lecture seule ; elle ne prouve ni l’existence de la version cible, ni la compatibilité de la mise à jour, ni le bon déclenchement automatique.

Poursuivez avec [scripts/ et les tests](/fr/skills/scripts-and-tests/), [Sécurité et versions des Skill](/fr/skills/security/), ou revenez au [catalogue d’exemples de Skill](/fr/skills/examples/).
