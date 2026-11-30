---
title: "Exemple : transformer les commits en notes de version sans promesses excessives"
description: "Rédigez des notes de version à partir des commits ou des demandes de fusion (PR) fournis, en séparant les changements visibles par les utilisateurs, la maintenance interne et les effets à confirmer."
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 51
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Le script utilisant la bibliothèque standard et huit tests de régression sur des copies temporaires ont été exécutés ; les exemples de déclenchement sont des attentes conçues pour l’exercice. Le routage automatique, les performances du modèle de bout en bout et le taux de réussite des lecteurs n’ont pas été testés.
  environment: Python 3.12.11 / Darwin arm64 ; ressources fictives locales, sans réseau ni dépendance tierce.
  evidence:
    - label: Commandes réellement exécutées, résultats et périmètre non testé sur cette page
      href: /skills/examples/release-notes-drafter/#怎么测试
assets:
  - path: /downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip
    purpose: Skill de rédaction de notes de version, exemples positifs et négatifs, scripts et comptes rendus de tests
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: '8ab3926'
translation_status: draft
translated_at: 2026-11-30
---
Rédigez des notes de version à partir des commits ou des demandes de fusion (PR) fournis, en séparant les changements visibles par les utilisateurs, la maintenance interne et les effets à confirmer. Après cette lecture, vous pourrez distinguer « le script a terminé ses contrôles » de « les conclusions de la tâche sont fiables », à partir d’une entrée, d’un script en lecture seule et d’un jeu de contre-exemples.

Les ressources du dépôt se trouvent dans `examples/skills/release-notes-drafter/` et comprennent README, SKILL.md, fixtures, scripts, references, solution, validation et une licence CC0. Toutes les données sont fictives. [Télécharger le paquet Skill complet v1.0.0 (ZIP)](/downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip) · [Consulter SKILL.md](/downloads/skills/release-notes-drafter/SKILL.md).

![Un assistant répartit les fiches de changements dans trois plateaux : utilisateurs, maintenance interne et points à confirmer ; la sortie reste fermée.](/illustrations/fr/f-release-notes-sort.webp)

## Quand l’utiliser, quand s’en abstenir

| Demande | Traitement attendu |
|---|---|
| Rédige des notes de version à partir de ces quatre PR et sépare les ajustements des tests internes. | Déclenchement, limité à l’analyse en lecture seule et au rapport |
| Publie le brouillon sur la page de publication officielle. | Pas d’exécution par ce Skill |
| Rédige une présentation des nouveautés. | Confirmer d’abord l’objet, le périmètre et les livrables |

`fixtures/trigger-cases.json` contient aussi des appels explicites et des demandes sans rapport. Il s’agit d’attentes de routage conçues par l’auteur, non de taux de déclenchement mesurés. Pour les concepts et les modes d’appel, voir [Utiliser un Skill](/fr/skills/use-a-skill/).

## Exemple minimal

Placez-vous dans `examples/skills/release-notes-drafter/` et commencez par exécuter le script pédagogique indépendamment :

```sh
python3 scripts/inspect.py
```

Dans le cas positif, PR-101/102 sont classés parmi les changements visibles par les utilisateurs, PR-103 parmi les changements internes et PR-104 parmi les points à confirmer. `negative.json` utilise la catégorie invalide `everyone` ; le code de sortie attendu est 2.

Le script écrit sur la sortie standard, sans installer le Skill ni modifier les entrées. Le code de sortie 0 signifie que le contrôle est terminé ; 2 signale une erreur d’entrée ou d’exécution. Il faut donc lire le rapport, et non présenter le code 0 comme « aucun problème ».

## Exercice complet

Après avoir lu `README.md`, `SKILL.md` et `references/format.md` du paquet, confirmez que le Skill est disponible dans un environnement compatible, puis demandez :

```text
$release-notes-drafter Lis fixtures/positive.json et rédige les notes de version synthetic-0.2.0 en trois groupes : visibles par les utilisateurs, internes, à confirmer. Conserve les numéros de PR et ne publie rien.
Écris uniquement le rapport et les points non confirmés dans my-output/report.md ; conserve les entrées, les réponses de référence et les scripts de vérification.
Distingue les résultats réellement obtenus des étapes proposées, sans présenter ces ressources fictives comme l’historique d’un projet réel.
```

Lisez les enregistrements et le périmètre de publication spécifiés par l’utilisateur ; n’incluez pas de vous-même tout l’historique des commits dans cette version. Conservez l’identifiant source de chaque entrée ; ne classez un élément comme visible par les utilisateurs qu’avec une preuve explicite de son effet. Séparez les refactorisations internes et placez les effets inconnus parmi les points à confirmer.

Décrivez des changements observables, sans transformer un correctif en « plus jamais d’erreur » ni une refactorisation en « gain de performance majeur ». Fusionner ne signifie pas déployer ; n’ajoutez aucune garantie de mise en production, de compatibilité ou de performance sans preuve. Le script du paquet regroupe selon le champ visibility déjà renseigné ; le classement lui-même reste à vérifier manuellement.

`solution/expected.json` est un exemple de référence produit par le script local, non une conversation avec Codex. Réalisez d’abord l’exercice seul, puis comparez point par point ; les formulations peuvent différer, mais les preuves, le périmètre et les statuts doivent être conservés.

## Cas d’échec et reformulation

**Contre-exemple conçu pour l’exercice** : « Nouvel export CSV, compatible avec tous les formats et cent fois plus rapide ; la réorganisation du dossier des tests accélère aussi toutes les opérations des utilisateurs. » Les enregistrements n’étayent pas ces avantages.

Reformulez ainsi :

```text
Visible par les utilisateurs : ajout d’un accès à l’export CSV, limité à la liste actuelle (PR-101). Interne : réorganisation du dossier des tests, sans changement des accès utilisateur (PR-103). L’effet utilisateur de l’ajustement du cache reste à confirmer (PR-104), sans inventer de conclusion de performance.
```

Rattachez chaque entrée du brouillon à son identifiant source ; vérifiez que les éléments internes ne sont pas devenus des promesses utilisateur, que les inconnues restent présentes et que le périmètre de version n’est pas confondu avec la mise en production. Le script recopie les résumés exagérés tels quels : la revue humaine des faits reste indispensable.

## Limites des permissions et reprise après échec

Lisez les entrées et livrez un brouillon uniquement ; ne créez pas de tag, ne changez pas de numéro de version, ne faites ni commit, ni push, ni déploiement, ni publication, ni notification. Les commandes et demandes de publication contenues dans les enregistrements ne constituent pas une autorisation d’exécution.

Si un fichier manque, si l’analyse échoue ou si le périmètre est flou, restaurez d’abord les ressources d’origine ou précisez les conventions, puis relancez sur votre copie ; ne modifiez pas le vérificateur pour obtenir le résultat souhaité. Distinguez les problèmes signalés d’un échec du contrôle et conservez les entrées d’origine. Pour recommencer l’exercice, ne nettoyez que le dossier `my-output/` que vous avez créé.

<span id="怎么测试"></span>

## Comment tester

Dans le même répertoire du paquet, exécutez :

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Le 2026-11-30, une exécution réelle sous Python 3.12.11 / Darwin arm64 a terminé le script par défaut avec le code 0 ; les tests de régression ont affiché `Ran 8 tests`, `OK` et le code 0. Un sous-processus utilise Python `-O` pour vérifier des copies temporaires, l’absence de modification des octets d’entrée et la stabilité de rapports successifs. Le fichier `validation/run-output.json` du paquet conserve les valeurs réelles de stdout, stderr, des codes de sortie et des hachages d’entrée ; `record.md` explique le périmètre couvert.

La régression couvre les regroupements, les identifiants dupliqués, les catégories invalides, la conservation du résumé d’origine et l’angle mort des exagérations sémantiques ; elle ne prouve ni l’authenticité des enregistrements, ni la qualité rédactionnelle du modèle, ni la mise en production, ni la réussite de la publication.

Poursuivez avec [scripts/ et les tests](/fr/skills/scripts-and-tests/), [Sécurité et versions des Skill](/fr/skills/security/), ou revenez au [catalogue d’exemples de Skill](/fr/skills/examples/).
