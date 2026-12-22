---
caseCategory: creation
directoryOrder: 40
title: 'Créer un site web : des informations événementielles à une page prévisualisable'
description: Téléchargez les exigences, une page de départ et un exemple final pour travailler la mise en page adaptative, le clavier et la réparation reproductible d’un bouton.
contentType: case
audiences: [creator, developer]
level: beginner
outputs: [html, markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Page de référence d'origine : Python 3.12.11 / Darwin arm64, navigateur intégré de Codex, écran de bureau et étroit ; exercice clavier : Playwright 1.62.1 / Chromium 153.0.8010.12, 1280 × 720."
  summary: "La page de référence et la panne de lien ont été vérifiées en septembre ; l'exercice clavier ajouté en novembre a été mesuré avant et après correction avec la même suite de touches. Cela ne vaut ni compatibilité entre navigateurs, ni conformité d'accessibilité, ni réussite par des lecteurs."
  evidence:
    - label: "Revue dans le navigateur et corrections visuelles réelles"
      href: /downloads/reading-event/validation/browser-review.md
    - label: "Journal de la panne de lien et de sa réparation"
      href: /downloads/reading-event/validation/recovery.json
    - label: "Relevé touche par touche de la panne clavier et de sa correction"
      href: /downloads/keyboard-event/validation/record.md
assets:
  - path: /downloads/reading-event/reading-event-1.0.0.zip
    purpose: "Exigences fixes, faits fictifs, HTML de départ, page de référence, échantillon fautif, modèle de recette et scripts de vérification"
    license: CC0-1.0
    version: 1.0.0
  - path: /downloads/keyboard-event/keyboard-event-1.0.0.zip
    purpose: "Page avec panne clavier, page corrigée, fiche de recette et trace du focus pour le même événement fictif"
    license: CC0-1.0
    version: 1.0.0
locale: fr
source_locale: zh-CN
translation_status: draft
translated_at: '2026-12-22'
source_revision: '9931f4a'
---

Transformez les informations d’un événement en site d’une page ouvrable dans un navigateur. Vous livrerez une page statique locale et un compte rendu de validation. L’événement et le lieu sont fictifs ; le mode d’inscription reste à déterminer.

[Télécharger le dossier complet](/downloads/reading-event/reading-event-1.0.0.zip) · [Ouvrir la page de référence](/downloads/reading-event/solution/index.html) · [Lire la présentation des fichiers](/downloads/reading-event/README.md)

## Objectif et préparation

La page présente l’événement, l’horaire, le lieu, la capacité, le prix, les préparatifs et les points à confirmer. Le bouton principal renvoie uniquement aux modalités de participation sur cette même page ; il ne doit pas faire croire que l’inscription est ouverte.

Après extraction, copiez `starter` dans un nouveau dossier `work` et autorisez le modèle à modifier uniquement `work/index.html`. Fournissez `facts.md`, `brief.md` et `prompt.md` à la racine du dossier comme entrées en lecture seule. Ne consultez `solution` qu’une fois votre travail terminé. Le HTML s’ouvre directement dans un navigateur, sans dépendance front-end.

Pour utiliser un serveur local, suivez la commande Python facultative du README. Si le port est occupé, choisissez-en un libre sans arrêter un service inconnu.

## Soumettre la tâche

```text
À partir de facts.md et brief.md, terminez le fichier index.html actuel pour
créer une page consacrée à une rencontre de lecture. Ne modifiez que index.html ;
utilisez HTML et CSS intégré, sans nouvelle dépendance, accès réseau, déploiement
ni envoi. Le mode d’inscription doit rester « à confirmer » ; le bouton principal
renvoie seulement aux modalités de participation sur cette page. À la fin,
vérifiez l’affichage bureau et étroit à 375 px, le focus clavier et les liens
internes. Indiquez les contrôles réellement effectués et les points inachevés ;
ne déclarez pas réussis des contrôles non exécutés.
```

Le [schéma de mise en page](/downloads/reading-event/wireframe.md) décrit l’ordre de lecture en deux colonnes sur ordinateur et une seule sur mobile. Les couleurs et la décoration peuvent varier, mais les faits, les inconnues et les critères de validation doivent rester exacts.

## Vérifier le résultat

| Contrôle | Critère de validation |
|---|---|
| Faits | 17 octobre 2026, 14 h 00–15 h 30, salle de lecture fictive, 18 personnes, gratuité et livre apporté volontairement : tout correspond aux documents |
| Inconnues | L’inscription reste à confirmer ; aucun QR code, numéro de téléphone ou lien inventé |
| Mobile | Lisible à 375 px, sans débordement horizontal |
| Interaction | La touche Tab atteint le bouton principal, le focus est visible ; Entrée ou un clic mène aux modalités de participation |
| Portée | Seul `work/index.html` a changé ; aucune dépendance, aucun formulaire de collecte ni publication externe |

Copiez le [modèle de validation](/downloads/reading-event/review-template.md) hors du dossier de travail et renseignez vos propres résultats. La page de référence a été rédigée par l’auteur ; son compte rendu ne remplace pas la validation du résultat produit ici par le modèle.

## Reproduire et réparer un bouton défectueux

Dans le dossier, le bouton de `fixtures/broken.html` pointe à tort vers `#signup`, alors que la section réelle est `#participation`. La page semble complète, mais le bouton n’atteint pas sa destination.

Exécution facultative :

```sh
python3 validation/reproduce.py
```

Dans un dossier temporaire, le reproducteur vérifie la page défectueuse, quitte avec le code 1 et signale `missing-fragment`. Il ne remplace ensuite que le `href`, relance le contrôle et quitte avec le code 0. Le fichier d’origine reste intact. Le [journal conservé](/downloads/reading-event/validation/recovery.json) contient les deux résultats.

Ne « réparez » pas le problème en supprimant le bouton ou en ignorant le contrôle. Corrigez seulement le lien cible, puis cliquez pour vérifier. Le script de liens ne peut juger ni la conception, ni les faits, ni l’expérience au clavier ; vérifiez-les séparément.

<span id="keyboard-event"></span>

## Recetter la page de l'événement sans souris

L'adresse du lien est bonne cette fois, mais une personne qui n'utilise que le clavier peut-elle l'atteindre ? [Télécharger l'exercice de recette au clavier](/downloads/keyboard-event/keyboard-event-1.0.0.zip). Il reprend la même rencontre fictive avec une autre panne ; inutile de modifier la page de la section précédente, et il n'y a aucune vraie inscription. Les documents sont en chinois simplifié.

<figure class="workshop-illustration">
  <img src="/illustrations/en/keyboard-event.webp" srcset="/illustrations/en/keyboard-event-560.webp 560w, /illustrations/en/keyboard-event.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="La touche Tab d'un clavier est reliée à une page d'événement, avec un cadre de focus autour d'un lien de la page." loading="lazy" decoding="async">
  <figcaption>Regardez le cadre de focus avant d'appuyer sur la touche suivante. L'illustration n'est pas une capture réelle ; fiez-vous à la page d'exercice.</figcaption>
</figure>

**Soyez d'abord un visiteur.** Copiez `starter/` vers `work/` et enregistrez une copie de la [fiche de recette](/downloads/keyboard-event/review.md). Ouvrez `work/index.html` dans un nouvel onglet de navigateur de bureau, à partir d'une adresse sans fragment `#`. N'utilisez jamais la souris ; suivez le cadre de focus, le contour qui montre où agira la prochaine touche.

| Touches successives | Que devez-vous voir si tout va bien ? |
|---|---|
| `Tab` → `Tab` | « 跳到主要内容 » (aller au contenu) apparaît d'abord ; au second appui, le cadre doit être sur « 查看参与说明 » (voir les modalités). |
| `Shift+Tab` → `Tab` | Vous revenez au lien d'évitement puis de nouveau au lien principal, sans saut ni blocage. |
| `Enter` | Le focus passe à la section « 参与说明 » et l'adresse se termine par `#participation` ; il y est toujours écrit que le mode d'inscription n'est pas fixé. |
| `Tab` → `Enter` | Le cadre va sur « 回到活动标题 » (retour au titre) ; après activation, le focus revient au titre et l'adresse se termine par `#event-title`. |

Sur la page fautive, **le deuxième Tab saute le lien principal** et tombe sur « 回到活动标题 », plus bas. Notez la première touche qui s'écarte et le point d'arrivée réel, puis transmettez-le à Codex ; dire seulement « le bouton est cassé » risque de le pousser à corriger une adresse qui était juste.

```text
Corrige uniquement work/index.html : deux appuis sur Tab depuis le haut de page sautent « 查看参与说明 » et arrivent sur « 回到活动标题 ».
Conserve les href, les informations sur l'événement et le cadre de focus ; n'ajoute pas de formulaire, ne te connecte pas au réseau et n'envoie rien.
Trouve l'attribut qui retire le lien principal de l'ordre de tabulation. Après la modification, liste les touches à retester et laisse vide tout résultat non vérifié réellement.
```

**Après correction, refaites tout le parcours.** La [correction de référence](/downloads/keyboard-event/solution/index.html) retire seulement `tabindex="-1"` du lien principal, qui, doté d'un `href`, retrouve l'ordre de tabulation normal. Ne faites pas de rechercher-remplacer sur toute la page : la section de destination garde cet attribut pour recevoir le focus lors des sauts internes sans ajouter d'arrêt de tabulation. Ouvrez un autre onglet, refaites les sept touches du tableau et notez les deux résultats côte à côte.

Le [relevé mesuré](/downloads/keyboard-event/validation/record.md) donne le focus et l'adresse à chaque étape, avant et après, sur le même Chromium. Si votre premier Tab part dans la barre d'outils, vérifiez que la page a le focus et que le navigateur autorise la tabulation sur les liens ; notez la différence d'environnement. Réussir ce seul parcours ne constitue pas une recette d'accessibilité avec lecteur d'écran, sur tous les navigateurs ou sur tout un site.

## Correction visuelle réelle et limites de vérification

Lors du premier contrôle mobile de l’auteur, le texte décoratif d’un livre débordait de sa carte. L’auteur a ajusté la taille de police et les marges intérieures en vue étroite, puis revérifié. Les observations sur ordinateur et mobile, le focus clavier, le bouton principal et les faits F1–F7 figurent dans la [revue du navigateur](/downloads/reading-event/validation/browser-review.md).

Cet exercice n’a pas testé tous les navigateurs, un téléphone physique, l’usage complet d’un lecteur d’écran ni la réussite de lecteurs indépendants. Aucun site n’a été publié et aucun taux de réussite du modèle n’a été mesuré. Avant toute publication, confirmez séparément l’hébergement, le contenu public et l’autorisation de déploiement.

Suite : [examiner les différences](/fr/guide/quality/review-diffs/) · [laboratoire de reprise après échec](/fr/guide/reference/troubleshooting/failure-recovery-lab/)
