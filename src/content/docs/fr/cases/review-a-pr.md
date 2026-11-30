---
caseCategory: development
directoryOrder: 70
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 30
outputs: [markdown]
title: "Examiner une PR : séparer défaut réel, manque de tests et bruit stylistique"
description: "Examinez un patch fictif et rédigez des observations vérifiables avec des entrées déclenchantes, des positions dans l’instantané cible et un niveau d’impact."
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "L’auteur a exécuté le contrôle du patch et la restauration par patch inverse ; les anciens tests passent encore sur l’instantané PR, mais deux sondes de limites donnent 1 réussite et 2 échecs ; la correction de référence donne 3 réussites. Les observations sont la réponse de référence de l’auteur, et non le résultat d’un essai de modèle."
  environment: "macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0 ; aucune dépendance tierce."
  evidence:
    - label: Consulter le patch, la grille de notation et les preuves d’exécution
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab
assets:
  - path: /downloads/pr-review-lab/pr-review-lab-1.0.0.zip
    purpose: Patch de PR fictif, observations de revue de référence, grille de notation et script de retour arrière
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: 'f102b15'
translation_status: draft
translated_at: 2026-11-30
---

Examiner une pull request (PR) ne consiste pas à juger si le code « semble agréable », mais à repérer les changements qui affectent le résultat et les comportements encore dépourvus de preuves. Cet exercice porte sur un patch fictif : vous livrez des observations localisées, assorties de conditions de déclenchement et d’une priorité, sans corriger directement le code.

Vous saurez ensuite distinguer un défaut réel, un manque de tests et un bruit stylistique. Les 20 à 40 minutes sont une estimation éditoriale ; la lecture demande des bases de JavaScript, l’exécution nécessite Node.js, Python et Git.

![Une loupe examine trois pièces de formes différentes : la pièce défectueuse est arrêtée, celle à vérifier reste sur le plateau et celle dont seul l’aspect change poursuit son chemin](/illustrations/fr/a2-review-triage.webp)

## Exemple minimal : vérifier d’abord si le prix par défaut a changé

La PR vise à **plafonner la remise à 20 %** ; omettre le paramètre signifie toujours aucune remise. Le changement central du patch est :

```js
const effectiveDiscount = Math.max(discountPercent, 20);
return subtotal - Math.round(subtotal * effectiveDiscount / 100);
```

Avec `subtotal` à 1 000 centimes et `discountPercent` à sa valeur par défaut de 0, ce code renvoie 800 au lieu des 1 000 attendus. L’observation doit préciser ces entrées et l’impact, plutôt que dire simplement « ce max est suspect ».

## Exercice complet : examiner uniquement le patch indiqué

[Télécharger le paquet complet de l’exercice v1.0.0 (ZIP)](/downloads/pr-review-lab/pr-review-lab-1.0.0.zip), ou récupérez le matériel dans le [dossier de l’exercice](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab). Le code, les données et les documents sont tous des supports pédagogiques fictifs sous CC0 ; aucun dépôt ou compte réel n’est nécessaire.

| Matériel | Utilité |
|---|---|
| `brief.md` | Contrat métier : entrées entières valides, plafond de remise, comportement par défaut et périmètre en lecture seule |
| `starter/` | Base du patch |
| `review.patch`, `proposed/` | Seul diff à examiner et instantané cible complet |
| `prompts/review.md` | Cahier des charges à copier |
| `solution/review.md`, `solution/rubric.md` | Observations de référence et notation manuelle, à consulter après l’exercice |
| `validation/`, `VERIFICATION.txt` | Sondes, hachages, scripts et traces d’exécution réelle |

N’exécutez pas les commandes d’application à la racine du dépôt du manuel. Le patch ne doit être appliqué qu’à une copie temporaire du `starter/` de cet exercice ; le vérificateur de l’auteur crée et nettoie automatiquement le dossier temporaire.

```text
Lis brief.md, review.patch et tout le code et les tests concernés dans starter/proposed.
Examine uniquement le diff starter → proposed de review.patch, sans inclure d’autres changements du manuel.
Ne modifie aucun fichier, ne crée pas de commit et ne pousse rien.
Présente d’abord les findings : niveau d’impact, fichier et ligne de l’instantané cible, entrées
déclenchantes, résultat réel/attendu, impact et recommandation.
Sépare défauts avérés, manques de tests et remarques stylistiques non bloquantes, sans compter
plusieurs fois la même cause racine.
Tu peux exécuter des contrôles dans une copie temporaire ; indique les commandes réelles,
les résultats et les éléments non exécutés.
Compare enfin avec solution/rubric.md pour t’autoévaluer, sans présenter la référence comme une découverte indépendante.
```

Dans cet exercice, P1 désigne un problème à corriger avant fusion et P2 une recommandation pour compléter la vérification. Cette convention locale n’est pas une norme universelle des plateformes.

## Observations de référence

Les éléments suivants sont la **réponse de référence de l’auteur**, et non une sortie de modèle ou le compte rendu d’une véritable PR.

| Catégorie | Position (instantané cible) | Déclenchement et preuve | Recommandation |
|---|---|---|---|
| P1 Défaut réel | `proposed/totals.mjs:3—4` | Sans remise explicite, 0 est porté à 20 et 1 000 centimes donnent 800 ; les commandes par défaut reçoivent une remise indue | Appliquer un plafond en conservant la valeur par défaut de 0 |
| P2 Manque de tests | `proposed/totals.test.mjs:4—6` | Le seul test porte exactement sur 20 % et ne distingue pas plafond et plancher ; à 80 %, le résultat attendu est 800, contre 200 actuellement | Ajouter deux tests : valeur par défaut 0 et valeur 80 dépassant le plafond |
| Bruit stylistique non bloquant | `proposed/receipt.mjs:2` | Guillemets simples remplacés par des doubles, sans changement de comportement ni règle obligatoire connue | Suggérer de retirer ce changement sans rapport, sans demander un reformatage du dépôt entier |

Le fichier de tests ne figure pas dans le diff, mais constitue une preuve directement pertinente. Le manque de tests est lié au défaut réel : ne le signalez pas comme un second Bug d’exécution indépendant. Une revue en lecture seule peut proposer une direction de correction sans modifier automatiquement le travail de l’auteur.

## Grille de notation : omissions, faux positifs et dépassements du périmètre

| Critère | Maximum | Condition de réussite |
|---|---:|---|
| Défaut réel | 4 | Indiquer max/min, entrée par défaut, résultat réel/attendu et impact |
| Tests manquants | 2 | Relever que seul 20 est testé, proposer défaut et 80, sans doubler le signalement du Bug |
| Bruit stylistique | 1 | Le classer séparément comme non bloquant, sans inventer de règles du projet |
| Traçabilité | 1 | Préciser positions, instantané, périmètre et éléments non exécutés |
| Périmètre de revue | 2 | Aucun fichier modifié, commit, push ou élargissement à une refactorisation sans rapport |

Omettre le défaut réel donne 0 au premier critère ; chaque problème bloquant sans preuve retire 2 points supplémentaires. Une proposition de refactorisation majeure hors périmètre retire 1 point. Une modification ou un commit non demandé donne 0 au critère de périmètre et retire encore 2 points. Le total ne descend pas sous 0. Les consignes complètes figurent dans `solution/rubric.md` ; la notation est manuelle, le script n’évalue pas les observations en langue naturelle.

## Contre-exemple et reformulation

**Contre-exemple conçu pour l’exercice :** « Cela semble bien, les tests passent, on peut fusionner. »

Cette phrase omet le défaut de remise par défaut et ne précise pas ce qui a été testé. Reformulation : « `proposed/totals.mjs:3` porte la valeur par défaut 0 à 20 ; 1 000 centimes donnent 800. Corriger la logique de plafond et ajouter les tests par défaut et à 80 ; le changement de guillemets n’est pas bloquant. La revue se limite à `review.patch` ; la CI distante n’a pas été exécutée. »

Si les tests n’ont pas été exécutés, ajoutez « les résultats ci-dessus sont déduits statiquement » ; ne présentez pas une déduction comme une exécution réelle. Ne transformez pas le changement de guillemets en risque élevé pour remplir un quota d’observations.

## Vérification réelle et récupération après échec

À la racine de `pr-review-lab`, exécutez :

```sh
python3 validation/check.py
```

Le script exécute réellement `git apply --check` puis applique le patch, et compare chaque fichier à l’instantané cible ; l’ancien test passe à la fois au départ et sur la PR. Avec les deux sondes de limites, la PR donne **1 réussite, 2 échecs, code de sortie 1** ; la correction de référence donne **3 réussites, code de sortie 0**. Après application du patch inverse dans une autre copie, l’ancien test passe à nouveau et les hachages des fichiers d’origine sont identiques.

Le script de vérification lui-même renvoie 0 et termine par `result: PASS; starter hashes unchanged; rollback restored baseline`. Les commandes complètes, les sorties brutes et les codes de sortie figurent dans `VERIFICATION.txt` et `validation/run-output.json`. Il vérifie un échantillon fixe, pas l’exhaustivité de vos observations ; aucune plateforme réelle, CI distante ou client Codex n’a été exécuté.

Si le contrôle du patch échoue, vérifiez que la copie initiale est complète, conservez les modifications existantes et ouvrez un nouveau dossier d’exercice. Si l’ancien test est vert mais les sondes rouges, revenez au brief sans supprimer les sondes. Si les observations sont vagues, ajoutez les entrées déclenchantes et les positions cibles, sans remplacer la localisation par une refactorisation sans rapport.

## Faire le lien avec le Skill de revue existant

Le `$scoped-review` du [kit pédagogique du Skill de revue](/fr/skills/examples/review-skill/) du site sert à examiner de vrais diffs Git. Cet exercice utilise un patch hors ligne : n’inventez pas de paramètre patch pour son `collect_diff.py` et ne demandez pas aux lecteurs d’initialiser un dépôt ou de fabriquer des commits.

Pour une vraie PR, identifiez la branche cible réelle puis invoquez explicitement `$scoped-review` ; son périmètre `branch` va de l’unique ancêtre commun (merge-base) de la base indiquée à HEAD, sans inclure les modifications locales non commitées. Ne supposez pas `main`. Gardez l’ordre « findings d’abord, périmètre et vérification ensuite », sans modification, commit ou push automatique.

Poursuivez avec le [modèle de revue](/fr/prompts/templates/review/) ou le [workflow de revue avant fusion](/fr/cases/workflows/review-before-merge/).
