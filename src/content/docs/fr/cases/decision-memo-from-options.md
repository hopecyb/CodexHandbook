---
caseCategory: office
directoryOrder: 90
title: Transformer trois options en une note de décision que l’on peut interroger
description: Cette page répond au problème des recommandations qui ne retiennent que les preuves favorables, malgré la lecture de tous les dossiers.
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 40
outputs: [markdown, csv]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: L’implémentation de référence utilisant la bibliothèque standard, la validation indépendante et les cas d’échec conçus pour l’exercice ont été exécutés ; aucun essai auprès des lecteurs, seconde revue humaine ou contrôle visuel dans un navigateur n’a été effectué.
  environment: Darwin arm64 / Python 3.12.11 ; bibliothèque standard hors ligne, sans dépendance à un client Codex particulier.
  evidence:
    - label: Résumé d’exécution de cette page et compte rendu dans les ressources
      href: /cases/decision-memo-from-options/#verification
assets:
  - path: /downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip
    purpose: Dossiers de trois options fictives, note de référence, script de vérification indépendant et contre-exemples
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: '31845b5'
translation_status: draft
translated_at: 2026-11-30
---

Cette page répond au problème des recommandations qui ne retiennent que les preuves favorables, malgré la lecture de tous les dossiers. Vous apprendrez à comparer trois options fictives selon les mêmes critères et à rédiger une note de décision qui conserve les preuves défavorables, les risques et les conditions qui changeraient la recommandation.

Il faut pouvoir fournir les ressources locales à Codex ; la lecture et les contrôles manuels ne nécessitent pas de programmer, mais les scripts de référence du paquet exigent Python 3.10+. La durée indiquée est une estimation éditoriale, sans chronométrage auprès des lecteurs.

![Les preuves de trois options sont placées sur une même balance, tout en conservant les risques de l’option recommandée](/illustrations/fr/b-balanced-evidence.webp)

## Exemple minimal : joindre les preuves défavorables à la recommandation

> Recommandation conditionnelle de B : cette option respecte le budget, le délai et les exigences d’export, tout en permettant une maintenance à tour de rôle ; elle coûte toutefois 1 200 yuans de plus que A et prend 3 jours de plus. Le prix du renouvellement annuel est inconnu et l’export des pièces jointes n’a pas été testé. Aucun paiement avant la validation et la confirmation du devis.

Le but n’est pas de donner une recommandation catégorique, mais de permettre à un collègue de demander : « Quelle source la justifie, et quel changement l’invaliderait ? » Cet exercice porte sur des options fictives de collaboration bureautique, pas sur un conseil d’achat réel.

## Ressources et méthode de comparaison commune

Répertoire des ressources dans le dépôt : `examples/complete-workflows/creator/decision-memo-from-options/`. Les entrées, les textes et le code sont des créations originales fictives, publiées sous CC0 1.0 ; [Télécharger le paquet complet de l’exercice v1.0.0 (ZIP)](/downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip), ou consultez uniquement le [README](/downloads/decision-memo-from-options/README.md).

| Ressource | Usage |
|---|---|
| `input/criteria.md` | Critères impératifs de budget, de délai et d’export ; préférences de permissions et de rotation |
| `input/option-A.md` à `option-C.md` | Trois options dont chaque preuve porte un identifiant stable tel que A-1 |
| `brief.md`, `prompts/` | Périmètre de la tâche et prompts en trois étapes |
| `solution/` | Matrice et note de référence, script à déroulement fixe et modèles |
| `validation/` | Vérifications indépendantes des valeurs et des sources, contre-exemple biaisé, liste de contrôle manuelle et compte rendu |

Les critères impératifs doivent tous être satisfaits : frais fixes de première année ≤2 400 yuans, mise en place ≤7 jours et export CSV disponible. Les préférences, permissions par rôle et maintenance à tour de rôle, ne sont comparées qu’une fois ces critères remplis. N’inventez pas une « note globale de 98 » sans fondement et ne présentez pas les frais fixes de première année comme le coût total à long terme.

## 1. Construire la matrice avant de recommander

```text
Lis brief.md et toutes les ressources de input/, sans consulter solution.
Commence par matrix.csv : option,cost_cny,setup_days,csv_export,eligible,evidence.
Compare les trois options selon les frais fixes de première année, le délai de mise en place et l’export CSV ; évalue les critères impératifs avant les préférences.
Dans evidence, conserve les trois identifiants source de chaque option, séparés par des points-virgules ; utilise yes/no pour eligible.
Place les résultats dans un nouveau dossier my-output/, sans modifier input, solution ni validation.
Pour chaque option, liste les preuves favorables et défavorables ; indique les inconnues sans inventer de score ni de gain d’efficacité.
```

| Option | Frais fixes de première année | Mise en place | Critères impératifs |
|---|---:|---:|---|
| A | 600 yuans | 2 jours | Satisfaits |
| B | 1 800 yuans | 5 jours | Satisfaits |
| C | 3 600 yuans | 10 jours | Budget et délai non respectés |

Les trois options déclarent prendre en charge l’export CSV, mais cette déclaration ne prouve pas que l’intégrité des pièces jointes a été testée. Les références doivent indiquer le fichier et l’identifiant de preuve, par exemple `input/option-B.md，B-3` ; « selon les documents » ne permet pas de remonter à la source.

## 2. Rédiger ensemble recommandation, risques et conditions de suspension

Poursuivez avec `prompts/02-produce.md` du paquet : rédigez `memo.md` avec la recommandation et ses conditions, les avantages et inconvénients des trois options, les arbitrages, les inconnues et les prochaines étapes.

Les permissions et la maintenance à tour de rôle de B répondent aux préférences de ce groupe, sans constituer un gain de productivité mesuré. Le coût faible et la mise en place rapide de A ne doivent pas être omis ; les permissions fines de C ne compensent pas son dépassement de budget et de délai. Conserver les véritables avantages des options non retenues révèle les conditions dont dépend la recommandation.

La réponse de référence demande au rôle A de tester l’export des pièces jointes avant le 2026-06-10, et au rôle B de confirmer le devis de renouvellement avant l’achat ; aucun paiement avant leur achèvement. Si l’export de B échoue, suspendez la recommandation sans supposer que A résoudra forcément le problème ; si le budget passe à 1 000 yuans, B n’est plus admissible et les besoins de permissions doivent aussi être réexaminés pour A.

Le script de référence organise simplement les ressources fixes en une réponse d’exemple ; ce n’est pas un moteur de décision général. Avec d’autres ressources, ne reprenez pas automatiquement la recommandation de B.

## 3. Erreur de recommandation biaisée et reformulation

**Contre-exemple conçu pour l’exercice, pas un dialogue de modèle**, dans `validation/failures/biased-memo.md` :

> Je recommande B. Ses permissions et sa rotation en font le meilleur choix ; A manque de fonctions et C coûte cher. Adopter B améliorera forcément l’efficacité : payez directement.

Ce texte ne se trompe pas sur tous les chiffres ; il écarte les preuves contraires à la recommandation et transforme les inconnues en certitudes. Même avec un tableau comparatif exact, cette note reste inacceptable.

Reformulez : « Recommande B sous conditions, conserve les avantages de A en matière de prix et de rapidité, explicite le prix de renouvellement inconnu et les risques liés aux pièces jointes de B, et ne paie rien avant validation. » Ajouter quelques identifiants source en annexe ne suffit pas si le texte continue à affirmer que B ne comporte aucun risque.

## 4. Vérification et reprise après échec

Dans le répertoire des ressources, exécutez :

```sh
python3 validation/check.py --output my-output
```

Le contrôle indépendant extrait les prix et les délais des sources, réévalue les critères et vérifie la matrice, les identifiants source et les conditions nécessaires. Le test négatif conserve la matrice correcte mais substitue la note biaisée pour confirmer son rejet. **La présence de tous les identifiants ne garantit pas une présentation impartiale** ; le contrôle automatique ne remplace pas la lecture humaine.

- [ ] Chaque fait essentiel peut être retrouvé dans les trois sources, sans bénéfices ni coûts à long terme inventés.
- [ ] Les preuves défavorables à l’option recommandée et les avantages des options écartées sont conservés.
- [ ] L’écart de coût vaut 1 800 − 600 = 1 200 yuans ; l’écart de délai vaut 5 − 2 = 3 jours.
- [ ] Les inconnues, les responsables de leur confirmation, les échéances et les conditions de suspension sont présents.
- [ ] Effectuer une lecture à contre-courant : si je voulais m’opposer à B, le texte me fournirait-il fidèlement les preuves ?

Si les critères changent, conservez d’abord l’ancienne matrice et réévaluez l’admissibilité, sans modifier seulement la phrase de recommandation. Si les sources se contredisent, listez les conflits et suspendez toute recommandation ferme ; si la validation échoue, corrigez uniquement `my-output/`, sans modifier les ressources d’origine pour les faire correspondre à la conclusion. Poursuivez avec [Vérifier les résultats](/fr/guide/quality/), ou revenez aux [cas pratiques](/fr/cases/).

<a id="verification"></a>

## Compte rendu d’exécution et périmètre

Le 2026-11-30, l’auteur a exécuté sous Darwin arm64 / Python 3.12.11 l’implémentation de référence, `python3 validation/check.py` et `python3 validation/test_failures.py`, tous avec le code de sortie 0. Sortie du contrôle indépendant :

```text
CHECK PASS: A/B eligible; C excluded; evidence IDs and conditions present
```

Dans les cas d’échec, les sous-commandes de validation ou d’exécution ont renvoyé le code 1 attendu ; le script de test a confirmé ces refus et s’est terminé avec le code 0. Les commandes complètes, les sorties littérales et les codes figurent dans `validation/record.md` des ressources. Les SHA-256 des entrées figurent dans `validation/input-manifest.json`.

Aucune compilation du site, tâche dans un client réel ou mesure de durée auprès des lecteurs n’a été effectuée ; le rendu visuel des graphiques, les jugements en langue naturelle et les illustrations restent à valider manuellement. La réussite des scripts ne couvre que les ressources fixes et la structure convenue de cet exercice.
