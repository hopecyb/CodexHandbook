---
title: Recherche et apprentissage
description: Point d'entrée des cas de recherche sourcée, de comparaison et d'apprentissage — recherche, citation et limites des conclusions.
locale: fr
source_locale: zh-CN
source_revision: '40f2b17'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11 ; échantillon local fourni."
  summary: "Sur un échantillon fixe, 20 retours et 14 utilisateurs distincts ont été vérifiés par identifiant ; aucune extrapolation à l'ensemble ni à la cause technique."
  evidence:
    - label: "Échantillon, critères de validation et relance"
      href: /downloads/feedback-evidence/README.md
assets:
  - path: /downloads/feedback-evidence/feedback-evidence-1.0.0.zip
    purpose: "20 retours, tableau vierge, corrigé par groupes et script de vérification"
    license: CC0-1.0
    version: 1.0.0
---

La différence majeure entre la recherche et une simple « question-réponse » :

> **Vous ne voulez pas seulement une réponse, mais aussi savoir d'où elle vient et si elle est fiable.**

## Entrées de ce groupe

- [Matrice comparative de fonctionnalités](/fr/cases/use-cases/research-and-learning/competitive-feature-matrix/) — Téléchargez les extraits et le tableau vierge pour les deux produits fictifs. Remplissez les six cases, puis confrontez chaque conclusion au texte cité.

<span id="feedback-evidence"></span>

## Transformer 20 retours utilisateurs en tableau des problèmes

« L'envoi se bloque à la fin » et « le paiement est bloqué en attente de vérification manuelle » disent tous deux « bloqué » : est-ce le même problème ? [Télécharger l'exercice sur les retours utilisateurs (ZIP)](/downloads/feedback-evidence/feedback-evidence-1.0.0.zip). L'entrée est `starter/feedback.csv` : chaque ligne porte un identifiant de retour, un identifiant d'utilisateur et les propos d'origine. La sortie est un tableau des problèmes permettant de remonter de chaque identifiant à ces propos. Les documents sont en chinois simplifié.

<figure class="workshop-illustration">
  <img src="/illustrations/en/feedback-evidence.webp" srcset="/illustrations/en/feedback-evidence-560.webp 560w, /illustrations/en/feedback-evidence.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Plusieurs fiches de retour portant la même marque sont réunies par une pince, tandis qu'une fiche à la marque unique est conservée à part." loading="lazy" decoding="async">
  <figcaption>Une même personne peut écrire plusieurs retours ; un avis émis une seule fois doit rester conservé et retrouvable.</figcaption>
</figure>

```text
Avec l'en-tête de starter/issues-template.csv, organise starter/feedback.csv en my-issues.csv. Regroupe par étape précise et par symptôme ; chaque retour n'appartient qu'à un seul problème principal. Compte séparément les retours et les utilisateurs distincts du groupe, liste tous les identifiants de retour (séparés par des espaces) et cite pour chaque groupe une phrase d'origine avec son identifiant. Conserve les problèmes signalés par une seule personne et transforme les causes non prouvées en questions à vérifier. Garde les noms de colonnes en chinois simplifié du tableau d'origine et cite mot pour mot, sans convertir les caractères. Indique aussi le nombre d'utilisateurs dédoublonnés pour l'ensemble.
```

**Comment vérifier les comptes :** F01 et F08 sont la même personne signalant deux fois un problème d'envoi, soit 2 retours et 1 personne ; F02 concerne le paiement et ne va pas avec l'envoi. F06 ne vient que d'une personne, mais touche à la possibilité pour les utilisateurs de lecteur d'écran de trouver l'entrée : ne la noyez pas dans « Autres ».

Comparez avec `solution/issues.csv` : 6 problèmes pour 20 retours, et 14 utilisateurs distincts au total. L'addition par groupe donne 15, car U03 figure dans deux groupes. `python3 scripts/check.py my-issues.csv` vérifie que chaque identifiant est utilisé exactement une fois et que les citations correspondent au caractère près ; la gravité reste à juger séparément.

## Points clés de ce groupe

- Comment exiger des sources et des citations
- Comment transformer « je pense » en « preuve que j'ai trouvée »
- Comment limiter les conclusions à ce que les sources peuvent réellement étayer
