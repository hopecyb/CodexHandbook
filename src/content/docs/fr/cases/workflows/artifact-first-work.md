---
title: Travail orienté livrables
description: Convenir d'abord de la forme et du chemin du livrable final, puis déduire les étapes — adapté aux docs, configurations, rapports et autres livrables.
locale: fr
source_locale: zh-CN
source_revision: 'db770b2'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11 ; échantillon local fourni."
  summary: "Échantillon fixe de 4 éléments ; vérifie engagements, propositions, responsables et échéances, sans noter la formulation libre."
  evidence:
    - label: "Échantillon, critères de validation et relance"
      href: /downloads/meeting-actions/README.md
assets:
  - path: /downloads/meeting-actions/meeting-actions-1.0.0.zip
    purpose: "Propos de réunion, tableau d'actions vierge, corrigé et contrôle des champs"
    license: CC0-1.0
    version: 1.0.0
---
**Orienté livrables** signifie clarifier la forme et l'emplacement du livrable avant que Codex ne déduise les étapes. Cela convient aux tâches à sortie claire — documentation Markdown, OpenAPI, scripts de migration, plans de diapositives — et peut s'associer au [travail piloté par la spécification](/fr/cases/workflows/specification-driven-work/).

## Ce que couvre cette page

- Comment décrire la structure du livrable plutôt que les détails du processus
- Vérifications de cohérence pour les livrables multi-fichiers
- Alignement avec les capacités [Fichiers et livrables](/fr/guide/files-and-artifacts/)

<span id="meeting-actions"></span>

## Transformer un compte rendu en actions à suivre

Le tableau envoyé après une réunion doit distinguer « j'en suis responsable » de « vous pouvez lui demander ». [Télécharger l'exercice sur les actions de réunion (ZIP)](/downloads/meeting-actions/meeting-actions-1.0.0.zip), décompressez-le et confiez à Codex les 5 phrases de `starter/notes.md`. Le tableau emploie trois statuts fixes issus des documents chinois : `已承诺` (engagé), `提议` (proposé) et `待确认` (à confirmer).

<figure class="workshop-illustration">
  <img src="/illustrations/en/meeting-actions.webp" srcset="/illustrations/en/meeting-actions-560.webp 560w, /illustrations/en/meeting-actions.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Une chaise vide près d'une table de réunion ; dessus, une carte de tâche signée par quelqu'un et une note encore à attribuer." loading="lazy" decoding="async">
  <figcaption>Notez qui a dit quoi, puis décidez s'il s'agit d'un engagement, d'une suggestion ou d'un point à confirmer.</figcaption>
</figure>

```text
Avec l'en-tête de starter/actions-template.csv, organise les notes de réunion en my-actions.csv sans modifier l'original. Pour chaque élément, indique la tâche, le statut (reprends exactement les trois statuts de README.md), le responsable, l'échéance, le numéro et le texte de la phrase source, puis la suite à donner. Sans personne ou date certaine, inscris « 未定 » ; ne prends pas l'auteur d'une suggestion pour l'exécutant. Garde les en-têtes, statuts et citations en chinois simplifié des documents, sans convertir les caractères. Note les échéances certaines au format YYYY-MM-DD HH:MM.
```

**Ne vous contentez pas de compter les lignes.** En M02, 方晴 accepte le texte de la page d'inscription et donne une échéance ; en M05, 周禾 accepte de relire la feuille de route sans donner de date. Les deux lignes sont des engagements, mais seule la première a une échéance. Vérifiez-en deux autres : M03 est une proposition, et 林舟, mentionné en M04, n'a pas pris la tâche.

Relisez d'abord la sortie avec vos mots, puis comparez avec `solution/actions.csv`, ou demandez à Codex d'exécuter `python3 scripts/check.py my-actions.csv` dans le dossier d'exercice pour contrôler quatre citations et les champs clés. Ensuite, essayez les [questions sur le verdict de livraison](/fr/guide/quality/definition-of-done/#delivery-verdict).

## Approche minimale viable

```text
Livrables cibles :
- docs/api/auth.md (3 sections : aperçu, points de terminaison, codes d'erreur)
- Style cohérent avec @docs/api/users.md

Produire d'abord le plan et les points clés par section ; ne pas rédiger le texte complet ;
après ma confirmation, générer et vérifier les liens internes.
```

## Flux de travail recommandé

```text
Définir la liste des livrables (chemin + format + référence d'exemple)
    → Plan ou fichiers squelette
    → Confirmation humaine
    → Remplir le contenu + liens croisés
    → Vérifier (lint, contrôle de liens, aperçu)
```

Pour les livrables visuels, demander des captures d'écran ou des notes d'aperçu — voir [Vérifier les livrables](/fr/guide/quality/verify-artifacts/).

## Erreurs courantes

- Chemins de livrables non conformes aux conventions du dépôt (mauvais répertoire)
- Un seul fichier généré, sans mise à jour de la navigation ni de l'index
- Pas de référence d'exemple — style incohérent
- Livrables binaires (pptx/docx) sans indication sur l'ouverture et l'acceptation manuelle

## Limites de sécurité

- Les livrables contenant des œuvres de tiers protégées par le droit d’auteur nécessite une revue de conformité humaine
- Ne pas écraser les chemins de configuration de production — produire d'abord sur une branche ou sous `draft/`

## Liste de contrôle d'acceptation

- [ ] Tous les fichiers déclarés existent et s'ouvrent
- [ ] Le format correspond à l'exemple de référence
- [ ] Liens / table des matières / frontmatter valides
- [ ] Conforme à la [Définition de terminé](/fr/prompts/define-done/)
