---
title: Index de dépannage
description: Choisissez une piste de dépannage selon le symptôme, l’étape de l’échec et les preuves observables.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Les pages du site sur la CLI, l’authentification, les permissions, Cloud et MCP ont été recoupées ; cette page oriente selon les symptômes, sans affirmer avoir reproduit des pannes de compte ou de client.
  evidence:
    - label: Dépannage CLI
      href: /guide/cli/troubleshooting/
    - label: Connexion et authentification
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Dépannage Cloud
      href: /guide/web-and-cloud/troubleshooting/
    - label: Dépannage MCP
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 110
locale: fr
source_locale: zh-CN
source_revision: '2532231'
translation_status: draft
translated_at: 2026-11-30
---

Si vous ignorez s’il faut chercher dans l’App, la CLI, l’IDE ou Cloud, ce tableau vous oriente vers la prochaine page. Repérez **la première étape qui échoue** : installation, connexion, démarrage, exécution ou acceptation. Ne réinstallez pas tout en changeant configuration et modèle simultanément.

## Symptôme → page à consulter

| Symptôme | Preuves à confirmer d’abord | Page à consulter | À éviter pour l’instant |
|---|---|---|---|
| Installation impossible ou commande introuvable | Client, système et méthode d’installation ; la CLI affiche-t-elle l’aide ? | [Installer la CLI](/fr/guide/getting-started/install-cli/) · [Dépannage de l’application de bureau](/fr/guide/desktop-app/troubleshooting/) · [Dépannage IDE](/fr/guide/ide/troubleshooting/) | Réinstaller tous les clients ensemble |
| Connexion ou authentification impossible | Identité active, espace de travail, erreur expurgée et étape concernée | [Connexion et authentification](/fr/guide/getting-started/sign-in-and-authentication/) | Coller fichiers de connexion ou clés |
| Modèle ou fonctionnalité indisponible après connexion | Accès du compte, abonnement, rôle, utilisation et règles administrateur | [Comptes et accès](/fr/guide/getting-started/account-plans-and-access/) · [Choix du modèle](/fr/guide/reference/model-selection/) | Traiter une limite d’accès comme un échec d’installation |
| Démarrage ou configuration CLI anormal | Version, sortie de l’aide et dernier changement isolé de configuration | [Dépannage CLI](/fr/guide/cli/troubleshooting/) · [Bases de la configuration](/fr/guide/customization/configuration/config-basics/) | Supprimer toute la configuration |
| Fichier introuvable ou mauvais répertoire modifié | Répertoire de travail réel et chemin relatif d’entrée | [Dépannage CLI](/fr/guide/cli/troubleshooting/) | Demander à l’Agent de recréer l’entrée manquante |
| Écriture ou opération d’outil refusée | Cible, action refusée et réglages des permissions | [Permissions et approbations](/fr/guide/foundations/permissions-and-approvals/) · [Approbations et bac à sable CLI](/fr/guide/cli/approvals-and-sandbox/) | Accorder toutes les permissions pour effacer le message |
| Lecture et écriture possibles, réseau en échec | Domaine nécessaire, lieu d’exécution et étape d’échec | [Bac à sable et réseau](/fr/guide/foundations/sandbox-and-network/) · [Accès Internet Cloud](/fr/guide/web-and-cloud/internet-access/) | Déduire l’accès réseau des permissions de fichiers |
| Échec du clonage ou de la préparation Cloud | Autorisation du dépôt et journaux de préparation | [Connecter GitHub](/fr/guide/web-and-cloud/connect-github/) · [Dépannage Cloud](/fr/guide/web-and-cloud/troubleshooting/) | Modifier directement le code métier |
| Variables manquantes dans Cloud ou échec de PR | Noms et portée des variables, branche cible et message original | [Secrets et variables](/fr/guide/web-and-cloud/secrets-and-variables/) · [Créer une PR](/fr/guide/web-and-cloud/create-pull-requests/) | Afficher un secret ou désactiver la protection de branche |
| MCP ne démarre pas, outils absents ou délai dépassé | Couche en échec : configuration, démarrage, authentification ou appel | [Dépannage MCP](/fr/skills/mcp/debugging-mcp/) | Mettre à jour tous les serveurs en même temps |
| Contraintes oubliées ou contexte confus dans une longue tâche | Objectif actuel, fichiers nécessaires, instructions contradictoires ou répétées | [Garder le cap](/fr/guide/context/keep-context-focused/) · [Compression du contexte](/fr/guide/context/compaction/) | Ajouter encore toute l’ancienne conversation |
| Exécution terminée mais résultat incorrect, ou échec exec | Diff réel, statut de sortie, livrables et contrôle indépendant | [Examiner le résultat](/fr/guide/getting-started/review-the-result/) · [Mode non interactif](/fr/guide/cli/non-interactive-mode/) · [Dépannage des prompts](/fr/prompts/prompt-debugging/) | Accepter le résultat sur le seul mot « terminé » |
| Fichiers endommagés ou modifications hors périmètre | État antérieur, travail préexistant et diff de la tâche | [Annuler et récupérer](/fr/guide/getting-started/undo-and-recover/) | Réinitialiser tout l’espace de travail |
| Règles inactives ou permissions différentes après migration | Règles source et cible, portée et diff de migration | [Migrer depuis d’autres outils](/fr/guide/reference/migrate-from-other-tools/) | Supposer qu’un renommage assure une compatibilité totale |
| Interface ou facturation à choisir | Lieu de travail, mode de connexion et facturation | [Choisir un client](/fr/guide/choose-your-client/) · [Questions fréquentes](/fr/guide/reference/faq/) | Confondre choix d’outil et correction de panne |

## Du relevé minimal au contrôle à une seule variable

Exemple minimal : « La CLI affiche l’aide ; la lecture de `README.md` depuis la copie d’exercice signale un fichier introuvable. » Vérifiez d’abord le répertoire au lieu de vous reconnecter immédiatement.

Pour un relevé complet, copiez ce modèle après avoir retiré les informations privées :

```text
Client et version :
Système et répertoire de travail :
Fichiers d’entrée et périmètre de modification autorisé :
Commande réelle ou manipulation minimale :
Résultat attendu :
Résultat réel, statut de sortie et journaux expurgés :
Première étape en échec :
Unique élément changé pendant cet essai :
Résultat du nouveau contrôle et points non vérifiés :
```

Mauvais exemple : « Cela ne marche pas, j’ai déjà changé modèle, réseau et configuration. » Reformulation : « Conserve l’erreur originale ; garde modèle, entrée et réseau identiques, corrige uniquement le répertoire de démarrage, puis réessaie. »

Comparez les résultats avant et après sur la même entrée minimale. Si l’essai échoue, annulez son unique changement et gardez les preuves, sans écraser le travail préexistant. Pour les opérations précises, voir la [référence des erreurs et messages](/fr/guide/reference/error-reference/) ; pour les réponses courtes, voir la [FAQ](/fr/guide/reference/faq/).

## Suivre des exercices avec journaux

Les [cinq exercices documentés de récupération après échec](/fr/guide/reference/troubleshooting/failure-recovery-lab/) proposent des entrées téléchargeables et de vrais journaux de commandes : modification indue de la source, numéros de citation, association des entrées aux suggestions, périmètre de répertoire et état corrompu. Chaque cas comprend une correction à une variable et une trace de restauration ; ce sont des exercices locaux conçus pour l’apprentissage, pas des incidents de connexion client ou de réseau.

## Si la cause reste inconnue

Consultez les [ressources officielles](/fr/guide/reference/official-resources/) avec le relevé expurgé ci-dessus. Ne présentez pas une cause inconnue comme un défaut produit confirmé, ni des étapes de restauration non exécutées comme une réussite constatée.
