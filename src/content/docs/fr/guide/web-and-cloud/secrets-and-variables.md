---
title: Secrets et variables d'environnement
description: Distinguer les variables d'environnement directes et les network secrets de Cloud, pour comprendre la visibilité de la valeur d'origine, la substitution par le proxy et les limites réseau.
locale: fr
source_locale: zh-CN
source_revision: 'dbcba7c'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
legacyVerification:
  status: verified
  products: Cloud
  checkedAt: '2026-11-19'
---
Cloud distingue aujourd'hui les direct environment variables des network secrets. La question n'est plus « tout est supprimé après le setup », mais : les programmes de la tâche peuvent-ils lire la valeur d'origine, quand le proxy la substitue-t-il et vers où la requête est-elle autorisée à partir ?

| Type | Ce que voient l'Agent et les programmes | Phases | Contenu adapté |
|---|---|---|---|
| Environment variable | Les programmes de l'environnement peuvent lire la valeur d'origine | setup et phase de tâche, selon la configuration de l'environnement | Configuration non sensible, ou identifiant temporaire à droits très réduits dont la valeur d'origine doit réellement être lue |
| Network secret | L'Agent voit un placeholder ; le proxy réseau substitue la vraie valeur dans les requêtes correspondantes | Utilisable en setup comme en phase de tâche | Requêtes d'authentification HTTPS vers des domaines explicitement autorisés |

Un network secret n'est ni « absent pendant la phase de tâche », ni une variable dont n'importe quel programme peut lire directement la valeur d'origine. Le proxy ne substitue le placeholder que dans les requêtes HTTPS vers une cible autorisée ; réduisez tout de même au minimum les domaines, les ports, les méthodes et les droits des identifiants.

## Exemple : accéder à un registre de paquets privé

Évaluez d'abord un network secret : autorisez uniquement le domaine du registry privé et laissez le proxy substituer le placeholder lorsque le gestionnaire de paquets envoie une requête à cette cible HTTPS. N'affichez pas la variable dans les journaux et n'ouvrez pas de domaines sans rapport.

N'envisagez une direct environment variable que si l'outil doit lire la valeur d'origine du token dans son processus et ne peut pas passer par le proxy réseau ; utilisez alors un identifiant en lecture seule, de courte durée et à portée minimale. Soyez clair : les programmes de la tâche et leurs processus enfants peuvent accéder à la valeur d'origine ; on ne peut pas affirmer qu'elle disparaît automatiquement avant l'Agent.

## Exemple incorrect

```text
Configurer l'API_KEY de production comme variable d'environnement ordinaire,
puis demander à l'Agent d'appeler l'interface externe avec curl pour vérifier
une commande réelle.
```

La valeur sensible devient ainsi lisible par les programmes de la tâche et, avec un réseau ouvert, cela crée un risque d'exfiltration ou de fausse manœuvre. Utilisez plutôt des fixtures de test, des mocks ou des identifiants temporaires aux droits très réduits ; s'il s'agit seulement de s'authentifier auprès d'un service HTTPS fixe, préférez un network secret avec restriction de domaine.

## Contrôles de configuration

1. Répertoriez les valeurs réellement nécessaires à la phase setup et à la phase de tâche.
2. Pour une simple authentification vers une cible HTTPS fixe, préférez un network secret.
3. N'utilisez une direct environment variable que si le programme doit lire la valeur d'origine, et réduisez les droits de l'identifiant.
4. N'écrivez pas ces valeurs dans les prompts, issues, PR, le dépôt ou `AGENTS.md`.
5. Exécutez un scanner de secrets et examinez les journaux du setup.
6. Renouvelez régulièrement les identifiants et supprimez ceux qui ne servent plus.

Le setup s'exécute dans une session Bash distincte ; un `export` temporaire dans le script ne devient pas automatiquement une configuration d'environnement. Déclarez dans la configuration de l'environnement les valeurs dont les tâches suivantes ont besoin, sans dépendre de l'état temporaire d'un shell de setup.

## Relation avec la CI

Les Secrets GitHub Actions et les Secrets Codex Cloud relèvent de systèmes de stockage différents et ne se synchronisent pas automatiquement. Vous pouvez harmoniser les **noms** des variables pour faciliter la documentation, mais ne copiez pas un même token de production dont les droits dépassent les besoins de la tâche.

## Après une fuite

Révoquez ou renouvelez immédiatement l'identifiant, puis nettoyez les expositions dans les journaux, conversations, issues et l'historique Git. Supprimer seulement le fichier actuel ne suffit pas à rappeler un Secret déjà diffusé.

## Source officielle

- [Cloud environments: variables and secrets](https://learn.chatgpt.com/docs/environments/cloud-environments)
