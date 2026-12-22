---
title: Dépannage de Cloud
description: Diagnostiquez les échecs Cloud dans les couches dépôt, setup, réseau, Agent et livraison.
locale: fr
source_locale: zh-CN
source_revision: '3d184ce'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 80
legacyVerification:
  status: verified
  products: Cloud
  checkedAt: '2026-11-19'
---

Relancer une tâche Cloud prend plus de temps, mais n'ajoute ni autorisation, ni dépendance, ni configuration réseau manquantes. Commencez par identifier l'étape qui échoue.

## Triage en cinq couches

| Étape | Symptôme courant | Premier contrôle |
|---|---|---|
| Connexion du dépôt | Dépôt absent, erreur 403, branche absente | Périmètre d'autorisation GitHub, politique de l'organisation, branche de départ |
| Conteneur/setup | `command not found`, échec d'installation d'une dépendance | Runtime fixé, script de setup, Secret |
| Réseau de l'Agent | Le setup télécharge correctement, mais `curl` échoue dans l'Agent | Accès Agent sur Off par défaut, allowlist, méthodes HTTP |
| Exécution de l'Agent | Modifications hors périmètre, commande de test absente | Périmètre du prompt, `AGENTS.md`, journal du travail |
| Livraison | Diff incomplet, impossible d'ouvrir une PR | État de la branche, droits d'écriture, règles de protection |

## Conserver d'abord les preuves

Consignez le dépôt, le commit de départ, le nom de l'environnement, l'étape en échec, la première erreur significative et la commande complète. Ne conservez pas uniquement « exit 1 ».

```text
Environnement : api-node22
Point de départ : main@abc123
Phase : setup
Commande : pnpm install --frozen-lockfile
Première erreur : ERR_PNPM_FETCH_401 ...
Différence locale : ~/.npmrc est utilisé en local ; NPM_TOKEN n’est pas configuré dans Cloud
```

Ce relevé indique une piste de correction au lieu de forcer l'exécution suivante à deviner à nouveau.

## Échecs fréquents

### Le programme lit un placeholder et la requête d'authentification échoue encore

Vérifiez d'abord qu'il s'agit bien d'un network secret, puis que la requête est en HTTPS, que le domaine et le port sont autorisés et que l'outil place réellement le placeholder à l'emplacement d'authentification attendu. La valeur d'origine d'un network secret est substituée par le proxy dans les requêtes correspondantes et n'est pas remise directement au programme. Si le programme doit lire la valeur d'origine, réexaminez l'usage d'une direct environment variable à portée très réduite, au lieu de traiter le placeholder comme un identifiant invalide.

### Le setup accède à Internet, mais pas l'Agent

C'est également le comportement par défaut. Si la tâche exige réellement un accès Internet pendant la phase Agent, activez-le pour l'environnement, limitez les domaines et les méthodes, puis examinez les journaux.

### Les dépendances en cache sont obsolètes

Toute modification du setup, de la maintenance, des variables ou des Secrets invalide automatiquement le cache. Lorsque des changements dans le dépôt rendent le cache incompatible, utilisez **Reset cache** sur la page de l'environnement. Pour un environnement d'équipe partagé, évaluez d'abord les conséquences pour les autres utilisateurs.

### Le local est vert, mais Cloud est rouge

Comparez les versions de Node/Python, les lockfiles, les dépendances système, la configuration locale masquée, les services VPN ou localhost et la casse des chemins. Transformez ces différences en règles explicites de setup et de dépôt.

### La révision de PR ne s'est pas exécutée

Vérifiez la configuration Cloud du dépôt, l'activation de Code review, le commentaire exact `@codex review` et les autorisations de l'intégration GitHub. Les révisions automatiques doivent également être activées séparément.

## Quand revenir en local

Si le problème dépend d'un service local, ou si deux exécutions consécutives réparent l'environnement plutôt que le code métier, reproduisez-le d'abord en local. Ajoutez les commandes, versions et tests qui ont réussi à `AGENTS.md` ou au setup avant de déléguer de nouveau.

## Acceptation après correction

- [ ] Le même environnement s'exécute plusieurs fois depuis un point de départ propre.
- [ ] La correction ne masque pas le problème par un accès élargi au dépôt ou un réseau sans restriction.
- [ ] Les journaux n'exposent aucun Secret.
- [ ] Une personne révise toujours le diff et les tests du résultat.

## Sources officielles

- [Environnements Cloud](https://learn.chatgpt.com/docs/environments/cloud-environments)
- [Accès Internet de l'Agent](https://learn.chatgpt.com/docs/cloud/internet-access)
- [Codex Cloud](https://learn.chatgpt.com/docs/cloud)
