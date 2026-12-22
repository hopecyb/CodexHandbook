---
legacyVerification:
  status: verified
  products: App
  basis: 'Les articles actuels du centre d''aide OpenAI sur ChatGPT Work et Codex et sur l''utilisation de Codex avec un forfait ChatGPT distinguent les flux locaux des tâches cloud. Cette page résume seulement le choix dans l''application de bureau : le local convient aux itérations rapides, le cloud aux dépôts distants et aux tâches longues.'
  checkedAt: '2026-11-19'
title: Tâches locales et cloud
description: Choisir entre exécution locale et cloud dans l'application.
locale: fr
source_locale: zh-CN
source_revision: '084aaf2'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 70
---
Ce choix détermine si une tâche lancée dans l'application de bureau s'exécute sur votre ordinateur ou dans un environnement distant.

Choisissez le lieu d'exécution :

- **Local** : utilise les fichiers et l'environnement de votre ordinateur pour itérer rapidement
- **Cloud** : utilise un environnement distant adapté aux dépôts distants et aux tâches plus longues

Pour les notions, voir [Local et cloud](/fr/guide/foundations/local-vs-cloud/). Pour une vue d'ensemble, voir [Web et cloud](/fr/guide/web-and-cloud/).

Avant de changer de mode, vérifiez si des secrets doivent se trouver dans l'environnement choisi et si les règles réseau autorisent cet accès.

Si vous transférez (handoff) une tâche de l'IDE vers Cloud, le contexte de la conversation en cours peut contenir des modifications locales du code source. Avant de déléguer, examinez le diff, les fichiers non suivis et les secrets : « pas encore commité » ne veut pas dire « ne sera pas envoyé ». Une tâche lancée directement depuis le web en choisissant un dépôt distant part, elle, toujours de la branche ou du commit distants.

## Idées reçues

### 1. Si j'utilise l'application de bureau, pourquoi distinguer local et cloud ?

L'application est un point d'entrée ; elle ne signifie pas que toutes les tâches s'exécutent sur votre ordinateur.

### 2. Quel mode choisir par défaut ?

Dans la plupart des cas, commencez en local, surtout parce que :

- Les fichiers sont déjà sur votre ordinateur.
- Le résultat est plus facile à examiner.
- Il est plus simple d'annuler une erreur.

### 3. Quand envisager le cloud ?

Cela peut être utile si :

- La tâche est longue.
- Vous devez accéder à un environnement de dépôt distant.
- Vous avez besoin d'un environnement uniforme.
- Vous ne voulez pas mobiliser votre ordinateur.

Si la tâche peut être menée à bien localement dans l'application, le mode local est généralement le plus simple. Envisagez le cloud pour les travaux longs ou distants, ou pour disposer d'un environnement uniforme.
