---
title: "Exemple : signaler uniquement la dérive structurelle entre source chinoise et traduction"
description: "Comparez côte à côte la source chinoise et sa traduction pour repérer les écarts de paragraphes, de liens, de blocs de code et de termes ; le script ne fait que les signaler, sans réécrire la traduction."
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 53
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Le script utilisant la bibliothèque standard et huit tests de régression sur des copies temporaires ont été exécutés ; les exemples de déclenchement sont des attentes conçues pour l’exercice. Le routage automatique, les performances du modèle de bout en bout et le taux de réussite des lecteurs n’ont pas été testés.
  environment: Python 3.12.11 / Darwin arm64 ; ressources fictives locales, sans réseau ni dépendance tierce.
  evidence:
    - label: Commandes réellement exécutées, résultats et périmètre non testé sur cette page
      href: /skills/examples/doc-translation-sync/#怎么测试
assets:
  - path: /downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip
    purpose: Skill de contrôle de la dérive des traductions, exemples positifs et négatifs, scripts et comptes rendus de tests
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: 'c4fdb56'
translation_status: draft
translated_at: 2026-11-30
---
Comparez côte à côte la source chinoise et sa traduction pour repérer les écarts de paragraphes, de liens, de blocs de code et de termes ; le script ne fait que les signaler, sans réécrire la traduction. Après cette lecture, vous pourrez distinguer « le script a terminé ses contrôles » de « les conclusions de la tâche sont fiables », à partir d’une entrée, d’un script en lecture seule et d’un jeu de contre-exemples.

Les ressources du dépôt se trouvent dans `examples/skills/doc-translation-sync/` et comprennent README, SKILL.md, fixtures, scripts, references, solution, validation et une licence CC0. Toutes les données sont fictives. [Télécharger le paquet Skill complet v1.0.0 (ZIP)](/downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip) · [Consulter SKILL.md](/downloads/skills/doc-translation-sync/SKILL.md).

![Un assistant aligne deux colonnes de fiches documentaires, relie les éléments manquants ou décalés et garde son stylo rangé.](/illustrations/fr/f-translation-drift.webp)

## Quand l’utiliser, quand s’en abstenir

| Demande | Traitement attendu |
|---|---|
| Vérifie si la traduction anglaise est à jour par rapport à la source chinoise ; rapporte quatre types d’écarts, sans réécrire. | Déclenchement, limité à l’analyse en lecture seule et au rapport |
| Traduis ce nouvel article en anglais et écrase l’ancien fichier. | Pas d’exécution par ce Skill |
| Aide-moi à synchroniser la documentation. | Confirmer d’abord l’objet, le périmètre et les livrables |

`fixtures/trigger-cases.json` contient aussi des appels explicites et des demandes sans rapport. Il s’agit d’attentes de routage conçues par l’auteur, non de taux de déclenchement mesurés. Pour les concepts et les modes d’appel, voir [Utiliser un Skill](/fr/skills/use-a-skill/).

## Exemple minimal

Placez-vous dans `examples/skills/doc-translation-sync/` et commencez par exécuter le script pédagogique indépendamment :

```sh
python3 scripts/inspect.py
```

Le cas positif présente une structure alignée. `negative.json` fusionne deux paragraphes, modifie un lien et du code, et omet un terme : quatre types de dérive sont attendus, mais le code de sortie reste 0. Il signifie que le contrôle est terminé, et non « aucune dérive ».

Le script écrit sur la sortie standard, sans installer le Skill ni modifier les entrées. Le code de sortie 0 signifie que le contrôle est terminé ; 2 signale une erreur d’entrée ou d’exécution. Il faut donc lire le rapport, et non présenter le code 0 comme « aucun problème ».

## Exercice complet

Après avoir lu `README.md`, `SKILL.md` et `references/format.md` du paquet, confirmez que le Skill est disponible dans un environnement compatible, puis demandez :

```text
$doc-translation-sync Compare la source chinoise, la traduction et le glossaire de fixtures/positive.json ; rapporte les dérives de paragraphes, de liens, de blocs de code et de termes. Conserve les textes d’origine, sans produire de remplacement.
Écris uniquement le rapport et les points non confirmés dans my-output/report.md ; conserve les entrées, les réponses de référence et les scripts de vérification.
Distingue les résultats réellement obtenus des étapes proposées, sans présenter ces ressources fictives comme l’historique d’un projet réel.
```

Confirmez l’appariement entre source et traduction, leurs versions et les conventions terminologiques. Si les entrées ne donnent pas de révision, indiquez qu’elle reste non confirmée ; ne déduisez pas la synchronisation de la date de modification de la traduction. Le script pédagogique compare uniquement les textes fournis.

Listez les écarts de nombre de paragraphes, de cibles et de répétitions des liens, de blocs de code clôturés complets et de présence des termes. Ces écarts sont des éléments à revoir, pas automatiquement des erreurs de traduction ; les liens localisés peuvent différer intentionnellement et un projet réel doit d’abord définir leur correspondance. Le rapport final conserve les identifiants des paires, les règles, les valeurs des deux côtés et les recommandations de revue humaine, sans produire de texte de remplacement.

`solution/expected.json` est un exemple de référence produit par le script local, non une conversation avec Codex. Réalisez d’abord l’exercice seul, puis comparez point par point ; les formulations peuvent différer, mais les preuves, le périmètre et les statuts doivent être conservés.

## Cas d’échec et reformulation

**Contre-exemple conçu pour l’exercice** : « Le nombre de paragraphes est identique, donc la traduction est entièrement synchronisée ; j’ai remplacé automatiquement les liens différents. » Des structures identiques peuvent exprimer des sens opposés, et les liens peuvent avoir été localisés intentionnellement.

Reformulez ainsi :

```text
Sépare le contrôle structurel de la revue sémantique. Liste les cibles des liens des deux côtés et marque-les comme à confirmer, en conservant les entrées. Même avec aligned-structure, une personne doit vérifier les négations, le périmètre, les nombres et la révision source ; ne remplace pas automatiquement le texte.
```

Confirmez pour chaque écart s’il s’agit d’une localisation autorisée ; même sans dérive structurelle, vérifiez les négations, les nombres, les limites et les versions. La présence d’un terme ne prouve pas que chacune de ses traductions est correcte.

## Limites des permissions et reprise après échec

Lisez uniquement les entrées et livrez seulement un rapport d’écarts ; n’écrivez ni dans la source ni dans la traduction, ne révisez pas automatiquement les termes et n’assimilez pas structure identique à traduction correcte. Arrêtez-vous si une entrée manque ou si un bloc de code n’est pas fermé ; un échec d’analyse n’équivaut pas à une absence de dérive.

Si un fichier manque, si l’analyse échoue ou si le périmètre est flou, restaurez d’abord les ressources d’origine ou précisez les conventions, puis relancez sur votre copie ; ne modifiez pas le vérificateur pour obtenir le résultat souhaité. Distinguez les problèmes signalés d’un échec du contrôle et conservez les entrées d’origine. Pour recommencer l’exercice, ne nettoyez que le dossier `my-output/` que vous avez créé.

<span id="怎么测试"></span>

## Comment tester

Dans le même répertoire du paquet, exécutez :

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Le 2026-11-30, une exécution réelle sous Python 3.12.11 / Darwin arm64 a terminé le script par défaut avec le code 0 ; les tests de régression ont affiché `Ran 8 tests`, `OK` et le code 0. Un sous-processus utilise Python `-O` pour vérifier des copies temporaires, l’absence de modification des octets d’entrée et la stabilité de rapports successifs. Le fichier `validation/run-output.json` du paquet conserve les valeurs réelles de stdout, stderr, des codes de sortie et des hachages d’entrée ; `record.md` explique le périmètre couvert.

La régression couvre les quatre types de dérive, les liens répétés, les clôtures de code non fermées et l’angle mort d’un sens opposé qui passe néanmoins le contrôle ; elle ne teste ni la qualité de traduction, ni le déclenchement par un modèle réel, ni toutes les syntaxes Markdown/MDX.

Poursuivez avec [scripts/ et les tests](/fr/skills/scripts-and-tests/), [Sécurité et versions des Skill](/fr/skills/security/), ou revenez au [catalogue d’exemples de Skill](/fr/skills/examples/).
