---
contentType: guide
editorialStatus: review
title: PDF et documents
description: Périmètre, outils et vérification lorsque Codex lit, résume ou génère des PDF et longs documents.
locale: fr
source_locale: zh-CN
source_revision: 'e0deba4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64, Python 3.12.14, Poppler 26.11.0, pdfplumber 0.11.9."
  summary: "Les quatre pages des deux échantillons fictifs ont été rendues, avec vérification de trois citations, des positions entre pages et de la zone abîmée de l'image ; ce n'est pas un test d'autres PDF ni du taux de reconnaissance d'un client."
  evidence:
    - label: "Fabrication de l'échantillon, rendu page par page et relevé d'extraction"
      href: /downloads/pdf-change-review/validation/record.md
assets:
  - path: /downloads/pdf-change-review/pdf-change-review-1.0.0.zip
    purpose: "Deux versions d'une notice de remise fictive, grille vierge, corrigé point par point et matériel de test"
    license: CC0-1.0（原创材料）；OFL-1.1（嵌入字体）
    version: 1.0.0
---

Les PDF sont courants pour specs, articles, scans et rapports exportés. Contrairement au texte brut, les PDF sont **structurellement complexes, volumineux et difficiles à comparer par diff** — ils nécessitent une conception de tâche explicite.

La plupart des problèmes PDF : compréhension incomplète de la structure ou périmètre trop large.

## Ce que cette page couvre

- Comment faire « lire » correctement le contenu PDF à l'Agent
- [Vérifier deux PDF article par article](#pdf-change-review)
- Conventions de format et chemin lors de génération ou mise à jour de PDF
- vérification au-delà de « fichier existe »

## Pourquoi les PDF sont délicats

Les PDF peuvent combiner :

- Images scannées
- Mise en page multi-colonnes
- En-têtes et pieds de page
- Tableaux
- Images et texte mixtes

Un périmètre plus clair (« quelle section, quelle sortie ») signifie généralement de meilleurs résultats.

## Lire des PDF

### Approche recommandée

1. **Spécifier le chemin** : `docs/spec.pdf` ou référence @ (selon support client)
2. **Indiquer l'objectif** : résumé, comparer un chapitre, extraire données de tableau
3. **Page ou section** : limiter le périmètre sur longs docs pour économiser le contexte
4. **Contenu sensible** : contrats, scans d'ID — suivre [contexte sensible](/fr/guide/context/sensitive-context/)

### Limites

- PDF scannés peuvent nécessiter OCR ; vérifier ponctuellement les résultats
- Mise en page complexe, colonnes, notes de bas de page peuvent perdre la structure
- Ne pas entasser de gros PDF dans une tâche — segmenter ou convertir en plan Markdown d'abord

<span id="pdf-change-review"></span>

## Deux versions d'un PDF : quels articles ont vraiment changé ?

Avant le montage d'une exposition, vous recevez deux versions d'une notice de remise des pièces (《展品交接须知》). La personne qui réceptionne veut savoir s'il faut modifier le calendrier et les étiquettes des caisses, pas lire deux résumés bien tournés. Avec l'[exercice hors ligne](/downloads/pdf-change-review/pdf-change-review-1.0.0.zip), établissez une grille de trois lignes ; l'événement et les documents sont fictifs, en chinois simplifié.

<figure class="workshop-illustration">
  <img src="/illustrations/en/pdf-change-review.webp" srcset="/illustrations/en/pdf-change-review-560.webp 560w, /illustrations/en/pdf-change-review.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Deux épreuves côte à côte, des marques sur des pages différentes et une empreinte peu lisible sous une loupe." loading="lazy" decoding="async">
  <figcaption>Retrouvez d'abord le même article, puis comparez le texte ; l'illustration n'est pas l'original : fiez-vous aux deux PDF.</figcaption>
</figure>

1. **Identifiez les versions.** Ouvrez côte à côte l'[épreuve A (ancienne)](/downloads/pdf-change-review/input/old.pdf) et l'[épreuve B (nouvelle)](/downloads/pdf-change-review/input/new.pdf), 2 pages chacune. Copiez la [grille vierge](/downloads/pdf-change-review/starter/review.md), ne vérifiez que les articles un à trois, sans traiter les mentions d'édition ni les pieds de page comme des articles.
2. **Cherchez par numéro d'article, pas par page.** Recopiez l'ancienne page et la phrase d'origine, puis retrouvez le même article dans la nouvelle version. Si une phrase disparaît de l'ancienne page 1, tournez d'abord à la nouvelle page 2. Si pas un caractère n'a changé, c'est la référence de page qui a changé, pas la procédure.
3. **Revenez à la page.** Agrandissez « 第三条　签收 » (article trois, accusé de réception) sur la nouvelle page 2. Le titre est sélectionnable, le corps est une image ; ne recopiez que les caractères lisibles et mettez des crochets aux endroits abîmés. Ce qu'un outil d'extraction n'a pas lu n'est pas supprimé pour autant, et l'ancien chiffre ne peut pas répondre pour la nouvelle version.

```text
Compare input/old.pdf et input/new.pdf ; remplis seulement ma grille sans modifier les originaux.
Pour chaque point : ancienne page + phrase d'origine, nouvelle page + phrase d'origine, verdict (contenu modifié / simple changement de page / à vérifier) et conséquence.
Retrouve d'abord la correspondance par numéro d'article, puis regarde la page réelle ; signale ce qui est illisible et dis quel document il manque.
Dis en deux phrases à la personne qui réceptionne : ce qu'il faut changer maintenant et ce qui attend confirmation.
```

**Validation :** masquez la colonne « verdict » ; un autre lecteur peut-il vérifier seul à partir des deux numéros de page ? Pour l'article un, il doit voir que la date a changé mais pas l'heure ; pour l'article deux, trouver les deux emplacements de la même phrase ; pour l'article trois, dire quel champ manque et à qui demander un original lisible. Consultez ensuite le [corrigé point par point](/downloads/pdf-change-review/solution/review.md) et le [relevé des quatre pages](/downloads/pdf-change-review/validation/record.md). La grille ne répond qu'aux différences démontrables sur papier ; elle ne juge pas la validité d'un vrai contrat.

## Idées reçues courantes

### 1. PDF entier ≠ points clés fiables

Pour PDF longs, complexes ou scannés :

- Spécifier la plage
- Spécifier la tâche
- Traiter par segments

### 2. PDF scannés vs texte diffèrent beaucoup

Les scans reposent sur OCR ; les erreurs OCR se propagent aux résumés et extractions.

### 3. Fichier PDF existe ≠ terminé

Vérifier aussi :

- S'ouvre correctement
- Pas de texte illisible
- Nombre de pages, TOC, tableaux corrects
- Polices CJK intégrées si nécessaire

## Générer ou mettre à jour des PDF

| Approche | Convient |
|---|---|
| Compiler depuis Markdown/LaTeX | Docs techniques, rapports (reproductible) |
| Imprimer depuis HTML | Mise en page simple |
| Génération par bibliothèque (ex. reportlab) | Tickets, étiquettes programmatiques |

Dans le prompt spécifier :

- Chemin et nom de fichier de sortie
- Taille de page, langue, polices (PDF CJK en particulier)
- S'il faut committer (gros binaires souvent artefact ou release)

## Modèle de prompt copier-coller

```text
Lire uniquement les pages 12–18 de `docs/spec.pdf` et extraire les critères d'acceptation.
Ne pas résumer le document entier.
Si OCR ou mise en page incertaine, le dire explicitement.
```

## Politique du dépôt

- Gros PDF : **Git LFS** ou hors repo
- Quand le diff est illisible, vérifier par **ouverture du fichier** + [Vérifier les artefacts](/fr/guide/quality/verify-artifacts/)
- Sorties générées : [Vérifier les artefacts générés](/fr/guide/files-and-artifacts/generated-artifacts/)

## Erreurs courantes

- « Changer un mot dans le PDF » sans source éditable (`.md` / `.tex`)
- PDF confidentiel dans repo public puis traitement Cloud
- Accepter sur « fichier existe » sans ouvrir

## Checklist d'acceptation

- [ ] PDF s'ouvre dans le lecteur/environnement d'impression cible
- [ ] Nombre de pages, TOC, tableaux clés correspondent à l'attente
- [ ] Taille du repo et politique LFS respectent les normes d'équipe

Pour les PDF, un périmètre plus étroit est plus stable. Après génération, ouvrir et confirmer le contenu — pas seulement la présence.
