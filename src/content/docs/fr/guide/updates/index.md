---
title: Mises à jour et corrections du manuel
description: Consultez les modifications du manuel, les exercices concernés, les limites de vérification et la procédure de signalement liée à une page précise.
contentType: reference
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: Rédigé d'après le contenu actuel du dépôt et les journaux d'exécution. Il s'agit des changements du manuel, pas des nouveautés produit d'OpenAI ni d'une confirmation de déploiement public.
locale: fr
source_locale: zh-CN
source_revision: 'dc211fe'
translation_status: draft
translated_at: '2026-12-22'
---
Cette page indique ce qui a changé dans le manuel, les opérations concernées et ce qui a été vérifié. Les dates correspondent à la préparation du contenu ; pour l'état réel de publication, référez-vous à la version du site que vous consultez. Pour les changements de fonctionnalités, consultez les sources officielles citées dans les tutoriels concernés.

<span id="twelve-topics"></span>

## 2026-11-30 : comment lire les 12 ajouts ?

Inutile de tout lire. Si vous débutez, regardez les trois premiers ; si vous avez déjà des fichiers à traiter, choisissez selon la tâche. Les six nouveaux paquets d'exercices sont dans leurs pages, sans connexion ni envoi de vos documents.

| Type | Votre problème | Ce que vous en tirez |
|---|---|---|
| Schéma | [Après avoir fermé la discussion, que reste-t-il ?](/fr/guide/foundations/threads-tasks-and-projects/#state-after-close) | Une image distinguant historique, dossier de travail, commits Git et résultats cloud |
| Guide de décision | [Confier à Codex, écrire un script ou faire soi-même ?](/fr/guide/start-here/what-is-codex/#choose-human-script-or-codex) | Isoler l'étape à confier selon les conséquences, la vérifiabilité et la répétition |
| Aide-mémoire des versions | [Je faisais ainsi : faut-il changer ?](/fr/guide/updates/#migration-quick-reference) | Ancienne formule, clients concernés et vérification sans lancer de vraie tâche |
| Développement | [Corriger un bug de panier sous Windows](/fr/cases/use-cases/software-development/fix-a-bug-with-verification/#powershell-cart) | Vérifier les tests rouges et verts sur une copie en PowerShell |
| Documentation | [Traduction périmée, lien cassé ou sens modifié ?](/fr/cases/use-cases/content-creation/refactor-docs-with-review/#translation-drift) | Un relevé qui sépare contrôles automatiques et jugement humain |
| Lecture | [Deux PDF : quels articles ont vraiment changé ?](/fr/guide/files-and-artifacts/pdf-and-documents/#pdf-change-review) | Changements réels, simples déplacements et preuves manquantes, listés à part |
| Migration | [Passer de Claude Code ou Cursor à Codex](/fr/guide/choose-your-client/#agent-import) | Migrer un élément et vérifier qu'il agit dans le nouveau client |
| Fichiers | [Ranger des fichiers : que faire des doublons de nom ?](/fr/guide/context/file-and-folder-context/#organize-files) | Un plan avec aperçu, sans écrasement, et les étapes de retour |
| Collaboration | [Transformer les propos d'une réunion en actions](/fr/cases/workflows/artifact-first-work/#meeting-actions) | Distinguer engagements, suggestions et points ouverts, sans engager autrui |
| Recherche | [Qui a dit les 20 retours ?](/fr/cases/use-cases/research-and-learning/#feedback-evidence) | Dédoublonner par utilisateur ; garder les causes différentes et les avis minoritaires |
| Web | [Valider une page d'événement sans souris](/fr/cases/build-a-website/#keyboard-event) | Un parcours clavier reproductible et le relevé du focus avant et après |
| Jugement de livraison | [Livreriez-vous ce résultat tel quel ?](/fr/guide/quality/definition-of-done/#delivery-verdict) | Décider d'abord, puis vérifier les champs clés avec les mots d'origine |

<span id="migration-quick-reference"></span>

## Je faisais ainsi : faut-il changer ?

Voyez d'abord si le changement vient d'une **version du produit** ou d'une **correction du manuel**. Le tableau a été vérifié au 2026-11-30 ; cela ne veut pas dire que tout est sorti ce jour-là. En CLI, lancez `codex --version` puis comparez avec l'aide de votre client. Pour vérifier un usage, inutile d'envoyer une tâche ou de changer les permissions.

<figure class="workshop-illustration">
  <img src="/illustrations/en/migration-quick-reference.webp" srcset="/illustrations/en/migration-quick-reference-560.webp 560w, /illustrations/en/migration-quick-reference.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Deux plans mécaniques de versions différentes côte à côte, avec une jauge pour contrôler le nouveau." loading="lazy" decoding="async">
  <figcaption>Contrôlez les versions comme on relit des plans : séparez l'ancienne formule, le nouvel usage et votre environnement.</figcaption>
</figure>

| Ancien usage ou ancienne formule | Quoi faire maintenant | Points d'entrée concernés | Comment vérifier |
|---|---|---|---|
| D'anciens scripts écrivent `codex exec --full-auto` | La CLI 0.147.0 a retiré ce paramètre. Pour écrire dans l'espace de travail, utilisez `--sandbox workspace-write` comme l'indiquent les notes ; vérifiez à part la politique d'approbation et ne passez pas à l'absence d'approbation. | Scripts CLI non interactifs ; l'application de bureau n'a pas de ligne de commande à recopier. | Regardez les options de sandbox dans `codex exec --help` dans l'environnement réel du script, sans tâche. Voir les [notes 0.147.0](https://github.com/openai/codex/releases/tag/rust-v0.147.0). |
| Changer d'outil oblige à déplacer toute la configuration à la main | Les versions avec import permettent de ne choisir que le nécessaire ; essayez d'abord une règle sans information sensible. | L'Import du bureau et `/import` en CLI ne sont pas la même interface. | Lisez les sources et types de l'aperçu d'import ; sans point d'entrée, gardez l'ancienne configuration. Voir la [mise à jour du 11 août](https://learn.chatgpt.com/docs/changelog) et les [étapes de migration](/fr/guide/choose-your-client/#agent-import). |
| « Renommer une discussion avec `/title` », « voir la file avec `codex queue` » | Le premier règle le titre du terminal ; pour la discussion, `/rename`. Le second envoie un message à une session existante, ce n'est pas une consultation en lecture seule. | Commandes interactives CLI et sous-commandes du terminal ; pas des boutons web. **Correction du manuel.** | Tapez `/` dans la saisie pour lire les descriptions ; dans le terminal, lisez seulement `--thread` et `--message` dans `codex queue --help`, sans envoi d'essai. Voir la [liste officielle](https://learn.chatgpt.com/docs/developer-commands?surface=cli). |
| Attendre une demande d'approbation comme preuve d'écriture | L'espace de travail et les permissions décident s'il faut une approbation. Regardez le fichier ou le diff réel plutôt que la fenêtre. | CLI locale / application de bureau ; les environnements gérés suivent aussi la politique de l'organisation. **Correction du manuel.** | Vérifiez mode et dossier ; après la tâche, consultez le fichier en lecture seule. Voir la [documentation officielle](https://learn.chatgpt.com/docs/agent-approvals-security) et la [première tâche](/fr/guide/getting-started/run-your-first-task/). |

## 2026-11-30 · Approbations, dossiers d’exercice et tableau comparatif

- Pour la [première tâche](/fr/guide/getting-started/run-your-first-task/), vérifiez le dossier et le fichier avant d’envoyer la demande, puis examinez les différences. Une écriture ne déclenche pas systématiquement une demande d’approbation. Voir les [modes d’approbation et le bac à sable](/fr/guide/cli/approvals-and-sandbox/).
- Le [cas du panier](/fr/cases/use-cases/software-development/fix-a-bug-with-verification/) et le [parcours développeur](/fr/guide/learning-paths/developer/) partent de la racine de l’exercice : copiez `starter/` dans `work/` et testez `work/cart.test.js` avant et après la correction. Si vous avez suivi l’ancienne version, conservez vos modifications et repartez d’une copie intacte, sans écraser l’existant.
- Le [répertoire des cas](/fr/cases/) précise le matériel à préparer ; le [parcours débutant](/fr/guide/learning-paths/beginner/) ne liste que le contenu à télécharger. La [comparaison de prompts](/fr/prompts/comparison-lab/) distingue les 12 exécutions observées de conclusions générales sur les performances.
- Le [comparatif de fonctionnalités](/fr/cases/use-cases/research-and-learning/competitive-feature-matrix/) propose des sources hors ligne, un tableau vierge et un corrigé. Sur six cellules, une présente des sources contradictoires et une manque d’informations ; indiquez ce qu’il faudrait pour trancher dans chaque cas.
- La [référence CLI](/fr/guide/reference/commands/) distingue l’envoi d’un message de la consultation d’une file ; les [commandes obliques](/fr/guide/reference/slash-commands/) distinguent le titre du terminal du nom du chat. La [revue de PR](/fr/cases/review-a-pr/) utilise le nom déclaré dans le paquet : `$scoped-review`.

## 2026-09-18 : exercices réalisables et limites de vérification

| Changement | Conséquence pour les lecteurs | Compte rendu |
|---|---|---|
| Le [rapport hebdomadaire des ventes](/fr/cases/analyze-a-spreadsheet/) comporte désormais entrées et livrables complets | Téléchargez 46 lignes de données synthétiques pour pratiquer remboursements, dédoublonnage et variation d'une période à l'autre | [Contrôle indépendant des calculs](/downloads/sales-weekly-report/record.md) |
| L'[article fondé sur des sources](/fr/cases/write-an-article/) inclut une carte des faits et des documents contradictoires | Gardez les inconnues et ne présentez pas une interview synthétique comme un témoignage réel | [Contrôles des sources et de la structure](/downloads/source-backed-article/validation/record.md) |
| La [présentation](/fr/cases/create-a-slide-deck/) fournit PPTX, PDF et aperçu de huit pages | Examinez le texte modifiable et l'apparence des diapositives ; la compatibilité avec tous les logiciels n'est pas garantie | [Compte rendu logiciel et rendu](/downloads/article-to-slides/validation/record.md) |
| Le [parcours créateur](/fr/guide/learning-paths/creator/) et le [parcours développeur](/fr/guide/learning-paths/developer/) suivent désormais les livrables | Chaque étape comprend documents, critères d'acceptation et suite ; les développeurs peuvent noter tests rouges puis verts | [Compte rendu de reprise du parcours développeur](/downloads/developer-path/run-record.json) |
| [Quatre types de Skill](/fr/skills/examples/) ont des paquets complets à télécharger | Revue, rédaction, recherche et automatisation comportent références et contrôles ; les échantillons de déclenchement ne sont pas des mesures de routage | « Environnement de vérification et preuves » sur chaque page détaillée |
| Le [triage d'Issues](/fr/cases/use-cases/team-automation/issue-triage-suggestions/) corrige son schéma et son seuil de mise en service | « Trois échantillons et 80 % d'accord » ne justifient plus une mise en service ; une revue humaine reste conseillée | [Essai à blanc](/downloads/issue-triage/validation/record.md) |
| La [vérification de liens](/fr/cases/use-cases/team-automation/scheduled-link-check/) et la [récupération après échec](/fr/guide/reference/troubleshooting/failure-recovery-lab/) incluent des supports exécutés | Reproduisez erreurs locales et récupération ; les liens externes, la planification réelle et les échecs de connexion restent non testés | [Compte rendu de récupération](/downloads/failure-recovery/validation/record.md) |

## 2026-09-18 : filtrage des cas et navigation des parcours

Le [répertoire des cas](/fr/cases/) permet de filtrer par type de tâche et mot-clé, avec des URL filtrées partageables. Les cartes tirent livrables et état de vérification des métadonnées des cas. Dans les versions chinoises simplifiée et traditionnelle, la barre latérale des parcours affiche seulement le parcours actuel, ses étapes et l'aide associée ; la vue d'ensemble débutant est épinglée en premier et les cinq étapes sont numérotées. Un résultat vide peut être réinitialisé. Sans scripts, tous les cas restent consultables.

## 2026-09-18 : douze exécutions de comparaison de prompts

Les [trois comparaisons de prompts](/fr/prompts/comparison-lab/) comprennent désormais deux exécutions réelles de A et de B pour un rapport de ventes, un article fondé sur des sources et une correction de bug, avec livrables, durée et notes par critère. Le [paquet de résultats](/downloads/prompt-comparison-results/prompt-comparison-results-1.0.0.zip) conserve erreurs d'outil, champs manquants dans les journaux et hash de chemins anonymisés. L'Agent principal a évalué sans aveuglement, les modèles réellement utilisés sont inconnus et ces données ne prouvent ni taux de réussite général ni gain de temps.

## 2026-09-18 : exercice complet de création de site

Le [cas de création de site](/fr/cases/build-a-website/) inclut besoins fixes, page HTML initiale, résultat de référence, modèle d'acceptation et panne d'ancre de bouton. La page de référence a été contrôlée sur ordinateur et à 375 px de largeur ; les corrections et journaux de liens sont conservés. Aucun déploiement, inscription ni effet du modèle n'est revendiqué.

## 2026-09-18 : point d'entrée chinois recentré

La page d'accueil organise tâches, parcours par rôle, recherche d'aide et ressources réutilisables, en supprimant les répétitions sur le positionnement et les capacités. La navigation principale en chinois simplifié et traditionnel met en avant tâches, parcours et références. La feuille de route passe dans le menu des ressources ; la version mobile propose les mêmes entrées.

## 2026-09-18 : supports fixes pour débutants et exercice de récupération

Le [parcours débutant en cinq étapes](/fr/guide/learning-paths/beginner/) utilise un même jeu de documents synthétiques sur un événement, une annonce de référence, quatre exemples d'erreur et des modèles de revue et de passation. L'exercice va de la lecture seule et d'une modification de fichier à la restauration réelle d'une copie. Le journal de script de l'auteur démontre uniquement les opérations sur les fichiers ; aucune évaluation indépendante de modèle ni réussite de lecteurs n'est établie.

## 2026-09-18 : dates de la feuille de route et exercices pratiques

La [feuille de route des applications d'IA](/fr/ai-roadmap/) distingue désormais articles de recherche, lancements de produit, articles d'ingénierie et sujets de projet non classés par première date de publication. Chaque sujet propose des sources précises et un exercice. La date d'un article ne représente plus la généralisation dans le secteur, et un contrôle de structure d'un paquet Skill ne vaut pas test de déclenchement dans le client. Les anciennes URL sont conservées ; les anciens mois et années ne sont pas des dates d'événements actuels. Chaque sujet fournit dans son texte des liens vers les sources et ses limites d'application.

## 2026-09-18 : clarifications contre les erreurs de lecture

- L'entrée des tarifs devient « Référence de prix ». Les relevés sourcés dans leur devise d'origine sont séparés des inconnues ; une estimation ne sert plus à classer les prix mondiaux. Vérifiez le prix affiché par le vendeur avant d'acheter.
- Les pages concernées expliquent désormais directement dans le texte leurs sources, leur domaine d’application et la portée des exécutions réelles. « Exécuté » ne concerne que les scripts et environnements indiqués ; ce n’est pas un taux de fiabilité des sorties du modèle.
- La [priorité des instructions](/fr/guide/context/context-priority/) distingue rôles des messages, découverte des instructions du projet et permissions d'exécution, sans affirmer globalement que les instructions les plus récentes ou strictes l'emportent toujours.
- Les pages [SDK](/fr/guide/developer-platform/sdk-overview/) et [Webhook](/fr/guide/developer-platform/webhooks/overview/) distinguent exécution locale, service auto-hébergé et conception des rappels ; elles ne présentent pas des interfaces proposées comme des contrats officiels.
- Les [niveaux de tâche](/fr/prompts/ask-for-a-plan/) distinguent exécution directe, planification préalable et approbation d'action, sans imposer une pause à chaque étape.

Les pages concernées décrivent leurs sources et leurs limites dans le texte. Ce résumé ne constitue pas une référence complète des interfaces.

## Signaler un problème sur une page

Chaque page du manuel comporte dans son pied de page un lien localisé « Signaler un problème sur cette page (brouillon GitHub) ». Il inclut seulement le titre et le chemin de la page, puis ouvre un brouillon d’Issue public qui n’a pas encore été envoyé. Vérifiez-le avant de l’envoyer vous-même ; un compte GitHub est nécessaire.

Indiquez la section, le contenu attendu et actuel, l’environnement nécessaire et les sources publiques. Retirez les clés API, données de compte, chemins privés, données client et journaux non anonymisés. Le brouillon ne collecte pas les données des tâches et n’inclut pas la chaîne de requête de la page.

Sans compte GitHub, copiez le chemin et la description du problème dans une note locale, puis demandez à une personne disposant de l’accès de l’envoyer. Aucun délai de réponse n’est garanti et aucun message n’est envoyé automatiquement.

## Traitement par les responsables du manuel

Après reproduction ou vérification des sources, notez pourquoi le signalement est accepté, corrigé ou encore incertain. Si vous modifiez un fait produit, mettez à jour le texte et ses éléments de preuve sans marquer comme actualisées des pages sans rapport. Si vous modifiez un exercice, synchronisez les documents source, le paquet téléchargeable et l’article. Quand une conclusion antérieure devient invalide, expliquez l’impact de l’ancienne méthode et les étapes de migration, pas seulement une « amélioration du contenu ».

Lors de la mise à jour de cette page, liez les pages concernées et les sources publiques, et indiquez ce qui n’a pas encore été testé. C’est le journal des changements d’un manuel communautaire, pas les notes de version officielles d’OpenAI.
