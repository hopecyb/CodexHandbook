---
caseCategory: team
directoryOrder: 110
contentType: case
title: "Automatiser un rapport quotidien : d’un instantané hors ligne à un rapport vérifiable"
description: "Entraînez-vous à automatiser un rapport quotidien avec des instantanés fictifs de commits, de CI et de PR ; implémentation de référence, données vides, horodatage corrompu, contrôle indépendant et récupération sont inclus."
audiences: [team, developer]
task: daily-report
casePreparation: repository
level: beginner
estimatedMinutes: 75
outputs: [markdown, python]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "L’implémentation Python de référence et le contrôle indépendant ont été exécutés, avec 19 cas CLI et contrôle des hachages d’entrée ; seuls les supports fictifs hors ligne ont été vérifiés, sans connexion à une plateforme réelle, exécution planifiée ou essai par des lecteurs ordinaires."
  environment: "Darwin / arm64, Python 3.12.11 ; bibliothèque standard uniquement, sans réseau ni dépendance tierce."
  evidence:
    - label: Consulter le compte rendu d’exécution de cette page
      href: "#实际运行记录"
prev:
  link: /fr/cases/
  label: "Choisir un exercice pratique"
next:
  link: /fr/skills/examples/automation-skill/
  label: "Formaliser un Skill d’automatisation"
assets:
  - path: /downloads/daily-report/daily-report-1.0.0.zip
    purpose: Instantané hors ligne, script de rapport quotidien de référence, scripts de vérification et cas d’échec
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: '93c71a3'
translation_status: draft
translated_at: 2026-11-30
---

Cette page traite d’une tâche répétitive : compiler chaque jour les commits, l’intégration continue (CI, processus exécutant automatiquement les contrôles) et les pull requests (PR) dans un rapport, sans transformer « aucun enregistrement » en « tout va bien ». Vous saurez ensuite livrer un rapport Markdown précisant ses sources et sa méthode, et faire arrêter explicitement le même script lorsque son entrée est incorrecte.

L’exercice utilise le dépôt fictif `sample-lantern`, sans lire le dépôt actuel du manuel ni demander de compte sur une véritable plateforme. Les 60 à 90 minutes sont une estimation éditoriale, non chronométrée auprès des lecteurs. Savoir exécuter des commandes dans un terminal suffit pour commencer ; l’implémentation de référence nécessite Python 3.10+, sans paquet tiers à installer.

![Trois groupes d’enregistrements traversent un entonnoir muni d’un contrôle pour former un rapport, tandis que les anomalies attendent à l’extérieur pour vérification](/illustrations/fr/a1-daily-report-gate.webp)

## Exemple minimal

Observez d’abord la relation entre une entrée complète et sa sortie, sans chercher immédiatement à programmer une exécution quotidienne. Ouvrez `examples/complete-workflows/team/daily-report/` dans le dépôt ; toutes les commandes suivantes s’exécutent dans ce dossier :

```sh
python3 scripts/generate-daily.py starter/snapshot.json
```

La commande imprime le Markdown sur la sortie standard, c’est-à-dire l’emplacement où le terminal affiche les résultats ; elle n’enregistre pas automatiquement de fichier. Les lignes clés de la sortie normale sont :

```text
提交数：2
运行数：2；成功：1；失败：1；待定：0
开放数：2
```

La CI présente ici un échec, mais le générateur renvoie tout de même le code `0` : il a correctement rapporté l’échec, ce qui ne signifie pas que tous les tests ont réussi. L’entrée, la génération du rapport et les contrôles du projet sont trois niveaux différents ; ne les résumez pas par un même « succès ».

L’exercice ne comprend pas encore de collecteur en temps réel. Un « instantané du dépôt » est ici un fichier JSON contenant les commits, exécutions CI et états de PR visibles à un moment fixé. Il est synthétisé par un script et ne provient pas de `git log`, afin de contrôler à nouveau les mêmes cas limites avec toute copie de la même version du matériel.

## Matériel et contrat de livraison

[Consulter le README du matériel](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/team/daily-report/README.md). Vous pouvez aussi [télécharger le paquet complet de l’exercice v1.0.0 (ZIP)](/downloads/daily-report/daily-report-1.0.0.zip). Ne confondez pas les chemins du dépôt ci-dessous avec des pages du site dans le navigateur.

```text
daily-report/
├── README.md、LICENSE.md、brief.md
├── starter/
│   ├── snapshot.json、data-dictionary.md
│   └── failures/empty.json、bad-timestamp.json
├── prompts/01-explore.md、02-implement.md、03-accept.md
├── scripts/make-fixtures.py、generate-daily.py
├── solution/daily.md、empty.md
└── validation/check.py、input-manifest.json、record.md
```

`brief.md` décrit la tâche ; `starter/` contient les entrées d’origine ; `prompts/` sépare exploration, implémentation et validation ; `solution/` conserve les sorties statiques de référence ; `validation/` contient les contrôles indépendants et les preuves réelles. Le dossier conserve aussi les diffs avant/après édition et les supports d’autocontrôle de restauration, décrits dans le README ; ils ne sont pas nécessaires à l’exécution du rapport.

Pendant l’exercice, écrivez votre implémentation et vos rapports uniquement dans `my-output/`, sans modifier les références. Toutes les entrées de démonstration sont fictives ; la licence figure dans `LICENSE.md`. Il n’est pas nécessaire d’y copier l’historique d’un vrai dépôt, des journaux de travail ou des identifiants de plateforme.

## Exercice complet

### 1. Explorer les entrées et confirmer ce que mesure le « rapport quotidien »

Donnez ce prompt à Codex pour lui faire lire le matériel avant d’écrire du code :

```text
Lis brief.md, starter/data-dictionary.md et starter/snapshot.json.
Ne consulte pas encore scripts ni solution. Liste les chemins d’entrée, les champs, la fenêtre et les ID inclus/exclus.
Distingue le filtrage temporel des commits et de la CI de la méthode d’instantané des PR.
Explique le traitement attendu des tableaux vides, fichiers absents et horodatages incorrects.
Propose les sections de sortie et un tableau des codes de sortie, sans inventer les causes d’échec CI absentes de l’instantané.
```

La fenêtre va de `2026-11-29T09:00:00+08:00` à `2026-11-30T09:00:00+08:00`, heure de Pékin, borne gauche incluse et borne droite exclue : elle inclut l’instant initial, pas l’instant final. Ainsi, un commit situé à la borne supérieure n’est pas compté deux fois entre deux périodes contiguës.

| Données | Règle d’inclusion | Résultat de l’échantillon fixe |
|---|---|---|
| Commits | Horodatage du commit dans la fenêtre | `a100001` et `a100002`, soit 2 enregistrements |
| CI | Horodatage d’exécution dans la fenêtre ; chaque exécution compte séparément | `ci-101` réussie, `ci-102` échouée |
| PR | `state=open` à l’instantané, brouillons inclus | 21 en attente de revue et 22 en brouillon, soit 2 PR |

`a100003` précède le début d’une seconde ; `a100004` tombe exactement à la fin : les deux sont exclus. `ci-100` précède la fenêtre ; son succès ne doit pas remplacer l’échec survenu dans la fenêtre. La PR 20 est fermée et ne figure pas dans la liste des PR ouvertes.

Les PR n’ont pas de champ de date de création : le rapport peut seulement indiquer « actuellement ouvertes », pas « deux nouvelles PR aujourd’hui ». De même, l’instantané CI ne contient ni journaux, ni durée, ni lien avec un commit : n’écrivez pas « le contrôle a échoué à cause d’un problème de qualité du code » ou « ce commit a passé les tests ». Conservez les lacunes des données au lieu de les combler par un récit fluide.

### 2. Transformer la méthode de calcul en programme reproductible

Une fois la méthode confirmée, utilisez `prompts/02-implement.md`. Vous pouvez copier ces exigences essentielles :

```text
Implémente le générateur de rapport dans my-output/generate-daily.py avec la seule bibliothèque standard Python.
Interface : python3 my-output/generate-daily.py starter/snapshot.json.
Valide tous les champs, types, ID uniques et horodatages avec fuseau avant de filtrer sur la fenêtre gauche incluse/droite exclue.
Produis un Markdown à sections fixes sur stdout et les diagnostics sur stderr ; aucun rapport partiel en cas de format incorrect.
Codes de sortie : 0 pour succès, tableaux vides compris ; 1 pour entrée absente ou illisible ;
2 pour erreur d’encodage, JSON, structure ou temps.
Trie de manière stable, conserve les CI failure, les PR en brouillon et les indications de source.
Ne modifie ni les entrées, ni les références, ni le vérificateur ; n’exécute pas git, ne te connecte pas au réseau et n’envoie pas de message.
```

L’implémentation de référence se trouve dans `scripts/generate-daily.py`. Elle ne demande pas au modèle de réinterpréter les données chaque jour : elle confie les règles confirmées à un code déterministe. À entrée strictement identique, les octets de sortie doivent être identiques, pour faciliter les comparaisons et repérer les changements inattendus.

La validation précède le filtrage. Même une donnée corrompue dans un enregistrement hors fenêtre doit produire une erreur de format ; il ne faut pas l’écarter d’abord puis prétendre que les données sont complètes. Les heures doivent inclure un fuseau et être précises à la seconde ; la date doit aussi être valide. Le programme accepte une écriture UTC équivalente, mais ne devine pas « hier à neuf heures » sans fuseau.

Les champs texte doivent être non vides et sur une seule ligne. Les caractères spéciaux Markdown sont échappés pour empêcher qu’un titre devienne accidentellement un lien ou un tableau. Les champs de premier niveau et de chaque ligne doivent correspondre strictement au dictionnaire. Si les champs évoluent, révisez d’abord la version et les tests, au lieu d’ignorer silencieusement les nouveaux champs.

### 3. Comparer au rapport de référence, pas seulement à un total

La référence `solution/daily.md` comprend cinq parties : source et fenêtre, changements, CI, PR ouvertes et actions à suivre. Ces dernières demandent seulement une lecture humaine des journaux de `ci-102` et précisent que l’instantané ne donne pas la cause de l’échec ; elles ne prétendent pas l’avoir localisée ou corrigée.

Enregistrez votre sortie dans un dossier distinct :

```sh
mkdir -p my-output
python3 my-output/generate-daily.py starter/snapshot.json > my-output/daily.md
```

Pour commencer par reproduire la référence, remplacez le programme de la deuxième commande par `scripts/generate-daily.py`. N’écrasez pas `solution/daily.md` : vous confondriez votre résultat avec la référence et perdriez la base de comparaison.

Attention : dans le terminal, `>` crée ou tronque le fichier de sortie avant l’exécution. Même si le générateur ne produit aucun corps partiel, une commande échouée peut laisser un fichier vide. Cette redirection convient donc au dossier d’exercice, mais ne doit pas écraser directement un rapport déjà publié. Dans un vrai processus, contrôlez d’abord le résultat temporaire et le code de sortie, puis faites confirmer humainement le remplacement de la version publiée.

## Contre-exemples et reformulations

### Contre-exemple 1 : des données vides deviennent « tous les tests ont réussi aujourd’hui »

`starter/failures/empty.json` conserve le nom du dépôt et une fenêtre valide, mais ses trois tableaux sont vides. Il s’agit d’une situation d’échec conçue pour l’enseignement, pas d’un dialogue réel avec un modèle. L’entrée est valide : le générateur doit renvoyer `0`, donner trois décomptes nuls et indiquer « aucun enregistrement CI ; aucune réussite des tests n’est déduite ».

```sh
python3 scripts/generate-daily.py starter/failures/empty.json
```

Renvoyer `1` serait incorrect, tout comme recopier les commits et conclusions de tests de la veille pour étoffer le rapport. La première erreur confond « aucune activité » et « entrée absente » ; la seconde fabrique un historique de travail inexistant.

Prompt de recentrage :

```text
Des tableaux vides indiquent seulement que l’instantané actuel ne contient aucun enregistrement ;
ils ne prouvent ni la réussite des tests ni le bon fonctionnement du service.
Conserve la fenêtre d’origine, produis des décomptes nuls et précise l’absence d’enregistrements ; ne réutilise pas ceux de la période précédente.
Laisse l’exhaustivité des entrées à confirmer humainement, sans ajouter de progrès non établis.
```

Pour récupérer, vérifiez d’abord si l’export reflète réellement une absence d’activité. Si les données source manquent, la collecte doit fournir à nouveau le fichier ; le générateur ne doit pas inventer les données. Ne remplacez pas directement `empty.json` par l’instantané d’une autre date pour remplir le rapport.

### Contre-exemple 2 : un horodatage corrompu est deviné comme une heure du matin

`starter/failures/bad-timestamp.json` remplace un horodatage par `昨日九点�`. Le code de sortie attendu est `2`, la sortie standard est vide et la sortie d’erreur est `ERROR format: invalid snapshot`.

```sh
python3 scripts/generate-daily.py starter/failures/bad-timestamp.json
```

Il serait incorrect de supprimer l’enregistrement corrompu pour poursuivre le rapport, ou de deviner l’heure à partir du fuseau actuel de l’ordinateur. Un commit pourrait ainsi franchir la limite de fenêtre sans que le lecteur sache que les données ont été réparées silencieusement.

Prompt de recentrage :

```text
Ne devine pas l’horodatage incorrect et ne le supprime pas ; indique le champ en erreur et arrête la génération.
Retourne à la source pour vérifier encodage, heure d’origine et fuseau, puis fournis un nouveau fichier d’instantané.
Conserve l’échantillon défaillant et les originaux dans le dossier d’exercice ; ne présente pas un échantillon modifié comme l’entrée d’origine.
```

Pour reprendre l’exercice, sélectionnez à nouveau le fichier valide `starter/snapshot.json`. Pour reproduire la génération du matériel, exécutez `python3 scripts/make-fixtures.py --output my-output/regenerated` dans un dossier temporaire. Le script crée trois fichiers sans appeler Git ; ne reconstruisez pas les échantillons d’échec pour masquer une véritable erreur de collecte.

## Méthode de vérification

Donnez `prompts/03-accept.md` à Codex, puis exécutez réellement le contrôle indépendant :

```sh
python3 validation/check.py
python3 validation/check.py --program my-output/generate-daily.py --report my-output/daily.md
```

La première commande contrôle l’implémentation et le résultat de référence fournis ; la seconde contrôle votre implémentation. En cas de réussite, la sortie est `result: PASS (19 CLI cases; fixture regeneration; input hashes unchanged)` avec le code `0`. En cas d’échec, lisez le diagnostic et corrigez uniquement votre implémentation, sans modifier les entrées ni les références pour satisfaire le contrôle.

Le vérificateur n’importe pas les fonctions statistiques du générateur : il contrôle indépendamment les inclusions à partir des listes d’ID des fixtures fixes, puis compare le Markdown complet, les codes de sortie, la sortie d’erreur et les hachages d’entrée. Les 19 cas CLI couvrent notamment les entrées normales, vides, absentes ou corrompues, le mauvais JSON, le mauvais encodage, les ID en double, l’état CI incorrect, le type de brouillon incorrect, la fenêtre invalide, la borne inférieure UTC équivalente et l’échappement de texte.

Contrôlez encore trois faits manuellement : la borne inférieure `a100001` est bien incluse ; la borne supérieure `a100004` est bien exclue ; la PR 22 est un brouillon ouvert, pas une PR fusionnée. Relisez ensuite chaque phrase pour détecter les jugements de charge de travail, causes d’échec ou responsables inventés. Réussir les contrôles sur l’échantillon fixe ne prouve pas que le générateur convient à tout format d’export d’entreprise.

## Récupération après échec

| Symptôme | À vérifier d’abord | Action de récupération |
|---|---|---|
| Sortie `1` | Êtes-vous à la racine de l’exercice et l’entrée est-elle lisible ? | Retrouver l’original et corriger le chemin, sans laisser le modèle recréer des données « approximatives » |
| Sortie `2` | JSON, encodage, types des champs, format temporel | Conserver le fichier incorrect, localiser le problème dans une copie et réexporter depuis la source |
| Tableau vide avec sortie `0` | Absence réelle d’enregistrements et collecte complète ? | Conserver les zéros et l’exhaustivité à confirmer, sans conclure que tout est vert |
| Un enregistrement de trop | La borne supérieure a-t-elle été incluse ? | Corriger le filtrage selon le dictionnaire et relancer les cas limites |
| PR présentée comme nouvelle aujourd’hui | La méthode d’instantané a-t-elle été ignorée ? | Écrire « ouverte au moment de l’instantané », sans inventer de champ temporel |
| Rapport de contrôle absent ou incohérent | Une commande échouée a-t-elle laissé un fichier vide ? | Contrôler d’abord le code de sortie, puis régénérer votre sortie |

Pour revenir au rapport précédent, conservez la dernière version vérifiée, sans la remplacer par un fichier vide ou inachevé. Le générateur de référence ne publie, n’envoie et ne supprime rien ; la récupération de cet exercice concerne principalement vos sorties, pas un système métier.

<span id="实际运行记录"></span>

## Compte rendu d’exécution

Le 2026-11-30, sur Darwin / arm64 avec Python 3.12.11, les commandes suivantes ont réellement été exécutées :

| Commande (dossier de l’exercice) | Résultat |
|---|---|
| `python3 scripts/make-fixtures.py` | `fixtures: 3 written`, sortie `0` |
| `python3 scripts/generate-daily.py starter/snapshot.json` | Identique à `solution/daily.md`, 2 / 2 / 2, sortie `0` |
| `python3 scripts/generate-daily.py starter/failures/empty.json` | Identique à `solution/empty.md`, décomptes nuls, sortie `0` |
| `python3 validation/check.py` | 19 cas réussis, hachages d’entrée inchangés, sortie `0` |

Les commandes complètes, la sortie standard et les erreurs figurent dans `validation/record.md` et `validation/run-output.json` du matériel. Il s’agit d’un autocontrôle local des scripts par l’auteur, et non d’une évaluation de l’exactitude des réponses de Codex ; aucune plateforme réelle, aucun envoi de messages, aucun ordonnanceur ni durée de lecture n’a été testé.

## Conditions de réussite et suite

- Les hachages de l’instantané d’origine sont inchangés ; la sortie précise la fenêtre, les sources et les trois méthodes de comptage.
- Les échantillons normal, vide et corrompu renvoient les codes convenus, sans données devinées ou ajoutées.
- Le rapport complet concorde avec le contrôle indépendant et les trois faits limites sont contrôlés manuellement.
- Les exécutions réelles et les parties non vérifiées sont consignées séparément ; la génération réussie du rapport n’est pas présentée comme un projet entièrement vert.

Une fois le processus stable, utilisez l’[exemple de Skill d’automatisation](/fr/skills/examples/automation-skill/) pour formaliser le contrat d’entrée, le point d’entrée du script, la commande de vérification et la récupération après échec. Un Skill est ici un ensemble d’instructions réutilisables ; il ne rend pas spontanément correctes les données manquantes.

Lorsque vous êtes prêt à planifier l’exécution, poursuivez avec les [tâches planifiées](/fr/skills/automations/scheduled-tasks/) et reconfirmez l’environnement réel, les sources de données, le fuseau, le traitement des échecs et la revue humaine. Ce cas n’a configuré aucune tâche planifiée : démontrez d’abord la fiabilité de l’exécution manuelle, puis décidez comment collecter, enregistrer et publier, pour éviter d’automatiser la même erreur chaque jour.
