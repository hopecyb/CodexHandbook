---
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11 ; échantillon local fourni."
  summary: "L'aperçu n'écrit rien ; une copie temporaire répète les déplacements, le retour arrière élément par élément et le refus en cas de conflit."
  evidence:
    - label: "Échantillon, critères de validation et relance"
      href: /downloads/file-organizer/README.md
assets:
  - path: /downloads/file-organizer/file-organizer-1.0.0.zip
    purpose: "Aperçu de 6 fichiers, 3 déplacements approuvés et retour arrière sur une copie"
    license: CC0-1.0
    version: 1.0.0
title: Contexte des fichiers et dossiers
description: Indiquer les fichiers pertinents et éviter les informations sans rapport.
locale: fr
source_locale: zh-CN
source_revision: '102caf2'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 20
---

Ne dites pas seulement « modifie ceci ». Indiquez aussi à Codex quels fichiers consulter et lesquels laisser de côté.

Vous savez peut-être que le problème se trouve dans un dossier précis. Sans périmètre clair, Codex risque d'inclure des fichiers sans rapport.

<span id="organize-files"></span>

## Ranger des fichiers en désordre : d'abord un aperçu

Votre bureau contient deux reçus de même nom, l'un de 36 yuans, l'autre de 30. Vous voulez classer les documents, pas que Codex devine lequel garder. [Télécharger l'exercice de rangement (ZIP)](/downloads/file-organizer/file-organizer-1.0.0.zip), décompressez-le et ouvrez le dossier fourni. Entraînez-vous sur ses 6 fichiers, pas sur votre dossier de téléchargements. Noms et contenus sont en chinois simplifié.

<figure class="workshop-illustration">
  <img src="/illustrations/en/organize-files.webp" srcset="/illustrations/en/organize-files-560.webp 560w, /illustrations/en/organize-files.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Deux reçus portant le même cachet rond sont à des endroits différents, sur le bureau et dans un casier, près d'une liste de tri modifiable." loading="lazy" decoding="async">
  <figcaption>Un même nom n'autorise pas à écraser. Notez d'abord l'emplacement actuel des deux dans l'aperçu, puis décidez quoi déplacer.</figcaption>
</figure>

Le paquet a deux règles de nommage : `纪要-*.md` (comptes rendus) va dans `会议`, `票据-*.csv` (reçus) dans `账单`. Faites correspondre les noms d'origine sans convertir les caractères.

**Lecture seule d'abord ; envoyez ceci à Codex :**

```text
Lis d'abord les règles de classement de README.md, puis lis seulement starter/inbox et liste pour chaque fichier son emplacement actuel, la destination proposée et la raison. Les deux règles de préfixe ne valent que pour la racine ; garde les noms de dossiers cibles tels qu'ils figurent dans le paquet ; ne touche pas aux fichiers déjà dans des sous-dossiers. En cas de doublon de nom ou d'usage incertain, laisse le fichier en place et indique la question à me poser. Mets l'aperçu dans la conversation et arrête-toi : ne déplace, ne crée et ne supprime rien.
```

**Vous approuvez :** comparez avec `solution/preview.csv` : 3 fichiers peuvent être déplacés ; les reçus de même nom, le reçu déjà classé et la note d'usage incertain restent en place. Si l'un des reçus homonymes est marqué « écraser » ou « dédoublonner », renvoyez la liste sans rien exécuter.

Après vérification, envoyez : **« J'approuve ces 3 éléments. Lance `python3 scripts/organize.py rehearse --approve` à la racine du paquet et montre-moi les déplacements réels et le résultat du retour arrière. »** Le script n'organise qu'une copie temporaire créée pour l'occasion. Vérifiez deux points : seuls les 3 éléments de la liste ont été déplacés ; après retour arrière, chemins, dossiers et contenus sont identiques au départ.

## Pourquoi le périmètre compte

Quand le périmètre est trop large, plusieurs problèmes apparaissent souvent :

- Codex lit de nombreux fichiers sans rapport
- Des informations inutiles occupent le contexte
- Un fichier similaire est pris pour la cible
- Les modifications dépassent ce que vous attendiez

Le contexte des fichiers et dossiers sert à fixer cette limite.

## Pourquoi délimiter les fichiers

Imaginez que vous guidiez quelqu'un vers un document dans un bureau :

- « Va le chercher » peut l'amener à fouiller la moitié de l'étage
- « Regarde seulement dans le dossier bleu de la troisième armoire » est bien plus efficace

C'est pareil pour Codex. Plus le périmètre est clair, moins il doit deviner.

## Un exemple simple

Nommez les chemins concernés :

```text
Lis uniquement src/components/Button.tsx et son fichier de test. Ne parcours pas tout le dépôt.
```

Cette phrase précise :

- Où chercher
- Où ne pas chercher
- Qu'il ne faut pas élargir le périmètre de sa propre initiative

## Idées reçues

### 1. Faut-il citer autant de fichiers liés que possible ?

Trop peu de fichiers obligent à deviner ; trop de fichiers diluent l'essentiel.
Mieux vaut fournir **uniquement ce qui est vraiment nécessaire à la tâche actuelle**.

### 2. Que faire si je ne sais pas où sont les fichiers concernés ?

Demandez d'abord à Codex de réduire le périmètre, en précisant le but :

```text
Commence par trouver les fichiers liés au style du bouton de connexion. Ne modifie encore rien.
```

Localiser avant d'agir est généralement plus fiable que de fouiller tout le dépôt et de modifier au passage.

### 3. Puis-je ne pas préciser de périmètre et laisser Codex tout trouver ?

Il peut chercher, mais cela entraîne souvent :

- Plus de fichiers lus
- Plus de temps
- Davantage de fichiers similaires pris en compte
- Un risque accru de modifications inattendues

### 4. Faut-il indiquer à la fois les dossiers et les fichiers ?

Pas nécessairement, mais soyez aussi précis que possible.

- Vous connaissez le fichier : nommez-le directement
- Vous connaissez seulement la zone : nommez le dossier
- Vous ne savez pas du tout : demandez d'abord uniquement de localiser et d'expliquer

## Trois précisions utiles dans le prompt

Si vous craignez que Codex modifie trop de choses, précisez :

1. Quels fichiers ou dossiers consulter
2. Quels endroits ne pas parcourir
3. Quels fichiers seront concernés, avant toute modification

Dans un IDE, vérifiez aussi que la racine de l'espace de travail est la bonne.

## Une formulation prête à l'emploi

Par exemple :

```text
Commence par regarder uniquement `src/pages/home/` et `src/components/Hero.tsx`.
Ne parcours pas `backend/` ni `scripts/`.
Si d'autres fichiers sont nécessaires, explique-moi pourquoi avant de continuer.
```

Délimiter les fichiers pour Codex réduit les suppositions, le bruit et les modifications involontaires.
