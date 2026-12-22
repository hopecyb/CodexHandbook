---
title: "Vue d'ensemble des Skills"
description: Enseigner des workflows réutilisables à Codex via SKILL.md — écrire une fois, invoquer à la demande.
locale: fr
source_locale: zh-CN
source_revision: '725522c'
translation_status: draft
translated_at: '2026-12-22'
legacyVerification:
  status: verified
  products: App / CLI / IDE
  basis: Règles de chargement Skill actuelles (`SKILL.md`, lecture à la demande) alignées avec OpenAI Help « Skills in ChatGPT » ; cette page reste conceptuelle, sans UI versionnée.
  checkedAt: '2026-11-19'
---

Un **Skill** est un répertoire contenant `SKILL.md` (scripts et références optionnels), qui empaquette un flux fixe en capacité **appelable automatiquement ou explicitement** par Codex.

Il convient aux méthodes déjà répétées et qui le seront encore.

![Illustration : un workflow réussi est rangé dans une boîte à outils, puis copié et remis à plusieurs agents pour être réutilisé](/illustrations/fr/skills-toolkit.webp)

## Concepts clés

### Différence avec les commandes slash

| | Commande slash | Skill |
|---|---|---|
| Déclenchement | vous tapez `/xxx` | vous pouvez appeler `$name`, ou le modèle choisit selon la description |
| Contexte | en général expansion immédiate | **divulgation progressive** : nom + description, corps lu à l'usage |
| Convient à | entrée fixe, fréquente, mémorisée | flux long, doc nécessaire, jugement automatique du moment |

### Divulgation progressive

Au démarrage, Codex ne voit que **name, description, chemin** de chaque Skill ; le `SKILL.md` complet se charge à l'usage. Le corps peut donc être détaillé sans saturer le contexte.

Attention : budget de caractères initial pour la liste des Skills (fraction du contexte). Mettez les scénarios de déclenchement **en tête** de `description`, sinon troncature et échec de match.

## Structure d'un répertoire Skill

```text
my-skill/
├── SKILL.md          # requis
├── scripts/          # optionnel : étapes déterministes
├── references/       # optionnel : longue doc de référence
├── assets/           # optionnel : modèles, images et ressources de sortie
└── agents/
    └── openai.yaml   # optionnel : métadonnées UI, dépendances et politique d'invocation
```

`templates/` n'est pas une couche standard définie officiellement ; si l'équipe conserve ce dossier, elle doit l'inscrire comme convention de projet, ou placer les modèles dans `assets/`. `agents/openai.yaml` peut décrire les métadonnées d'interface, les dépendances MCP et l'autorisation ou non de l'invocation implicite ; les champs sont ceux du schéma officiel actuel.

Exemple minimal de `SKILL.md` :

```md
---
name: pr-review
description: Revoir le diff de la branche courante vs main, signaler risques et lacunes de tests. À utiliser pour review, PR ou contrôle avant merge.
---

## Étapes
1. Obtenir le diff vs main
2. Classer par fichier : logique, sécurité, performance, tests
3. Liste par niveau : bloquant / suggestion / nit
4. Ne pas push ni merger automatiquement
```

## Emplacements

| Type | Emplacement typique | Note |
|---|---|---|
| Skill projet | `.agents/skills/<name>/` | suit le dépôt, partagé équipe |
| Skill utilisateur | répertoire skills utilisateur (doc officielle) | personnel, multi-projets |
| Sélection officielle | via installateur | chemin géré par l'installateur |

**Ne pas** copier des chemins obsolètes ou un champ `trigger:` fictif ; référence : [doc officielle Skills](https://learn.chatgpt.com/docs/build-skills).

## Déclenchement

1. **Explicite** : `$skill-name` (nom = `name` du frontmatter)
2. **Implicite** : le modèle juge si la tâche correspond à `description`

Bien écrire `description` :

- quand utiliser / ne pas utiliser
- mots-clés utilisateur (review, release, changelog)
- éviter « aide à coder » trop vague

## Workflow recommandé

1. un flux s'est répété plusieurs fois
2. brouillon `SKILL.md`, étapes en texte
3. essai `$name` et match implicite sur petite tâche
4. ajouter `scripts/` si besoin de déterminisme
5. commit dans `.agents/skills/` et PR équipe

Exercice : [Créer votre premier Skill](/fr/skills/create-your-first-skill/)

## Confusions courantes

### 1. Skill vs Prompt ?

- **Prompt** : ce que vous dites pour cette tâche
- **Skill** : flux réutilisable pour des tâches similaires

### 2. Faut-il apprendre les Skills dès le début ?

Non. Formulez d'abord les tâches ; quand un flux se répète, envisagez un Skill.

### 3. C'est comme une commande slash ?

Pas tout à fait. Slash = raccourci ; Skill = paquet workflow avec doc complète.

Les Skills ne sont pas obligatoires au départ — ils organisent les flux répétés.

## Limites de sécurité

- scripts Skill et appels MCP héritent des approbations en vigueur
- pas de secrets en dur ; variables d'environnement ou auth MCP
- revue des Skills tiers comme des dépendances

## Erreurs fréquentes

- `description` trop longue ou vague → jamais déclenché ou faux positifs
- un Skill pour dix flux sans rapport
- scripts à la place d'étapes claires → maintenance difficile

## Sources
- [OpenAI : Build skills](https://learn.chatgpt.com/docs/build-skills)
