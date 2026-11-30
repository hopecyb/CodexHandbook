---
caseCategory: team
directoryOrder: 115
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 40
outputs: [code, tests, markdown]
title: "Coordonner plusieurs Agents : répartir et réunir le travail sur trois fichiers"
description: "Entraînez-vous sur un projet fictif de traitement de libellés à définir des périmètres de fichiers indépendants, vérifier chaque livraison, contrôler l’intégration et résoudre les conflits."
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "L’auteur a exécuté les échantillons fixes : 4 échecs au départ, 4 réussites après la modification de référence, 4 échecs après restauration par patch inverse ; un conflit de patch sur le même fichier a été rejeté, puis les 4 tests ont réussi après récupération. La répartition parallèle entre modèles n’a pas été testée."
  environment: "macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0 ; aucune dépendance tierce."
  evidence:
    - label: Consulter le code de l’exercice et les comptes rendus d’exécution
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split
assets:
  - path: /downloads/multi-agent-split/multi-agent-split-1.0.0.zip
    purpose: Projet fictif réparti sur trois fichiers, modèle de répartition, exemples de conflits et script de retour arrière
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: '65444d2'
translation_status: draft
translated_at: 2026-11-30
---

Trois exécutants qui annoncent chacun « terminé » ne garantissent pas un ensemble fonctionnel. Cet exercice utilise un projet fictif de traitement de libellés composé de trois fichiers pour répartir les modifications sans chevauchement, puis réunir les résultats selon un même contrat de validation.

Vous saurez ensuite rédiger un tableau de répartition précisant les fichiers autorisés et les commandes de validation, et gérer le conflit de deux Agents modifiant la même ligne. Les 30 à 45 minutes sont une estimation éditoriale ; vous devez savoir copier des fichiers et exécuter Node.js et Python. Une personne peut d’abord simuler les rôles successivement, sans dépendre de la répartition automatique d’un client.

![Des pièces sont contrôlées sur trois voies de travail indépendantes avant de rejoindre une même table d’assemblage](/illustrations/fr/a2-parallel-lanes.webp)

## Commencer par une tâche minimale

[Télécharger le paquet complet de l’exercice v1.0.0 (ZIP)](/downloads/multi-agent-split/multi-agent-split-1.0.0.zip), ou récupérez tous les fichiers du [dossier de l’exercice](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split), puis exécutez ces commandes Bash dans ce dossier. Si `work/` existe déjà, conservez les traces et utilisez une nouvelle copie de l’exercice, sans écraser le travail existant.

```sh
test ! -e work && cp -R starter work
cp validation/*.test.mjs work/
node --test work/normalize.test.mjs
```

Au départ, la dernière commande **doit échouer**. Demandez d’abord à un exécutant de corriger uniquement `work/normalize.mjs` ; lorsque ce même test réussit, passez à la répartition entre trois personnes. Le résultat vert de la solution de référence ne constitue pas une preuve de votre propre réussite.

## Exercice complet : figer les interfaces avant de paralléliser

Le projet nettoie `[' B ', 'a', 'b', ' ']` en `['b', 'a', 'b']`, puis compte et trie les éléments pour produire deux lignes : `a: 1` et `b: 2`. Les doublons doivent être conservés, sinon le décompte perd une occurrence. L’entrée se limite aux lettres ASCII et aux espaces ; il ne s’agit pas de données de production.

Le matériel comprend `brief.md`, `starter/`, `prompts/`, `solution/`, `failures/` et `validation/`, entièrement sous CC0. Lisez d’abord le brief ensemble pour figer l’interface « tableau → objet de comptage → chaîne », puis commencez les modifications.

| Responsable | Seul fichier modifiable | Commande de validation indépendante (racine de l’exercice) | Résultat attendu |
|---|---|---|---|
| A | `work/normalize.mjs` | `node --test work/normalize.test.mjs` | Supprimer les éléments vides, passer en minuscules, conserver les doublons ; 1 réussite |
| B | `work/summarize.mjs` | `node --test work/summarize.test.mjs` | Cumuler les occurrences ; 1 réussite |
| C | `work/format.mjs` | `node --test work/format.test.mjs` | Trier et produire la sortie ; 1 réussite |
| Responsable de l’intégration | Recevoir ces livraisons fichier par fichier | `node --test work/*.test.mjs` | Réussite des 3 tests de modules et du test d’intégration |

Le modèle se trouve dans `prompts/split-template.md`. Pour une tâche réelle, précisez la base commune, les dépendances en lecture seule, les conditions de blocage et la validation ; évitez les périmètres vagues comme « responsable du backend ». Le responsable de l’intégration copie les tests à l’avance ; aucun des trois exécutants ne les modifie.

### Sous-tâche A : nettoyage

```text
Lis brief.md et validation/normalize.test.mjs, sans consulter solution.
Modifie uniquement work/normalize.mjs : enlève les espaces aux extrémités, passe en minuscules,
supprime les éléments vides et conserve les doublons.
Garde l’interface ; autres fichiers en lecture seule. Ne modifie pas les tests, n’ajoute pas
 de dépendances, ne crée pas de commit et ne pousse rien.
Exécute node --test work/normalize.test.mjs.
Livre le diff de ce fichier, la sortie réelle, le code de sortie et les points non vérifiés ;
en cas de conflit de périmètre, arrête-toi et signale-le.
```

### Sous-tâche B : comptage

```text
Lis brief.md et validation/summarize.test.mjs, sans consulter solution.
Modifie uniquement work/summarize.mjs : cumule les libellés répétés ; un tableau vide renvoie un objet vide.
Garde l’interface ; autres fichiers en lecture seule. Ne modifie pas les tests, n’ajoute pas
 de dépendances, ne crée pas de commit et ne pousse rien.
Exécute node --test work/summarize.test.mjs.
Livre le diff de ce fichier, la sortie réelle, le code de sortie et les points non vérifiés ;
en cas de conflit d’interface, arrête-toi et signale-le.
```

### Sous-tâche C : formatage

```text
Lis brief.md et validation/format.test.mjs, sans consulter solution.
Modifie uniquement work/format.mjs : produis tag: count par ordre ASCII croissant des libellés,
avec un saut de ligne entre les éléments. Un objet vide produit une chaîne vide.
Garde l’interface ; autres fichiers en lecture seule. Ne modifie pas les tests, n’ajoute pas
 de dépendances, ne crée pas de commit et ne pousse rien.
Exécute node --test work/format.test.mjs.
Livre le diff de ce fichier, la sortie réelle, le code de sortie et les points non vérifiés ;
en cas de conflit de périmètre, arrête-toi et signale-le.
```

Les trois prompts fournis peuvent être copiés séparément. Si une interface doit changer, le responsable de l’intégration arrête les tâches concernées, met à jour le contrat commun puis redistribue le travail, au lieu de laisser chacun adapter une interface différente.

## Liste de contrôle avant la fusion

- [ ] Chaque livraison repose sur le même hachage des originaux et contient uniquement son propre fichier.
- [ ] Les interfaces des trois modules et la sémantique des doublons n’ont pas changé.
- [ ] Chaque livraison fournit ses commandes, ses sorties réelles et ses points non vérifiés.
- [ ] La copie d’intégration reçoit les livraisons fichier par fichier, sans remplacement de dossier écrasant le travail d’autrui.
- [ ] Les 4 tests ont été exécutés dans la copie d’intégration ; trois résultats verts isolés ne suffisent pas à conclure.
- [ ] Le diff a été lu manuellement : aucun test supprimé ou modifié, aucune dépendance ajoutée ni aucun formatage sans rapport.

## Exemple d’échec : deux Agents modifient le même fichier

**Contre-exemple conçu pour l’exercice, et non dialogue réel avec un modèle.** `failures/agent-a.patch` conserve les doublons ; `agent-b.patch` ajoute une déduplication sur la même ligne. Les deux pensent avoir terminé le « nettoyage », mais B rompt le contrat de comptage.

Le script de l’auteur a réellement appliqué A dans une copie temporaire, puis vérifié B avec `git apply --check`, qui a renvoyé le code 1. B s’applique sur la base d’origine, ce qui montre que l’échec vient du changement de base de livraison. Même une fusion textuelle réussie ne prouve pas la justesse métier.

Étapes de récupération :

1. Arrêtez les écritures sur ce fichier et conservez les deux patchs ainsi que la sortie d’échec.
2. Confirmez dans le brief que les doublons doivent être conservés et attribuez le fichier exclusivement à A.
3. Dans une nouvelle copie initiale, recevez A ainsi que les résultats de comptage et de formatage initialement confiés à B/C ; rejetez le patch de déduplication.
4. Exécutez le test d’intégration, vérifiez que `b` compte toujours 2 occurrences et consignez la décision avant de poursuivre l’intégration.

Remplacez le mauvais prompt « Optimisez ce dossier ensemble, le premier qui termine écrase les fichiers » par : « Chacun ne dispose que d’un fichier modifiable ; tout conflit d’interface partagée revient au responsable de l’intégration, sans écrasement autonome. »

## Vérification et récupération après échec

À la racine de l’exercice, exécutez :

```sh
python3 validation/check.py
```

Résultats réellement observés : 4 échecs au départ → 4 réussites après modification → 4 échecs après restauration dans une autre copie ; contrôle de conflit avec code 1 → 4 réussites après rétablissement de la sémantique retenue. Le script lui-même renvoie 0 et termine par `result: PASS; starter hashes unchanged; rollback restored baseline`.

Les traces se trouvent dans `VERIFICATION.txt` et `validation/run-output.json` ; les hachages des originaux dans `validation/input-manifest.json`. Cet autocontrôle sur échantillon fixe ne prouve pas que trois modèles ont réellement travaillé en parallèle et ne contrôle pas votre `work/` ; exécutez toujours les tests de modules et d’intégration indiqués plus haut sur votre livraison.

Si les tests unitaires sont verts mais l’intégration rouge, contrôlez les interfaces et la sémantique des doublons. Si le contrôle d’un patch échoue, vérifiez la base commune sans forcer son application. Si les tests sont introuvables, vérifiez le dossier courant et les chemins de copie. Pour récupérer, conservez le travail existant et repartez dans une nouvelle copie ; ne faites pas disparaître les échecs en modifiant les tests.

Pour les points d’entrée et les concepts de répartition, lisez le [guide des Subagents](/fr/guide/agent-work/subagents/) ; pour pérenniser cette organisation, consultez le [workflow de coordination multi-Agent](/fr/cases/workflows/multi-agent-coordination/). Cette page traite uniquement de la livraison et de la validation de cet exercice.
