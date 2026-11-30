---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Cette page répertorie des exemples de rédaction, de revue, de recherche et d’automatisation, autant de types de workflow courants pris en charge par Codex/Skills actuellement."
  checkedAt: "2026-07-26"
title: Exemples de Skill
description: Points d’entrée vers les exemples de rédaction, revue, recherche, automatisation, plan de mise à jour, notes de version, contrôle de sécurité et synchronisation des traductions.
locale: fr
source_locale: zh-CN
source_revision: 'f706ad4'
translation_status: draft
translated_at: 2026-11-30
---

Vérifiez d’abord l’état des ressources avant de choisir un exemple. Les paquets complets fournissent les entrées, les références et les scripts de validation ; les squelettes nécessitent des ressources et des contrôles réels supplémentaires et ne doivent pas être considérés comme des workflows déjà validés.

| Exemple | État des ressources | Périmètre vérifié |
|---|---|---|
| [Skill de rédaction](/fr/skills/examples/writing-skill/) | Paquet complet source-backed-writer à télécharger | Huit tests de régression structurelle réussis ; autocontrôle des faits et du style par l’auteur, qualité du modèle non testée |
| [Skill de revue](/fr/skills/examples/review-skill/) | Paquet complet scoped-review à télécharger | Sept tests de régression du périmètre des diff réussis ; routage du modèle et taux de détection non testés |
| [Skill de recherche](/fr/skills/examples/research-skill/) | Paquet complet evidence-research à télécharger | Huit tests de régression de la structure des sources et des preuves réussis ; qualité de recherche du modèle non testée |
| [Skill d’automatisation](/fr/skills/examples/automation-skill/) | Paquet complet quiet-link-monitor à télécharger | Huit tests d’état réussis ; planification et remise réelles non testées |
| [Plan de mise à jour des dépendances](/fr/skills/examples/dependency-upgrade-planner/) | Paquet source dependency-upgrade-planner | Huit tests de régression du plan en lecture seule réussis ; installation et compatibilité réelles non testées |
| [Brouillon de notes de version](/fr/skills/examples/release-notes-drafter/) | Paquet source release-notes-drafter | Huit tests de régression des regroupements et des limites réussis ; faits du texte et publication réelle non testés |
| [Contrôle de sécurité léger](/fr/skills/examples/security-review-lite/) | Paquet source security-review-lite | Huit tests de régression des règles statiques réussis ; pas un audit de sécurité complet, taux de détection non testé |
| [Rapport de dérive de traduction](/fr/skills/examples/doc-translation-sync/) | Paquet source doc-translation-sync | Huit tests de régression de la dérive structurelle réussis ; qualité sémantique de la traduction non testée |

Page associée : [Créer votre premier Skill](/fr/skills/create-your-first-skill/).

Utilisez la [méthode d’évaluation des workflows](/fr/guide/quality/workflow-evaluation/) pour consigner séparément le déclenchement, les limites, le format, la qualité et la durée ; la réussite des scripts d’exemple n’est pas le taux de réussite global du modèle.
