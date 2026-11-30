---
caseCategory: office
directoryOrder: 80
title: Prévisualiser avant de ranger des documents en lot
description: Cette page explique comment harmoniser des documents aux noms, formats et champs disparates sans perdre les originaux.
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
      href: /cases/batch-clean-documents/#verification
assets:
  - path: /downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip
    purpose: Documents fictifs désordonnés, scripts de prévisualisation et d’annulation, résultats de référence et cas d’échec
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
source_revision: '03b75ef'
translation_status: draft
translated_at: 2026-11-30
---

Cette page explique comment harmoniser des documents aux noms, formats et champs disparates sans perdre les originaux. Vous apprendrez à examiner d’abord un aperçu, puis à transformer trois documents fictifs en texte brut en copies normalisées et en un tableau de champs, et à annuler les résultats générés pour cette opération.

Il faut pouvoir fournir les ressources locales à Codex ; la lecture et les contrôles manuels ne nécessitent pas de programmer, mais les scripts de référence du paquet exigent Python 3.10+. La durée indiquée est une estimation éditoriale, sans chronométrage auprès des lecteurs.

![Des documents en désordre passent d’abord par une étape de prévisualisation, puis deviennent des copies ordonnées ; les originaux restent dans un plateau séparé](/illustrations/fr/b-document-preview-gate.webp)

## Différence avec l’exercice « Ranger des fichiers »

L’exercice [Ranger des fichiers : que faire en cas de noms identiques ?](/fr/guide/context/file-and-folder-context/#organize-files) porte sur le contexte des répertoires et les conflits de noms. Ici, il ne s’agit plus de déplacer des fichiers, mais d’harmoniser les alias de champs, les dates et la structure du texte **à l’intérieur des fichiers**, avec un tableau de champs dont les sources sont traçables.

Le périmètre se limite à trois textes bruts UTF-8, sans styles Word, mise en page PDF ni reconnaissance de documents numérisés. Normaliser les noms de fichiers n’est qu’une partie du livrable ; les txt originaux sont toujours conservés.

## Exemple minimal et ressources

Dans `零散记录 甲.txt`, `日期：2026/06/03` et `主题：选题会` donnent `documents/2026-06-03_DOC-01.md`, et le tableau de champs contient `DOC-01,2026-06-03,选题会,角色甲`. Seuls les espaces en début et fin de texte sont supprimés ; « 确认两篇草稿 » n’est pas reformulé.

Répertoire des ressources dans le dépôt : `examples/complete-workflows/creator/batch-clean-documents/`. Tous les noms de personnes correspondent à des rôles fictifs ; les ressources sont sous CC0 1.0. [Télécharger le paquet complet de l’exercice v1.0.0 (ZIP)](/downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip), ou consultez uniquement le [README](/downloads/batch-clean-documents/README.md).

| Ressource | Contenu |
|---|---|
| `brief.md`, `input/rules.md` | Périmètre des modifications, alias des champs, règles de date et de nommage |
| `input/*.txt` | Trois documents fictifs aux noms et aux deux-points hétérogènes |
| `prompts/` | Lecture, prévisualisation puis exécution, et enfin vérification |
| `solution/clean.py`, `solution/preview.json`, `solution/reference/` | Outil de référence utilisant la bibliothèque standard, aperçu et copies livrables |
| `validation/` | Valeurs attendues indépendantes, hachages des entrées, tests d’échec et de retour arrière, compte rendu |

## 1. Prévisualiser impérativement avant d’exécuter

```text
Lis brief.md, input/rules.md et les trois txt, sans consulter solution.
Liste les noms source et cible, l’identifiant, la date, le titre, la personne responsable et les décisions de traitement du texte.
Normalise les dates en YYYY-MM-DD ; fais correspondre ID/编号, 主题/标题 et 内容/正文 selon les règles.
Produis d’abord preview.json, sans écrire les documents finaux, puis attends que je vérifie les trois correspondances.
Arrête-toi en cas de champ manquant, d’ID dupliqué, de champ inconnu ou de date invalide, sans rien deviner.
Ne touche pas aux originaux ; écris les résultats uniquement dans un nouveau dossier my-output/.
```

Vérifiez manuellement chaque nom cible et chaque date, mais aussi les suppressions ou modifications accidentelles du texte. Un aperçu n’est pas un simple compteur « 3 fichiers seront traités ». Le fichier `prompts/02-produce.md` du paquet demande une pause de confirmation à cet endroit, plutôt qu’une instruction unique qui enchaîne automatiquement aperçu et exécution.

Voici la commande de prévisualisation de l’outil de référence. Exécutez-la dans le répertoire des ressources, avec Python 3.10+ :

```sh
python3 solution/clean.py preview --plan preview.json
```

Elle ne génère aucun document final ; l’aperçu contient le SHA-256 des fichiers source, empreinte servant à détecter une modification des octets, ainsi que tous les champs. Si un aperçu du même nom existe, l’outil refuse de l’écraser ; après vérification, choisissez un autre nom.

## 2. Générer les copies et le tableau de champs après confirmation

Une fois l’aperçu confirmé, lancez séparément :

```sh
python3 solution/clean.py apply --plan preview.json --output my-output
python3 validation/check.py --output my-output
```

Le livrable comprend trois `documents/*.md`, `fields.csv` et `execution.json`. L’outil relit les originaux et compare l’aperçu complet au contenu actuel ; il s’arrête si une entrée a changé ou si l’aperçu a été modifié manuellement. Le répertoire de sortie doit être inexistant ; s’il existe déjà, l’outil ne l’écrase pas et n’ajoute pas automatiquement de suffixe.

Le vérificateur indépendant n’appelle pas la fonction de nettoyage : il utilise trois jeux fixes de valeurs attendues pour vérifier les noms, le texte, les champs et les hachages des originaux. Ouvrez ensuite les trois documents manuellement : identifiant, date et responsable doivent correspondre exactement aux originaux. Un nombre de fichiers correct ne garantit pas un contenu correct.

## 3. Exemple d’erreur et reformulation

**Contre-exemple conçu pour l’exercice** : « Mets tous les documents au même format, écrase les fichiers homonymes et invente un responsable s’il manque. » Cela confond noms identiques et contenus identiques, et fabrique des informations.

Reformulez : « Signale les champs manquants sans inventer de nom ; examine d’abord les trois correspondances ; arrête-toi si le nouveau répertoire existe. Conserve les originaux et harmonise la structure des copies. » Les tests négatifs ont réellement couvert un aperçu périmé, un aperçu modifié, une seconde exécution et une annulation après édition ; il ne s’agit pas d’un dialogue de modèle enregistré.

## 4. Annuler sans perdre les modifications ultérieures

N’annulez que les résultats générés par cette opération et restés inchangés :

```sh
python3 solution/clean.py rollback --output my-output
```

L’annulation supprime **tout le répertoire des livrables de cette opération**, en conservant les originaux ; avant de l’exécuter, vérifiez si les livrables sont encore nécessaires et sauvegardez-en une copie au besoin. L’outil vérifie le manifeste d’exécution, les hachages des fichiers et les fichiers ou répertoires supplémentaires. Si un résultat a été édité, un original modifié ou un fichier ajouté, il refuse la suppression et conserve l’état pour examen humain, sans forcer le nettoyage.

| Symptôme | Étape suivante |
|---|---|
| Entrée modifiée, aperçu périmé | Lire le diff, régénérer sous un nouveau nom d’aperçu et confirmer |
| Sortie déjà existante | Conserver l’ancien répertoire et choisir un nouveau chemin cible vide |
| Champ manquant ou ID dupliqué | Vérifier les ressources d’origine, sans modifier le vérificateur pour le contourner |
| Annulation refusée | Examiner le manifeste d’exécution et les modifications ultérieures, sauvegarder ce qui doit être conservé, puis décider manuellement |

- [ ] Confirmer manuellement les trois lignes de l’aperçu, pas seulement leur nombre.
- [ ] Vérifier chaque correspondance entre les trois documents et le tableau de champs, sans reformulation du texte.
- [ ] Conserver les hachages des entrées et un manifeste d’exécution traçant les sources.
- [ ] Tester les refus et l’annulation sur une copie temporaire ; conserver le répertoire du livrable final.

Poursuivez avec [Vérifier les résultats](/fr/guide/quality/). Le retour arrière de cet exemple repose sur l’absence de modification des originaux ; il ne promet pas de restaurer n’importe quel fichier déjà écrasé.

<a id="verification"></a>

## Compte rendu d’exécution et périmètre

Le 2026-11-30, l’auteur a exécuté sous Darwin arm64 / Python 3.12.11 l’implémentation de référence, `python3 validation/check.py` et `python3 validation/test_failures.py`, tous avec le code de sortie 0. Sortie du contrôle indépendant :

```text
CHECK PASS: 3 names, bodies, fields; input hashes unchanged
```

Dans les cas d’échec, les sous-commandes de validation ou d’exécution ont renvoyé le code 1 attendu ; le script de test a confirmé ces refus et s’est terminé avec le code 0. Les commandes complètes, les sorties littérales et les codes figurent dans `validation/record.md` des ressources. Les SHA-256 des entrées figurent dans `validation/input-manifest.json`.

Aucune compilation du site, tâche dans un client réel ou mesure de durée auprès des lecteurs n’a été effectuée ; le rendu visuel des graphiques, les jugements en langue naturelle et les illustrations restent à valider manuellement. La réussite des scripts ne couvre que les ressources fixes et la structure convenue de cet exercice.
