---
caseCategory: development
casePreparation: repository
level: beginner
directoryOrder: 50
contentType: case
outputs: [code, tests, markdown]
legacyVerification:
  status: "verified"
  products: "CLI / IDE"
  basis: "le code de départ a été vérifié avec un échec attendu sur trois tests ; les trois tests de la solution de référence réussissent. La chaîne de preuves suit le rouge, la cause racine, la correction minimale, le vert, la régression et la révision humaine."
  checkedAt: "2026-08-25"
title: "Cas pratique : corriger un bug avec vérification"
description: Utilisez un bug exécutable de calcul de remise pour reproduire le rouge, localiser la cause racine, effectuer la correction minimale, vérifier le vert, lancer la régression et réviser le diff.
locale: fr
source_locale: zh-CN
source_revision: '7b2fd73'
translation_status: draft
translated_at: '2026-12-22'
---

Travaillez sur votre propre copie du panier fourni dans le dépôt. Reproduisez d’abord l’échec d’un test, puis vérifiez que votre correction fait réussir cette même suite.

## Métadonnées

| Champ | Valeur |
|---|---|
| Public | Développeurs |
| Client | CLI ou IDE avec un dépôt local |
| Durée estimée | 25 à 45 minutes |
| Prérequis | Savoir exécuter une commande Node.js et lire du JavaScript simple |
| Dépendance | Node.js 22.16+ et Git (Git for Windows convient) ; aucun paquet npm |
| Vérification du cas d’origine | [Résultats antérieurs du code de départ et du corrigé](/downloads/developer-path/run-record.json) ; vérifiez votre copie séparément. |

## 1. Objectif et contexte

**Contexte métier :** `calculateTotal` reçoit un pourcentage de remise. Sans remise, le résultat est correct. En revanche, lorsque `10` signifie 10 %, la fonction traite cette valeur comme un ratio à multiplier directement et produit un total négatif.

**Objectif :** localiser l'erreur de calcul, appliquer la correction minimale et prouver que les mêmes tests passent du rouge au vert.

**Critères de réussite :**

- La suite de départ présente de façon fiable un échec : 36 attendu, -360 obtenu.
- Les trois tests réussissent après la correction.
- Seule la conversion du pourcentage change ; l'API du panier n'est pas réécrite.
- Vous savez expliquer pourquoi le vert après correction doit être conservé avec le rouge avant correction.

**Hors périmètre :** bibliothèques de précision monétaire, taxes, conversion de devises, mises à niveau et interface utilisateur.

![Flux de correction de bug avec vérification](/illustrations/fr/flow-bug-fix.webp)

Les deux chemins de retour sont essentiels : l'échec d'un test concerné ramène à la correction minimale ; l'échec de la régression ou de la révision du diff ramène à l'analyse de la cause racine. Ne supprimez jamais une assertion et n'élargissez jamais les modifications uniquement pour obtenir le vert.

<a id="powershell-cart"></a>

## 2. Préparer le matériel

Récupérez le code dans le [répertoire de l’exercice](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix). Si vous êtes à la racine du dépôt, placez-vous dans ce répertoire :

```sh
cd examples/complete-workflows/developer/verified-bug-fix
```

Ouvrez ce répertoire dans Codex : vous devez voir `brief.md` et `starter/`. Toutes les commandes suivantes s’y exécutent. Pour un premier essai, créez une copie de travail. Si le [parcours développeur](/fr/guide/learning-paths/developer/) vous a déjà fait créer `work/`, réutilisez-le sans refaire la copie.

**Bash (macOS / Linux):**

```bash
# Premier essai ; si les dossiers existent déjà, arrêtez-vous et vérifiez le relevé précédent.
if [ ! -e work ] && [ ! -e evidence ]; then
  cp -R starter work && mkdir evidence &&
    git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-before.txt
else
  echo 'work or evidence already exists; keep the previous run'
fi
```

**Windows PowerShell (à faire dans un même terminal):**

```powershell
if ((Test-Path work) -or (Test-Path evidence)) { throw "Keep the previous run; choose a fresh exercise folder." }
Copy-Item -LiteralPath starter -Destination work -Recurse -ErrorAction Stop
New-Item -ItemType Directory -Path evidence -ErrorAction Stop | Out-Null
$original = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
$original.Hash | Set-Content evidence/starter-before.txt
```

| Répertoire | Rôle |
|---|---|
| `starter/` | Code d’origine contenant le bug. Conservez-le intact pour la comparaison. |
| `work/` | Votre copie : reproduisez le bug, corrigez-le et lancez les tests ici. |
| `solution/` | Corrigé de l’auteur, à consulter en dernier. Ses tests ne valident pas votre copie. |

Lisez d’abord `brief.md`. Si `work/` contient déjà des modifications et que vous souhaitez recommencer, prenez une copie neuve de tout l’exercice pour conserver le travail précédent.

<figure class="workshop-illustration">
  <img src="/illustrations/en/powershell-cart.webp" srcset="/illustrations/en/powershell-cart-560.webp 560w, /illustrations/en/powershell-cart.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="La marque d’un panier figure sur un même jeu de fiches de test ; les originaux sont scellés et deux emplacements de test affichent une croix et une coche." loading="lazy" decoding="async">
  <figcaption>Le rouge et le vert doivent tester la même copie de travail ; ne rendez pas le corrigé à la place de votre correction.</figcaption>
</figure>

## 3. Reproduire le rouge

À la racine de l’exercice, testez la copie encore intacte et conservez le bilan d’échec affiché dans le terminal :

**Bash:**

```bash
node --test work/cart.test.js > evidence/red.txt 2>&1
echo "red exit=$?"
cat evidence/red.txt
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/red.txt
"red exit=$LASTEXITCODE"
Get-Content evidence/red.txt
```

Résultat attendu : code de sortie non nul et un échec sur trois tests. La preuve principale ressemble à ceci :

```text
Expected values to be strictly equal:

-360 !== 36
```

Si le test réussit, arrêtez-vous. Vérifiez que vous n’avez pas testé `solution/` et comparez le code et les tests de `work/` à ceux de `starter/`. Avant toute correction, l’échec doit être reproductible.

## 4. Explorer en lecture seule

### Exploration

```text
Ne modifie aucun fichier. Lis :
- brief.md
- work/cart.js
- work/cart.test.js

En six points au maximum, indique :
1. l'entrée qui déclenche l'échec ;
2. les valeurs attendue et obtenue ;
3. la différence entre pourcentage et ratio dans la formule ;
4. l'emplacement exact de la correction minimale ;
5. le comportement public qui doit rester inchangé ;
6. les commandes de vérification à exécuter après la correction.
```

Une explication correcte indique que l'appelant transmet `10` pour représenter 10 %, mais que l'implémentation calcule `subtotal * 10` sans diviser par `100`.

## 5. Planifier et effectuer la correction minimale

```text
Modifie uniquement la conversion du pourcentage dans work/cart.js.
Laisse starter/ et solution/ intacts.
Ne change ni le nom de la fonction, ni ses paramètres, ni les assertions,
ni la structure des fichiers, et n'ajoute aucune dépendance.

Ensuite :
1. exécute node --test work/cart.test.js ;
2. affiche le résumé réel des tests ;
3. explique la ligne modifiée ;
4. ne crée aucun commit et ne pousse rien.
```

Le cœur de la correction est :

```js
const discount = subtotal * (discountPercent / 100);
```

Remplacer la valeur attendue `36` par `-360` ne ferait que réécrire l'attente ; la règle métier resterait incorrecte.

## 6. Vérifier le vert

Toujours à la racine de l’exercice, relancez la commande qui échouait et comparez votre copie à l’original :

**Bash:**

```bash
node --test work/cart.test.js > evidence/green.txt 2>&1
echo "green exit=$?"
cat evidence/green.txt
diff -u starter/cart.js work/cart.js
echo "implementation diff exit=$?"
diff -u starter/cart.test.js work/cart.test.js
echo "test diff exit=$?"
node --test starter/cart.test.js > evidence/original.txt 2>&1
echo "original exit=$?"
git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-after.txt
cmp evidence/starter-before.txt evidence/starter-after.txt && echo 'original unchanged'
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/green.txt
"green exit=$LASTEXITCODE"
Get-Content evidence/green.txt
git --no-pager diff --no-index -- starter/cart.js work/cart.js
"implementation diff exit=$LASTEXITCODE"
git --no-pager diff --no-index -- starter/cart.test.js work/cart.test.js
"test diff exit=$LASTEXITCODE"
node --test starter/cart.test.js *> evidence/original.txt
"original exit=$LASTEXITCODE"
$after = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
if (Compare-Object (Get-Content evidence/starter-before.txt) $after.Hash -SyncWindow 0) { throw "Original changed" }
"original unchanged"
```

Les deux parcours lisent le même code. Le vert doit donner **3 réussis, code 0** ; le diff d’implémentation ne doit changer que la conversion du pourcentage (code 1 : différences), et le diff de tests ne doit rien afficher, code 0. Ouvrez `evidence/original.txt` : l’original relancé doit toujours donner **2 réussis, 1 échec, code 1**, et les empreintes des deux originaux doivent être celles du début. Constater que des fichiers existent ou regarder les codes sans lire assertions et diffs ne vaut pas validation.

**Périmètre vérifié :** l’auteur a exécuté cette chaîne sous macOS/Bash ; pas sous Windows. Sous Windows, lancez `.\verify-windows.ps1` depuis la racine de l’exercice (PowerShell, Node et Git requis). Il applique la modification de référence dans un dossier temporaire neuf et vérifie un à un rouge, vert, diffs et empreintes d’origine ; sa réussite ne signifie pas que votre correction passe : gardez les relevés manuels ci-dessus.

Conservez au minimum les éléments suivants :

| Preuve | Question traitée |
|---|---|
| Commande en échec avant correction | Le problème initial est-il reproductible ? |
| Assertion en échec | Le test couvre-t-il réellement le bug ? |
| Diff du code | La modification touche-t-elle uniquement la cause ? |
| Test concerné après correction | Le même comportement est-il maintenant correct ? |
| Tests plus larges | Un comportement voisin a-t-il régressé ? |

Cet exercice ne contient qu'une suite. Dans un dépôt réel, exécutez également le lint, les contrôles de types et la suite complète indiqués dans `AGENTS.md`.

## 7. Réviser

```text
Révise cette correction sans modifier de fichier. Commence par les constats, puis donne une conclusion :
- Convertit-elle réellement le pourcentage au lieu d'affaiblir les tests ?
- Modifie-t-elle la signature ou une logique sans rapport ?
- Le panier vide, l'absence de remise et la remise de 10 % sont-ils couverts ?
- Quels risques de précision monétaire restent hors périmètre ?
```

Vérifiez également qu'aucune dépendance, aucun journal de débogage, aucun formatage du fichier entier et aucune opération Git n'ont été ajoutés.

## 8. Échecs et récupération

| Problème | Réponse |
|---|---|
| Le code de départ ne produit pas d'échec | Vérifiez que vous avez testé `work/cart.test.js`. Conservez vos modifications et recommencez dans une autre copie intacte de l’exercice. |
| Le vert apparaît après modification du test | Comparez votre test à l’original, rétablissez les assertions de la copie et ne corrigez que `work/cart.js`. |
| Le test concerné échoue encore | Comparer les valeurs et l'emplacement de `/ 100` |
| La suite complète présente de nouveaux échecs | Revenir à la cause racine, au comportement public et au périmètre |
| Le test échoue de manière intermittente | Stabiliser l'environnement ; une seule exécution verte ne constitue pas une preuve |

## 9. Transposer le flux dans un dépôt réel

```text
Objectif : corriger [comportement incorrect observable].
Reproduction : [commande exacte] ; échec stable : [assertion].
Périmètre : uniquement [implémentation] et tests nécessaires ; aucun refactoring
ni mise à niveau.
Acceptation : tests initial et de limites réussis ; [commande complète] réussie ;
diff sans modification étrangère.
Autorisations : aucun push, aucune publication, aucune modification des données de production ;
s'arrêter et expliquer le besoin avant de demander des autorisations supplémentaires.
Localiser la cause racine et les risques en lecture seule ; attendre l'approbation
du plan avant de modifier.
```

## 10. Pérenniser le processus

- Ajoutez une règle dans `AGENTS.md` si cette catégorie de bugs se répète.
- Extrayez un Skill `regression-guard` qui exige les preuves du rouge, du vert et de la régression.
- Placez les tests de limites fréquents dans la CI plutôt que de les conserver uniquement dans les conversations.

## 11. Chapitres associés

- [Diagnostiquer avant de corriger](/fr/cases/workflows/diagnose-before-fixing/)
- [Parcours développeur](/fr/guide/learning-paths/developer/)
- [Exécuter les tests](/fr/guide/quality/run-tests/)
- [Réviser les diffs](/fr/guide/quality/review-diffs/)
- [Définir les critères de fin](/fr/prompts/define-done/)
