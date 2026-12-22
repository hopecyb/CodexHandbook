---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Le runtime centre encore les skills sur `SKILL.md` avec scripts et références optionnels ; page sur les rôles des répertoires, sans entrée produit versionnée."
  checkedAt: "2026-11-19"
title: Anatomie d'un Skill
description: Rôles de SKILL.md, references/, assets/, scripts/ et agents/openai.yaml avec exemples.
locale: fr
source_locale: zh-CN
source_revision: 'ffaf96d'
translation_status: draft
translated_at: '2026-12-22'
---

Première impression d'un répertoire Skill : « je connais les dossiers, mais pourquoi cette organisation ? »

Cette page explique comment séparer **flux principal, longue doc, modèles, scripts** au lieu de tout mettre dans un fichier.

Plus lisible, modifiable et réutilisable.


![Illustration : un dossier ouvert comme un meuble à tiroirs, avec la carte d'instructions principale au-dessus et des tiroirs de références, modèles et scripts, l'assistant ne chargeant que la couche utile](/illustrations/fr/skills-anatomy.webp)

## Structure

```text
my-skill/
├── SKILL.md          # requis
├── scripts/          # optionnel : étapes déterministes
├── references/       # optionnel : longue doc
├── assets/           # optionnel : modèles, images et ressources de sortie
└── agents/
    └── openai.yaml   # optionnel : métadonnées UI, dépendances MCP et politique d'invocation
```

## Rôle de chaque couche

- `SKILL.md` : quoi, quand, quelles étapes
- `references/` : armoire à docs longues, pas tout dans le principal
- `assets/` : modèles, images et ressources de sortie ; lus ou copiés seulement quand la tâche en a besoin
- `scripts/` : étapes déterministes en script, pas seulement en prose
- `agents/openai.yaml` : métadonnées produit facultatives, pouvant déclarer l'affichage UI, les dépendances MCP et la politique d'invocation implicite

Au début, un seul `SKILL.md` suffit.
Découpez en `references/`, `assets/`, `scripts/` quand la complexité grandit ; ajoutez `agents/openai.yaml` si vous avez besoin de métadonnées produit.

## Charger selon les besoins, pas tout à la fois

Un Skill facile à maintenir comporte généralement trois couches :

| Couche | Contenu | Moment d'utilisation |
|---|---|---|
| Métadonnées | Nom, description, situations de déclenchement | Aident Codex à décider s'il faut l'utiliser |
| Instructions principales | Étapes obligatoires, interdictions, définition du travail terminé | À lire d'abord lorsque le Skill est déclenché |
| Fichiers complémentaires | assets, références, scripts, exemples | À ouvrir ou exécuter seulement si la tâche en a besoin |

La description de déclenchement reste ainsi courte au quotidien ; les détails ne sont chargés qu'au moment de l'exécution. Cette séparation devient plus importante à mesure que les Skills se multiplient.

## Exemple minimal SKILL.md

```md
---
name: pr-review
description: Revoir le diff vs main, risques et lacunes de tests. Pour review, PR ou avant merge.
---

## Étapes
1. Diff vs main
2. Par fichier : logique, sécurité, perf, tests
3. Liste : bloquant / suggestion / nit
4. Pas de push ni merge auto
```

## Idées reçues

### 1. Tout créer d'un coup

Beaucoup de bons Skills n'ont qu'un `SKILL.md` au début.

### 2. references/ = plus de contenu

But : longues explications lues **à la demande**, pas dans le flux principal.

### 3. Éviter scripts/

Si une étape doit être stable et répétable, un script bat souvent la description en langage naturel.

## Tableau des répertoires

| Répertoire | Usage |
|---|---|
| `SKILL.md` | flux, déclenchement, interdictions |
| `references/` | longue doc, normes, API |
| `assets/` | modèles de sortie, images et ressources à copier |
| `scripts/` | commandes et checks déterministes |
| `agents/openai.yaml` | métadonnées UI, dépendances et politique d'invocation ; utiliser le schéma officiel |

## Quand découper

1. le flux principal est-il illisible d'un coup ?
2. y a-t-il une grosse doc pas nécessaire à chaque fois ?
3. format de sortie toujours le même ?
4. une étape assez stable pour un script ?

Un ou deux « oui » → commencer à découper.

## Du modèle au Skill

Beaucoup d'équipes ne commencent pas par concevoir un Skill. Elles commencent par un prompt qu'elles copient souvent. Il peut évoluer par étapes :

| Étape | Forme | Quand évoluer |
|---|---|---|
| Prompt ponctuel | Conversation actuelle | Usage unique |
| Modèle | Bibliothèque de prompts ou docs d'équipe | Les tâches similaires reviennent mais les étapes bougent encore |
| Skill fichier unique | Un `SKILL.md` | Processus stable et déclencheur clair |
| Dossier Skill complet | `SKILL.md` + `assets/` + `references/` + `scripts/`, et `agents/openai.yaml` au besoin | Format de sortie, longues références et contrôles déterministes stabilisés |

Ne transformez pas chaque modèle en Skill. Gardez ceux qui se répètent, avec critères de réussite clairs et accord d'équipe.

## Composants réutilisables fréquents

| Composant | Utile pour |
|---|---|
| Instructions principales | Déclencheurs, étapes, interdits, définition de terminé |
| Modèles | Sortie de revue PR, structure doc, rapport de risque |
| Références | Standards de code, glossaire, règles métier, notes API |
| Scripts | Analyse complexité, liens, couverture, formatage |

Un bon Skill n’est pas seulement un prompt plus long : il organise un processus réutilisable en parties lisibles, testables et faciles à maintenir.

Commencez par un `SKILL.md` fonctionnel, puis séparez progressivement les références, modèles et scripts lorsque la complexité le justifie.

Exercice complet : [Créer votre premier Skill](/fr/skills/create-your-first-skill/).

:::note[Dossiers propres à l'équipe]
Si un dépôt existant utilise `templates/`, vous pouvez le garder comme convention d'équipe, mais ne le présentez pas comme une couche standard officielle de Codex ; pour une diffusion externe, rangez-les de préférence dans `assets/` et indiquez le chemin dans `SKILL.md`.
:::

## Source officielle

- [OpenAI : Build skills](https://learn.chatgpt.com/docs/build-skills)
