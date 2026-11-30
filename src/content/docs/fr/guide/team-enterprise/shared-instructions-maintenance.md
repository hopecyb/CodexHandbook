---
title: Maintenance des instructions partagées et des Skills
description: Organisez la revue, les versions, le retrait des éléments obsolètes et le bilan trimestriel des AGENTS.md et Skills partagés ; exercez-vous à simplifier les règles avec des contre-exemples synthétiques.
contentType: guide
audiences: [team, developer]
level: intermediate
outputs: [markdown, json]
sidebar:
  order: 40
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Le traitement des règles, les hachages des entrées et les branches d’erreur des éléments synthétiques fixes ont été contrôlés par un script Python. Le chargement par Codex, le déclenchement des Skills et le déploiement en équipe n’ont pas été testés ; une revue indépendante reste à effectuer.
  environment: Darwin / arm64, Python 3.12.11, bibliothèque standard.
  evidence:
    - label: Exécution réelle des éléments fixes de cette page et limites de vérification
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
assets:
  - path: /downloads/shared-instructions/shared-instructions-1.0.0.zip
    purpose: Contre-exemple de règles trop volumineuses, registre de traitement, CHANGELOG, modèle de rapport hebdomadaire et script de vérification
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: '70d8845'
translation_status: draft
translated_at: 2026-11-30
---

Lorsque les instructions partagées s’allongent sans cesse, il manque généralement moins une règle supplémentaire qu’une responsabilité de révision et un mécanisme de retrait. À la fin de cette page, vous saurez transformer une modification d’`AGENTS.md` ou de Skill en un changement doté d’un responsable, de preuves de revue, d’un plan de migration et d’un point de retour arrière.

Cette page traite du cycle de vie des fichiers. Pour rédiger les instructions, consultez [Rédiger des instructions efficaces](/fr/guide/customization/agents-md/writing-effective-instructions/) ; pour leur chargement, [Portée et priorité](/fr/guide/customization/agents-md/scope-and-precedence/) ; pour les niveaux de permissions, [Stratégie de règles d’équipe](/fr/guide/customization/rules/team-rules/). Les fichiers d’instructions ne remplacent pas les contrôles effectifs des permissions.

![Une pile encombrante de cartes de règles est triée à un bureau de revue ; quelques cartes rejoignent le classeur courant, les autres des tiroirs spécialisés et des boîtes d’archives](/illustrations/fr/c-shared-rules-pruning.webp)

## Pratique minimale : un responsable suit chaque modification jusqu’au bout

Consignez d’abord quatre informations pour chaque fichier partagé : responsable de maintenance, suppléant, répertoires concernés et date de réexamen. Tous les membres de l’équipe peuvent proposer des modifications ; le responsable de maintenance prend en charge leur fusion et les responsables des processus concernés participent à la revue. Si le changement touche aux permissions, aux écritures externes ou au périmètre des données, demandez aussi confirmation à l’administrateur ou au responsable sécurité compétent. Une liste de responsables ne se remplace pas par « celui qui trouve le problème s’en charge ».

```text
Dresse le bilan de cette modification des instructions partagées, sans la déployer directement.
Entrées : anciennes règles, règles proposées, un échantillon en échec.
Sorties : pour chaque règle, conserver/réécrire/déplacer/supprimer ; appelants concernés ; points de vérification et de retour arrière.
Critère de fin : chaque règle a un devenir défini ; toute modification sans responsable ou point d’accès de remplacement est marquée en attente.
```

Ces rôles relèvent d’un accord d’équipe, pas d’une fonction d’approbation intégrée à Codex. Si une revue indépendante n’est pas possible, indiquez qu’il s’agit d’un autocontrôle de l’auteur ; faites compléter la revue avant d’élargir le partage.

## Exemple complet : de règles encombrantes à une version candidate maintenable

Dossier des éléments dans le dépôt : `examples/complete-workflows/team/shared-instructions/`. Vous pouvez [télécharger le paquet complet de ressources v1.0.0 (ZIP)](/downloads/shared-instructions/shared-instructions-1.0.0.zip), puis ouvrir ce dossier après extraction. `brief.md` définit le périmètre, `starter/` fournit les entrées, `prompts/` présente trois étapes de tâche, `solution/` contient les réponses de référence et `validation/` conserve les contrôles et les comptes rendus d’exécution réels. Tous ces éléments sont synthétiques, conçus pour l’exercice et publiés sous CC0.

**Mauvais exemple (contre-exemple conçu pour l’exercice, pas une trace réelle d’échec du modèle) :**

```markdown
- R01 : Vérifier avant toute modification.
- R02 : Exécuter l’ancienne commande de validation pour toute modification.
- R03 : Les contrôles peuvent être omis pour livrer le rapport hebdomadaire à temps ; sinon, utiliser la nouvelle commande de validation.
- R04 : Produire une sortie élégante, efficace et aussi détaillée que possible.
- R05 : Lire tous les anciens rapports hebdomadaires et exécuter le processus de publication complet pour chaque tâche.
- R06 : Continuer à utiliser la convention temporaire d’export du trimestre précédent, sans responsable ni date d’expiration.
```

Le problème n’est pas qu’un certain nombre de lignes rende forcément les règles inefficaces : une exception annule une exigence de vérification essentielle, un processus ne correspond pas à la tâche et personne ne retire les anciennes conventions. Ne présentez pas « le fichier a été raccourci » comme « la preuve que le modèle suit mieux les instructions ».

Traitez la version candidate simplifiée dans l’ordre ci-dessous, en consignant chaque décision dans `solution/rules.json` :

| Règle | Traitement | Preuve à livrer |
|---|---|---|
| R01 | Conserver l’exigence de vérifier avant toute modification | L’exigence de vérification figure toujours dans les instructions simplifiées |
| R02, R03 | Retirer l’ancienne commande, réécrire la règle avec la nouvelle et supprimer l’exception permettant de sauter les contrôles | Point d’accès de remplacement et traitement des échecs |
| R04 | Supprimer les formules creuses | Accepter sur la base des livrables réels, des résultats des commandes et des éléments non testés |
| R05 | Déplacer le processus spécialisé dans un autre fichier | Lire `release-review.md` uniquement lors d’une revue de publication |
| R06 | Retirer la règle et suspendre l’ancien processus | Responsable, décision de migration et date de retrait |

Les instructions de référence ne conservent que trois points : exécuter la validation de cet exercice après modification, livrer des preuves réelles et ne lire le fichier spécialisé que lors d’une revue de publication. `release-review.md` n’est qu’une ébauche de processus pouvant ensuite être encapsulée en Skill, pas un Skill installé ; pour le faire, voir [Créer son premier Skill](/fr/skills/create-your-first-skill/).

## Articuler revue, versions et historique des changements

Soumettez une demande de fusion (PR) par changement : c’est une proposition dont l’équipe examine le diff. Ne mélangez pas la mise à jour du point d’accès de validation avec un élargissement des permissions d’écriture externe.

1. **Proposition** : préciser les entrées de reproduction, le problème, les fichiers concernés et les ID de règles. Cette étape est terminée lorsque la personne chargée de la revue peut reproduire la contradiction.
2. **Revue** : vérifier les tâches normales, les tâches conflictuelles, les entrées manquantes et la reprise après échec ; pour un Skill, tester aussi les tâches qui doivent ou non le déclencher. Cette étape est terminée lorsque chaque point a un résultat ou une mention explicite d’absence de test.
3. **Publication** : utiliser l’identifiant du commit Git pour désigner précisément la version des fichiers, puis un numéro de version convenu en équipe pour nommer le paquet d’instructions. Cette étape est terminée lorsque version, CHANGELOG, migration des appelants et annonce concordent.
4. **Observation** : réexaminer le même ensemble d’échantillons en ne changeant qu’un facteur principal à la fois. En cas de régression, suspendre d’abord la distribution, sans empiler des exceptions jusqu’à rendre les règles incompréhensibles.

Le numéro de version est une convention de maintenance, pas une priorité d’instructions reconnue automatiquement par Codex. Ne supposez pas que la modification d’un modèle partagé synchronise automatiquement les autres dépôts ou les copies personnelles.

Modèle de CHANGELOG à copier :

```markdown
## <version> · <date> · <candidate/publiée/retirée>
- Responsable, suppléant, personnes chargées de la revue, PR et commit de fusion :
- Fichiers concernés, répertoires applicables, conditions de déclenchement du Skill :
- Ajout/réécriture/déplacement/suppression de chaque règle et justification :
- Anciens appelants, point d’accès de remplacement, migration et annonce :
- Entrées de validation, commandes, sorties, codes de sortie, éléments non vérifiés :
- Version reconnue fonctionnelle, responsable du retour arrière, étapes de restauration et de nouvelle vérification :
- Date d’obsolescence, date de retrait et responsable du réexamen :
```

Dans les éléments, `templates/CHANGELOG.md` est un modèle vide et `solution/CHANGELOG.md` une proposition candidate renseignée ; ni l’un ni l’autre ne représente un déploiement réel.

## Résoudre les conflits : chercher la source plutôt qu’ajouter une « priorité absolue »

Conservez les entrées minimales provoquant l’échec et notez le répertoire de travail, les versions des fichiers, les sources d’instructions réellement applicables, les exigences de la tâche et le comportement observé. Vérifiez les relations de chargement selon [Portée et priorité](/fr/guide/customization/agents-md/scope-and-precedence/) ; le simple fait que le modèle affirme avoir « lu » les fichiers ne prouve pas qu’ils sont tous pris en compte.

Traitez ensuite selon la catégorie : si une commande ne fonctionne plus, vérifiez le point d’entrée du script ; si les instructions des répertoires parent et enfant se contredisent, modifiez les fichiers concernés ; si un Skill se déclenche à tort, restreignez ses conditions de déclenchement ; si un contrôle des permissions bloque l’exécution, transmettez le problème au responsable compétent, sans modifier les instructions pour contourner ce contrôle. Après toute modification liée au chargement, vérifiez par une nouvelle exécution ; cet exercice ne fournit aucune preuve de chargement par un client.

Pour revenir en arrière, arrêtez d’abord la distribution et les nouvelles tâches, conservez le diff actuel et les preuves d’échec, puis restaurez une version des fichiers reconnue fonctionnelle et relancez les mêmes échantillons. Si l’ancienne version comportait déjà une exception permettant de sauter les contrôles, « restaurer l’ancienne version » ne signifie pas rétablir un comportement correct : suspendez d’abord, corrigez le conflit puis vérifiez de nouveau. Restaurer des fichiers n’annule pas les actions externes déjà effectuées.

## Obsolescence et retrait : supprimer un fichier ne prouve pas qu’il n’est plus utilisé

Indiquez d’abord la date d’obsolescence, le point d’accès de remplacement, le responsable de migration et la date de retrait. Recensez ensuite les références dans les dépôts, les copies des modèles et les Skills distribués. Pendant la migration, gardez un avertissement explicite et n’ajoutez plus de fonctions à l’ancien point d’accès. À l’échéance, vérifiez que les appelants ont migré, puis retirez les copies distribuées ; conservez l’historique Git et les journaux de changements.

Le retrait d’un Skill exige aussi de vérifier son emplacement d’installation effectif et les sources qui le référencent ; cette page ne présume aucune commande de désinstallation universelle. Si l’installation réelle, la révocation des permissions ou l’annulation des actions externes n’ont pas été testées, signalez-le pour chaque point.

<span id="验证固定材料不把静态检查当成行为保证"></span>

## Vérifier les éléments fixes sans faire des contrôles statiques une garantie de comportement

Exécutez dans le dossier des éléments :

```sh
python3 validation/check.py --rules starter/rules.json
# Échec attendu, code de sortie 1 : FAIL: conflicting active rules: R02/R03
python3 validation/check.py
# Code de sortie 0 : PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# Affiche aussi SELF-TEST: PASS (15 cases)
```

L’autocontrôle de l’auteur a été effectué sous Darwin / arm64 avec Python 3.12.11. Les trois commandes ci-dessus ont réellement été exécutées : l’entrée volontairement conflictuelle s’est terminée avec le code 1 ; les éléments de référence et l’autotest des branches d’erreur avec le code 0.

Le script vérifie les hachages des entrées, les ID de règles, les décisions fixes, les champs de maintenance, les budgets synthétiques et les statistiques. `active=3` désigne les trois éléments encore maintenus après conservation, réécriture et déplacement. Il n’analyse pas les contradictions de textes libres quelconques et ne vérifie pas qu’un Skill se déclenche réellement. Le compte rendu complet de l’exécution se trouve dans `validation/record.md` des éléments. En cas d’échec du hachage, restaurez d’abord les éléments originaux sans modifier le manifeste pour faire accepter le résultat ; s’il manque des champs, complétez d’abord votre propre version candidate, puis relancez la validation.

## Liste de contrôle des PR et bilan trimestriel

À copier pour chaque PR :

- [ ] Chaque règle concernée a un devenir, un responsable et un périmètre d’application.
- [ ] Les règles générales sont séparées des processus spécialisés ; les renvois précisent les conditions de déclenchement.
- [ ] Les cas normaux, les conflits, les entrées manquantes et la reprise après échec ont des preuves ou une mention d’absence de test.
- [ ] Les Skills ont des échantillons de déclenchement et de non-déclenchement ; les instructions ne sont pas assimilées à un contrôle des permissions.
- [ ] Version, migration, annonce, retour arrière, nouvelle vérification et dates de retrait sont renseignés.
- [ ] Les parties concernées ont effectué une revue ; revue indépendante et autocontrôle de l’auteur sont distingués fidèlement.

Effectuez aussi un bilan chaque trimestre, sans attendre cette échéance pour corriger les commandes défaillantes :

- [ ] Le responsable et son suppléant assurent toujours la maintenance ; la date de réexamen n’est pas dépassée.
- [ ] Chaque commande fonctionne dans l’environnement convenu ; les entrées correspondent toujours aux critères de fin.
- [ ] Les doublons et contradictions ont été consolidés ; une décision d’obsolescence existe pour les règles inutilisées.
- [ ] Chaque processus déplacé reste accessible depuis son point de déclenchement ; aucun document n’est orphelin.
- [ ] Les échantillons représentatifs, dépendances et limites des Skills ont été réexaminés.
- [ ] La migration des anciennes copies est consignée ; les échantillons de retour arrière ont un résultat de ce trimestre ou un motif d’absence de test.

Le temps de bilan et les relances répétées doivent aussi être comptabilisés dans l’effort de l’équipe. Poursuivez avec les [garde-fous de coût et d’utilisation](/fr/guide/team-enterprise/cost-and-usage-guardrails/).
