# Feuille de route

> Vision et chronologie conservées. Pour l’ordre des prochains travaux, voir [MVP actif](MVP_ROADMAP.md).

## Premier essai M1 livré le 13 décembre 2026

[La traversée de Boisvert](../multiplayer/README.md) couvre deux identités invitées, une route, la visibilité de proximité, le stock commun et la reprise sur redémarrage. Depuis la v0.13.4-m1, chaque capitaine peut choisir et corriger son cap dans le secteur des deux ports. La v0.13.5-m1 ajoute les achats concurrents de vivres à Boisvert. La v0.13.6-m1 ajoute la revente à Port-Libre et la marge par lot.

## Orientation prioritaire — MVP multijoueur (10 décembre 2026)

[Cinq ateliers de recentrage détaillés](workshops/mvp-multiplayer/README.md) : propositions à valider avant conception serveur minimale. Périmètre et rythme expérimentaux, aucune nouvelle mécanique déclarée livrée.

Le besoin utilisateur est de livrer un jeu simple, agréable et multijoueur avant les approfondissements. [Proposition de périmètre et jalons MVP](specs/MULTIPLAYER_MVP.md) : stabilisation ciblée, vertical slice serveur, boucles partagées, pré-alpha puis extensions. Les spécifications v0.14–20 ci-dessous restent la vision long terme, pas des prérequis automatiques de la première alpha. Le gate intégral v0.20 s'applique à la qualification complète ; un gate alpha réduit A0–A5 est proposé, détails à valider. Les paragraphes historiques imposant l'intégralité de v0.20 avant serveur sont donc à lire comme l'ancien ordre de réalisation, non la nouvelle priorité. Aucune modification du code ni de version.

| Version | Périmètre |
| --- | --- |
| v0.8 | Missions maritimes et logistique — livrée |
| v0.9 | Économie procédurale et trafic marchand étendu — livrée |
| v0.9.1 | Compétences, capacités et délégation — livrée |
| v0.9.2 | Apprentissage, formation et spécialisation de l’équipage — livrée |
| v0.10 | Aventures, épaves, trésors, météo et rencontres — livrée |
| v0.11 | Piraterie et combat naval — livrée |
| v0.12 | Construction navale et artisanat — livrée |
| v0.13 | Consolidation du MVP gameplay — livrée |
| v0.13.2 | [Première traversée tactile et archipels](specs/FIRST_PASSAGE.md) — prototype solo hors ligne |
| v0.13.1 | Premier mobilier graphique du pont — livrée |
| v0.14 — P0 | Économie et chaînes de production — conception validée, [spécification v0.14](specs/V0.14.md), non implémentée |
| v0.15 — P0 | Autonomie des PNJ et gestion humaine de l’équipage — conception validée, [spécification v0.15](specs/V0.15.md), non implémentée |
| v0.16 — P1 | Monde maritime, piraterie, combat libre et abordage — conception validée, [spécification](specs/V0.16.md), non implémentée |
| v0.17 — P1 | Réputation, factions et institutions — conception validée, [spécification](specs/V0.17.md), non implémentée |
| v0.18 — P1 | Missions émergentes et circulation de l’information — conception consolidée, [spécification](specs/V0.18.md), non implémentée |
| v0.19 — P2 | Construction et personnalisation des navires — conception documentée, [spécification](specs/V0.19.md), non implémentée |
| v0.20 — P0 transversal | Consolidation, simulation et équilibrage global — conception documentée, [spécification](specs/V0.20.md), non implémentée |
| Dès v0.14 — P0 transversal | Structuration du moteur, observabilité, laboratoire et administration (LAB-00 à LAB-09) |
| En parallèle | Art Pack Pilot 01 : pipeline et intégration progressive des sprites ([spécifications](ASSET_INTEGRATION.md)) |
| Phase suivante | Architecture serveur persistante |
| v1.0 | Première alpha multijoueur |

Les flottes, la colonisation, les compagnies avancées, la géopolitique, les races multiples et les matérias restent hors du périmètre immédiat.

## Chantier DEV — Qualification du développeur local (P0 immédiat)

Décision du 9 décembre 2026 : qualifier la production de code métier local avant d'industrialiser la CI. Voir [issue #1](https://github.com/Ryxeuf/archipel/issues/1). Environnement installé : CachyOS, i7-10700K, 32 Go DDR4, RTX 3070 8 Go, Ollama et OpenCode, modèle archipel-coder (Qwen3-Coder 30B Q4_K_M), contexte OpenCode 32K. Lecture et édition validées ; exécution et réparation autonomes des tests non démontrées.

- DEV-AGENT-01 : établir une référence verte avec `python3 tools/verify.py`, injecter une régression métier réversible dans un worktree de test sans publication, constater un échec reproductible, puis faire corriger l'agent à partir du diagnostic seul. Vérifier indépendamment le diff, le test ciblé et la suite complète ; tests et garde-fous inchangés.
- DEV-AGENT-02 : réaliser un petit ticket métier réel avec critères d'acceptation indépendants, puis un ticket multifichier. Mesurer durée, tentatives, erreurs, tests et réussite sans assistance.
- DEV-AGENT-03 : exécution non interactive, worker mono-tâche et boucle locale de correction bornée (3 tentatives proposées). Le code de sortie des contrôles et les invariants priment sur les déclarations du modèle. Régénérer le HTML autonome si nécessaire. Aucun commit/push automatique tant que les garde-fous ne sont pas validés.
- DEV-INFRA : connecter les tickets Ready autorisés au worker, protéger main, finaliser la CI manuellement ou autrement, ouvrir les PR après contrôles locaux, réparer les échecs CI et fusionner automatiquement uniquement après checks obligatoires. La CI reste indispensable avant activation de la publication autonome, mais n'est plus le sujet du benchmark du modèle. Les changements de garde-fous nécessitent une validation humaine.

Aucune garantie d'absence totale de bugs ; les critères indépendants, les tests de non-régression et la traçabilité constituent les conditions de livraison. Les priorités gameplay et LAB restent inchangées.

## v0.9.1 — Compétences, capacités et délégation

Objectif : faire du recrutement un choix qui ouvre de nouvelles possibilités, au-delà des seuls bonus de performance. Conserver un jeu sans classes imposées et sans points d’action.

- Ajouter les compétences individuelles du capitaine et conserver celles des marins. Appliquer les mêmes règles aux personnages joueurs et PNJ.
- Centraliser les prérequis des actions dans un registre de capacités : compétence minimale, disponibilité et affectation de l’exécutant, équipement et poste de travail si nécessaires. Autoriser la délégation à un marin qualifié ; ne pas cumuler automatiquement les compétences de tous les membres.
- Distinguer une action de planification ponctuelle d’une tâche continue. Un personnage ne peut pas exercer simultanément plusieurs tâches incompatibles ; préserver la possibilité de voyager seul sur une petite embarcation.
- Commencer par la navigation : consultation de la carte globale depuis la Table des cartes, navigation manuelle et retour à Port-Libre accessibles à tous ; cap automatique vers un autre lieu connu, planification multi-escales et prévisions avancées progressivement accessibles grâce au capitaine ou à un navigateur qualifié. Les seuils de compétence (par exemple 20/40/60 sur 100) sont provisoires et configurables.
- Ne pas effacer les cartes acquises, les découvertes ni les missions lorsqu’une compétence manque. Une route déjà planifiée reste mémorisée ; le navire peut poursuivre son cap engagé. La perte d’un spécialiste, une réaffectation ou un impayé bloque la nouvelle planification concernée, pas le retour de sécurité. Préserver la possibilité de réaliser le contrat v0.8 en navigation manuelle ou avec un spécialiste accessible.
- Afficher les capacités disponibles et expliquer les prérequis manquants dans l’interface et à la taverne. Vérifier les conditions aussi dans les fonctions métier, pas seulement dans les boutons.
- Migrer les sauvegardes v0.9 sans supprimer les acquis ; documenter les compétences initiales et garantir la compatibilité avec les règles d’interface existantes. Préserver les marchés, missions, itinéraires et marchands régionaux.

**Critères de validation :** comparer un capitaine novice, un capitaine qualifié et un novice accompagné d’un navigateur ; vérifier les changements d’affectation, l’impayé, l’absence d’équipement lorsque pertinent, la poursuite d’un cap, le retour au port d’origine, les sauvegardes et la mission longue distance sans laboratoire. Couvrir les régressions v0.9 et les interactions mobiles.

## v0.9.2 — Apprentissage, formation et spécialisation

- Progression individuelle par la pratique effective, avec rendement décroissant aux niveaux élevés ; permettre au capitaine et aux marins d’apprendre plusieurs métiers.
- Introduire une première forme de transmission des compétences entre personnages, par formation et/ou observation, avec coût en temps et conditions de disponibilité. Les connaissances acquises restent au personnage après le départ de son formateur.
- Généraliser progressivement les capacités aux compétences déjà présentes : pêche, vigie, entretien et récolte, puis aux futurs métiers. Les techniques avancées peuvent demander des outils et des postes spécifiques.
- Préparer les tâches collectives exigeant plusieurs personnages et les futurs arbitrages entre postes, sans développer maintenant les combats, la fatigue ou les blessures.
- Mesurer la polyvalence et l’intérêt des spécialistes. Ne pas imposer de plafond global de maîtrise, de classes ni de perte de compétence par inactivité à ce stade ; réévaluer un éventuel plafond après les tests d’équilibrage.

**Critères de validation :** progression liée à une activité réellement effectuée, formation sans duplication ni progression gratuite en boucle, conservation des compétences en sauvegarde, capacité nouvellement acquise utilisable sans le formateur et intérêt mesurable de la délégation.

## v0.10 — Aventures, épaves, trésors, météo et rencontres

La piste **Le dernier fanal** relie une rumeur à Port-Libre, une épave et un trésor à terre. Les repères conservés avec la sauvegarde utilisent les cartes existantes. Deux rencontres commerciales à portée et un bulletin déterministe ajoutent des décisions pendant la traversée. La météo influe sur le mouvement et les estimations d’expédition.

## v0.11 — Piraterie et combat naval

La Patrouille des Brisants introduit un affrontement à tours depuis la carte maritime. La coque et la trésorerie conservent les conséquences du combat. La navigation reprend depuis la position de l’affrontement.

## v0.12 — Construction navale et artisanat

Les pièces de bord alimentent les commandes de deux coques, orientées transport et vitesse. Les commandes et la coque montée suivent la sauvegarde et les règles de cale existantes.

## v0.13 — Consolidation du MVP gameplay

Le suivi des activités est rassemblé dans le journal des missions. La reprise de partie privilégie la sauvegarde locale valide la plus récente et permet l’export du fichier illisible. La compatibilité est vérifiée sur des parcours qui enchaînent les systèmes du jeu.

Le prototype HTML est prolongé par les chantiers v0.14 à v0.20 avant l’architecture serveur persistante. Le chantier graphique se poursuit en parallèle.

## Extension du prototype HTML — priorités et règles de livraison

Décision du 8 décembre 2026 : poursuivre la validation des mécaniques dans le prototype autonome avant de figer l’architecture serveur. P0 = fondations ou validation indispensable, P1 = boucles de gameplay structurantes, P2 = enrichissement. L’ordre des versions respecte les dépendances ; le laboratoire P0 démarre dès v0.14, sans attendre v0.20. Les numéros sont prévisionnels. Les règles détaillées, seuils et paramètres non encore arbitrés ne constituent pas des spécifications définitives.

La conception est menée séparément de l’implémentation : documenter les arbitrages dans GAME_RULES.md et, si nécessaire, dans des spécifications dédiées avant de lancer chaque lot. Aucun chantier ci-dessous n’est marqué livré par cette mise à jour.

### Socle transversal — P0, dès v0.14

- Conserver le HTML autonome hors ligne, l’export JSON, la migration des sauvegardes, le mode laboratoire, la carte hybride déterministe et la cartographie individuelle. Pas de classes imposées ni de points d’action.
- Extraire progressivement les règles métier du rendu et du DOM ; commandes validées dans le moteur, événements observables, horloge explicite et aléatoire reproductible. Réutiliser les mêmes règles pour joueur et PNJ sauf exceptions documentées.
- Définir avant les activités passives : cadence de simulation, progression pendant les absences, ordres persistants, mise en sécurité et conséquences de la déconnexion. Prototyper ces cas via l’avance contrôlée du temps ; ne pas supposer que le HTML continue à tourner fermé.
- Pour chaque version : spécification validée, règles configurables, migration sans perte d’acquis, tests déterministes et scénarios jouables sans laboratoire, vérification hors ligne et mobile, rapport de tests et mise à jour documentaire. Conserver les anciens sprites en secours. Aucun backend, compte utilisateur ou synchronisation réseau requis.
- Laboratoire évolutif : pause, pas à pas, accélération, graines reproductibles, observation des stocks, flux monétaires, décisions et événements ; comparer une situation de référence et des perturbations.

## Chantier transversal LAB — Observabilité, laboratoire et administration (P0 dès v0.14)

Demande du 9 décembre 2026 : disposer d'un centre de contrôle du monde en temps réel, d'outils d'analyse et d'expérimentation selon les règles effectivement implémentées. Étendre le laboratoire existant sans remplacer les parcours joueur. Le découpage ci-dessous constitue un backlog proposé, non une livraison ni une validation de nouvelles règles métier.

### Modes et architecture
- Joueur : informations et actions limitées aux connaissances, capacités et droits du personnage. Laboratoire : vue omnisciente, expériences isolées. Administration : supervision et interventions explicites, journalisées. Interface commune possible pour les deux derniers modes.
- Moteur unique, horloge logique, RNG contrôlé, commandes validées, événements structurés, identifiants stables, registre des règles/paramètres et version du moteur. Aucune règle métier dupliquée dans l'interface. Les outils annoncent les capacités réellement disponibles ; fonctionnalité future désactivée et expliquée, jamais simulée fictivement comme livrée.
- Séparer lecture, commandes normales, commandes de scénario et corrections administratives. Journal des interventions (acteur, date logique, motif, avant/après). Expériences sur copies par défaut ; confirmation des opérations destructrices. Préserver la sauvegarde joueur et l'autonomie hors ligne. Futur serveur : autorisation côté serveur, pas seulement masquage UI.

### Backlog incrémental
| Lot | Priorité / échéance | Contenu et résultat attendu |
| --- | --- | --- |
| LAB-00 | P0 avant ou avec v0.14 A | Inventaire du laboratoire existant et des systèmes livrés, catalogue capacités, séparation des modes, inspection en lecture seule, journal de simulation, socle de commandes et horloge |
| LAB-01 | P0 v0.14 A | Pause/reprise, tick, avance par durée, vitesses configurables, avance par condition avec limite, snapshots, restauration, fork isolé, seed et export/import JSON ; replay si état RNG et commandes reproductibles |
| LAB-02 | P0 v0.14 A–C | Carte omnisciente et filtres, suivi d'entités, navires/ports/ressources/routes, inspecteurs navigation (cap, trajectoire, vent, courant si implémentés), journal filtrable et chronologie |
| LAB-03 | P0 v0.14 B–D | Stocks, prix, flux, production, consommation, réservations, transport, comptabilité, provenance, pénuries, alertes invariants, graphiques et export CSV/JSON |
| LAB-04 | P0 v0.14 D | Catalogue de scénarios et perturbations compatibles avec les règles, préconditions, portée, durée et intensité ; comparaison référence/perturbation, suivi des conséquences, retour au snapshot |
| LAB-05 | P0 v0.15 A–J | Inspecteur PNJ : identité, mémoire, connaissances, besoins, objectifs, Utility AI (candidats, scores, raisons, prérequis), plans, relations, tâches, historique et échecs ; suivi d'un acteur et comparaison |
| LAB-06 | P1 v0.14–0.20 | Administration : recherche/filtrage, inspection état brut, création/modification contrôlée, téléportation de test, réparations, audit, sauvegardes, diagnostics, permissions et distinction intervention hors règles |
| LAB-07 | P1 v0.16–0.19 | Inspecteurs combat, factions, témoins/information, missions, chantiers et configurations de navires ; instrumentation livrée avec chaque mécanique |
| LAB-08 | P0 sous-ensemble v0.16, finalisation v0.20 | Simulation sans rendu, campagnes multi-graines, scénarios A/B, balayage des paramètres, statistiques, rapports, comparaison interversions, profiling CPU/mémoire/ticks/sauvegarde, tests de régression et invariants |
| LAB-09 | P0 phase serveur | Console de supervision sécurisée, rôles joueur/observateur/GM/admin, audit durable, métriques et alertes, sauvegarde/restauration, maintenance et actions autorisées côté serveur |

### Scénarios et critères de recette
- Catalogue initial selon capacités existantes : trajet commercial, variation météo, avarie/combat existant, rupture de vivres, changement d'équipage, progression des compétences, découverte et retour au port. Puis pénurie/reprise, arrêt de production, choc de demande, immobilisation de trafic, comportements PNJ, conflits et propagation d'information à mesure de leur implémentation.
- Injection normale = commande/événement traité par les règles ; modification exceptionnelle = intervention identifiée, jamais confondue avec un résultat naturel. Les paramètres expérimentaux sont versionnés, exportables et isolés des valeurs par défaut.
- À état, version, paramètres, seed et commandes identiques, les vitesses de simulation et le mode sans rendu doivent produire un résultat métier identique. Replay déterministe à valider avant de le déclarer disponible. Avance bornée et annulable ; aucune simulation supposée active quand le HTML est fermé.
- Réussir un parcours joueur sans privilège, basculer en lecture seule sans mutation, cloner une sauvegarde et vérifier que l'original reste intact, reproduire une expérience, déclencher un point d'arrêt, exporter les résultats, identifier une violation d'invariant et retrouver ses événements causaux.
- Chaque nouvelle mécanique doit exposer état, commandes/événements, règles et paramètres actifs, diagnostics, indicateurs, scénario de recette, invariants et limites de l'outil. Un lot n'est livré qu'après tests et documentation ; pas de nouveaux systèmes métier inventés pour remplir un tableau de bord.

## v0.14 — Économie et chaînes de production (P0)

Les sept ateliers de conception économique sont validés (134 décisions, 8 décembre 2026). [Référentiel cible](design/ECONOMY.md). [Spécification fonctionnelle et recette](specs/V0.14.md). La conception est terminée pour ce périmètre ; l'implémentation n'a pas commencé. Les paramètres restent à calibrer.

- A : fondations, inventaires et gisements communs, recettes, établissements fixes.
- B : marchés locaux, offres et réservations, propriété/localisation, entrepôts simples, population agrégée, travail/salaires, monnaie et fiscalité simple, migration.
- C : trafic autonome sans déclenchement par découverte, ordres simples, pénurie et reprise.
- D : temps configurable, rattrapage simulé, laboratoire, UI et recette 30/90 jours. Les contrôles et le laboratoire commencent dès A.

Critères bloquants : conservation comptable, aucune duplication ni stock négatif, événements déterministes, pénurie/reprise réelle, compatibilité sauvegardes et parcours existants, HTML autonome et mobile. Voir les 26 scénarios de recette dans le cahier des charges (A01–D08). Aucun backend. La cadence expérimentale 4 h/jour n'est pas la cadence par défaut livrée.

## v0.15 — Autonomie des PNJ et gestion humaine de l’équipage (P0)

Dépend de la v0.14 reçue. Neuf ateliers validés : 307 principes, plus arbitrage incapacité temporaire (mortalité définitive reportée). [Référentiel](design/NPC_AUTONOMY.md), [spécification](specs/V0.15.md), [backlog de 43 tickets](specs/V0.15_BACKLOG.md). Conception terminée pour le périmètre borné ; réalisation non commencée.

- A : identité, personnalité et valeurs.
- B : mémoire, connaissances et projections.
- C : aspirations, motivations et objectifs.
- D : Utility AI, planification bornée, exécution persistante.
- E : besoins, fatigue, moral, blessures simples et incapacité temporaire.
- F : relations, loyauté, confiance et réputation locale simple.
- G : recrutement, apprentissage, carrières et mobilité réelle.
- H : commandement, quarts, tâches, mandats et succession opérationnelle.
- I : coopération, griefs et organisations existantes.
- J : laboratoire, migration et recette, transversal dès A.

**Validation :** conservation économique et démographique, décisions déterministes et limitées aux connaissances, aucun double emploi ni dépassement de mandat, progression réelle, reprise après échec et sauvegarde, solo et parcours historiques préservés, simulations 30/90 jours multi-graines, HTML hors ligne et mobile. Pas de LLM obligatoire, de mortalité définitive, de nouveau combat ni de flotte complète. Les valeurs sont expérimentales. Les extensions restent dans les chantiers suivants.

## v0.16 — Monde maritime, piraterie, combat libre et abordage (P1)

Onze ateliers validés le 9 décembre 2026 : 634 principes, total 1 075 avec v0.14/15. [Référentiel](design/MARITIME_WORLD.md), [spécification](specs/V0.16.md), [backlog de 53 tickets](specs/V0.16_BACKLOG.md), [recette](specs/V0.16_TEST_PLAN.md). Non implémentée ; dépend de la réception v0.14 et v0.15.

- A : Fondations maritimes.
- B : Rencontres.
- C : Équipements et combat naval.
- D : Intégrité et équipage.
- E : Abordage.
- F : Résolution et captivité.
- G : Patrimoine et prises.
- H : Santé et continuité.
- I : Autonomie et équilibre.
- J : Laboratoire et recette transversaux — transversal dès A, extension de LAB-00 à LAB-09.

Arbitrages : temps réel tactique à pas fixes sur horloge commune ; vent et météo seulement ; dégâts localisés, pas de voies d'eau ; commandement hybride ; abordage physique ; reddition contraignante, captivité jouable ; propriété distincte de possession, contrats hybrides et net distribuable ; possession multiple simple sans flotte complète ; incapacité temporaire pour tous, personnage principal conservé, reprise financée ; IA déterministe, difficulté et économie émergentes.

Recette : invariants, reprise après défaite, simulations sans joueur 1/30/90 jours sur au moins trois graines, comparaison des modes d'exécution, migration, mobile/hors ligne. Aucun LLM ni serveur requis. LAB-07 est livré avec les mécanismes correspondants, sous-ensemble headless/campagnes de LAB-08 anticipé en v0.16, finalisation en v0.20.

## v0.17 — Réputation, factions et institutions (P1)

Dépend de v0.14–16 reçues. Douze ateliers validés : [référentiel](design/INSTITUTIONAL_WORLD.md), [spécification](specs/V0.17.md), [60 tickets et dépendances](specs/V0.17_BACKLOG.md), [87 scénarios de recette](specs/V0.17_TEST_PLAN.md). Non implémentée.

Lots : A identité/réputation, B organisations/gouvernance, C diplomatie, D territoires/lois, E information/enquêtes, F sécurité, G justice, H course/commissions, I commerce institutionnel, J évolution politique, K intégration/recette. K01/02 transversaux dès A/E ; respecter le graphe plutôt que l'ordre alphabétique. Qualification de l'agent local DEV préservée.

Socle borné : institutions régionales et acteurs indépendants, droits et mandats, traités, juridictions, lois versionnées, témoins et preuves, patrouilles et contrôle, garde et justice simple, primes provisionnées, prises, douanes/embargos et marchés communs, influence et transitions politiques simples. Même moteur, aucun LLM requis. Gouvernance complexe, conquête/colonisation avancée, flottes, courrier détaillé, finance et mortalité reportés.

Recette : invariants, absence d'omniscience, continuité Port-Libre et détention (délai et mécanisme à arbitrer avant G06), migration, mobile/hors ligne, campagnes 1/30/90/365 j >=3 graines ; 1825 j exploratoires. LAB-07 institutionnel livré par domaine, LAB-08 campagnes étendues, finalisation v0.20. Aucun résultat de test encore acquis.

## v0.18 — Missions émergentes et circulation de l’information (P1)

Dépend de v0.14–17 reçues. [Douze ateliers](design/EMERGENT_MISSIONS.md), [spécification](specs/V0.18.md), [62 tickets](specs/V0.18_BACKLOG.md), [100 scénarios](specs/V0.18_TEST_PLAN.md). Atelier 1 validé, approfondissements 2–12 sous validation globale ; non implémentée.

Lots : A besoins, B cycle de vie, C financement, D transport tiers, E exploration/secours, F services, G connaissances/cartes, H courrier, I marché de l'information, J autonomie, K interfaces, L intégration. L01/02 transversaux dès A/G ; ordre exact selon graphe. Réutiliser commissions, preuves, contrats, activités et messages de v0.17, sans moteur parallèle. Missions écrites et exploration libre préservées, aucune quantité minimale d'offres, résultat négatif possible selon clause. Courrier physique et relais simples, licences simples, pas de finance/logistique avancée, LLM obligatoire ni serveur.

**Recette :** conservation fonds/quantités/garde et droits, résolution et traitement uniques, provenance et connaissance limitée, reprise et migrations, mobile/hors ligne, monde autonome sans quota, Port-Libre ; campagnes 1/30/90/365 j >=3 graines, 1825 exploratoire. LAB-07 missions et information, LAB-08 campagnes ; seuils techniques à mesurer, aucun test exécuté.

## v0.19 — Construction et personnalisation des navires (P2)

Douze ateliers conçus sous validation globale du 10 décembre 2026 ; non implémentés. [Référentiel](design/SHIP_CUSTOMIZATION.md), [spécification](specs/V0.19.md), [42 tickets](specs/V0.19_BACKLOG.md), [82 scénarios](specs/V0.19_TEST_PLAN.md). Dépend des socles v0.14–18 reçus.

Lots A architecture, B gréement, C masse/stabilité, D espaces/circulation, E stations, F stockage, G habitation, H intégrité, I construction, J transformation, K visuels, L autonomie et recette. L01/02 transversaux dès A. Coques et plans modulaires, masse/volume et stabilité abstraite, grille et espaces reliés, stations et couchettes accessibles, chantier réel, patrimoine conservé, spécialisations libres, fallback graphique. Pas de physique navale avancée, courants, marées, voies d'eau, pompes, incendies, mortalité ou flottes avancées.

Recette : conservation, aucune superposition invalide, accès et affectations réels, coûts/délais et compromis mesurés, migration, mobile/offline, 144 campagnes 1/30/90/365 j sur trois graines, 1825 exploratoire ; aucun test exécuté.

## v0.20 — Consolidation, simulation et équilibrage global (P0 transversal)

Douze ateliers conçus sous validation globale. [Référentiel](design/WORLD_QUALIFICATION.md), [spécification](specs/V0.20.md), [49 tickets](specs/V0.20_BACKLOG.md), [118 scénarios](specs/V0.20_TEST_PLAN.md). Non implémentée, non reçue ; dépend des versions v0.14–19 effectivement livrées. Préserver qualification DEV et chantier graphique.

Lots A cohérence, B temporalité, C économie, D autonomie/continuité, E navigation/risques, F institutions/information, G missions/logistique, H navires, I LOD/performance, J laboratoire, K UX/migrations, L passage serveur. J01 transversal dès A. LAB-00–08 finalisés, LAB-09 phase serveur. Matrice 18 profils ×3 graines ×4 horizons (1/30/90/365 j) =216 exécutions, 26244 jours logiques ; 9 exploratoires à 1825 j, total 225/42669 hors variantes. Les campagnes antérieures restent requises.

**Gate serveur :** G0 couverture réelle, G1 invariants zéro violation, G2 déterminisme et reprise, G3 jouabilité et continuité, G4 performances/accessibilité/offline, G5 laboratoire et qualification DEV, G6 portabilité et concurrence simulée. Tous PASS avec preuves ; aucun report silencieux, aucun seuil technique fictif. Cadence et bornes anti-blocage à éprouver avant réception. [Programme serveur](specs/SERVER_DESIGN_PLAN.md) préparé, aucun backend ni stack définitive. Aucun test exécuté.

## Chantiers complémentaires validés en cible (non numérotés)

À planifier par dépendances et valeur de gameplay ; ne pas en faire des prérequis automatiques de l'alpha. La consolidation v0.20 porte sur les fonctionnalités effectivement livrées. Priorités proposées, non arbitrages de calendrier.

| Priorité | Chantier | Prérequis / contenu |
| --- | --- | --- |
| P1 | Entrepreneuriat et gestion déléguée | v0.14–0.15 ; acquisition, location, création, revente, faillite/liquidation, reprise, responsabilité limitée et garanties |
| P1 | Temps avancé et hivernage | v0.15–0.16 ; quarts, besoins, ordres conditionnels répétés, sécurité contextuelle et absences |
| P1 | Ressources et filières approfondies | v0.14–0.15 ; prospection, replantation, outils/usure, qualité, péremption, nouveaux biens |
| P1 | Droits d'exploitation et fiscalité régionale | v0.17 ; concessions, réglementation, contrebande, collectivités |
| P2 | Finance et banques | v0.14 + propriété ; monnaie physique, garde/placement, crédit financé, lettres de change, faillites, frappe et éventuel change |
| P2 | Démographie et migrations | v0.14–0.15 ; population, transport de passagers, logements, besoins et mobilité |
| P2 | Immobilier et construction terrestre | entrepreneuriat + droits ; terrains, bâtiments, capacités, reconversion |
| P2 | Développement des localités | démographie + construction ; croissance, déclin, abandon, reprise, chroniques |
| P2 | Organisations et flottes avancées | v0.15 + entrepreneuriat + v0.17–0.18 ; compagnies, gouvernance, parts, fusion/scission, mandats en cascade, coordination distante |
| P2 | Santé et cycle de vie avancés | v0.15–0.16 + démographie ; eau/nutrition, maladies, séquelles, vieillissement biologique distinct configurable, mortalité commune avec succession et continuité, héritage |
| P2 | Navigation et avaries avancées | v0.16 + v0.19 ; courants, marées, profondeur, voies d'eau/inondation, pompes et incendies |
| P2 | Incarnation et succession | santé/cycle de vie + organisations ; incarnation hybride, séquelles rares, héritage et transmission, sans dynastie obligatoire |
| P2 | Mobilité professionnelle avancée | v0.15 + entrepreneuriat ; joueur salarié d'un PNJ, aisance liée à pratique, retraite et carrières avancées |
| P3 | Territoires et colonisation | localités + factions ; hors périmètre immédiat |

v0.18 doit intégrer le financement réel des missions, le transport pour tiers et la circulation datée des informations. v0.20 vérifiera la cohérence des niveaux de simulation, les absences et l'équilibrage ; toute fonctionnalité non livrée reste un chantier futur, pas une promesse de version.

## Phase serveur persistante puis v1.0

[Programme de conception serveur](specs/SERVER_DESIGN_PLAN.md) proposé ; réalisation conditionnée aux gates v0.20. Après validation du prototype : autorité serveur, persistance, authentification, concurrence des commandes, reprise après déconnexion, synchronisation des vues et protection contre la triche. Alpha multijoueur seulement après vérification des interactions entre plusieurs joueurs et PNJ. Ne pas anticiper ici le choix définitif de base de données, transport réseau ou framework.

## Chantier graphique transversal — Art Pack Pilot 01

Le chantier graphique, engagé pendant v0.9.1/v0.9.2, continue indépendamment des versions métier. Priorité : terminer les raccords et bâtiments G1, valider une variante animée G3, compléter G2 puis étendre G4 selon les besoins du gameplay. Les huit planches Pilot 01 comprennent 72 visuels, dont 13 personnages statiques et des variantes.

- G0 — Importer les sources et l'inventaire, nettoyer l'alpha, découper et normaliser les PNG ; produire un manifeste d'assets et une chaîne d'incorporation hors ligne reproductible.
- G1 — Scène témoin Port-Libre et île sauvage : ressources et bâtiments, tuiles raccordables, états épuisés, lisibilité et interactions préservées.
- G2 — Pont et équipements : Table des cartes, réserve, établi et couchettes dans le témoin. Les cases, la profondeur et les effets des équipements sont conservés. [Recette du pont](TEST_GRAPHICS_G2.md).
- G3 — Personnages : portraits puis atlas de marche quatre directions, quatre trames par direction, identité et équipement découplés des compétences ; calques modulaires progressivement.
- G4 — Étendre aux visuels d'aventures, de combat et de construction au rythme des fonctionnalités correspondantes.

**Critères de validation :** intégrer progressivement en conservant les sprites historiques en secours ; comparer les scènes sur ordinateur et mobile ; vérifier ancrages, transparence, ordre de profondeur, clics et cheminements, sauvegarde, poids et performances ; conserver le HTML autonome sans réseau et réussir les tests de non-régression. Voir [le guide d'intégration détaillé](ASSET_INTEGRATION.md).

**État du pilote** — Huit planches copiées et vérifiées, huit objets normalisés et quatre ressources disponibles dans le premier témoin G1 avec `?art=pilot01`. Port-Libre et l’île des Brumes ont été testés hors ligne sur ordinateur et mobile simulé. Le détourage des bâtiments, les nouveaux états épuisés, les raccords du terrain restent à traiter. Voir [le rapport G0/G1](TEST_GRAPHICS_G0.md).

**G2 / v0.13.1** — Table des cartes, réserve, établi et couchettes intégrés en mode pilote ; anciens dessins conservés. [Recette](TEST_GRAPHICS_G2.md).

**Pilot 02** — Le témoin G1 incorpore six tuiles du pack et trois variantes pour le raccord eau-sable au débarcadère sauvage. Port-Libre et l’île des Brumes ont été testés hors ligne sur ordinateur et mobile simulé. L’atlas de marche de 16 trames reste candidat pour une variante de marin en G3. Voir [la recette terrain](TEST_GRAPHICS_G1.md) et [le guide des assets](ASSET_INTEGRATION.md#8-art-pack-pilot-02--premières-ressources-normalisées).


## Archives et traçabilité de conception

[Archives détaillées des ateliers](workshops/README.md) et [historique des premières versions](workshops/EARLY_HISTORY.md). Les 51 ateliers v0.14–v0.18 sont archivés, avec statut de provenance explicite ; les onze ateliers v0.18 restants sont approfondis sous validation globale. Toute idée, décision et modification doit désormais être documentée, commitée et versionnée au fil de l'eau conformément à [AGENTS.md](../AGENTS.md). Aucun changement du code ou de la version jouable par cette opération.


## Géographie océanique, extensions et faune marine — 12 décembre 2026

Demande utilisateur : réduire la fréquence des découvertes d'îles, construire un monde cohérent et intégrer les monstres marins dans les mers profondes et éloignées des terres. Backlog demandé ; arbitrages techniques proposés, non validés individuellement.

Constat v0.13.1 : generate(cx,cy) impose 1 à 3 îles par chunk hors secteur initial, avant appendOutpost. Préserver carte, navigation et archipel initial.

| Ticket | Priorité proposée | Contenu et réception |
| --- | --- | --- |
| GEO-01 à 05 | P0 avant alpha | Régions, archipels groupés, secteurs océaniques vides, conservation du départ, laboratoire. Vérifier déterminisme, indépendance de l'ordre de génération, continuité et non-régression. |
| GEO-06 à 09 | P1/P2 | Tailles et biomes, plusieurs lieux par île, implantations cohérentes, courants. Densité expérimentale de 15 % des secteurs contenant des terres, non normative. |
| GEO-10 | P0 | Bathymétrie et distance aux terres déterministes ; côtes, haute mer et abysses. |
| EXT-01 | P0 conception | Comparer extension automatique, administrative et hybride (recommandée). Géographie générale déterministe, périmètre initial ouvert fini, détails matérialisables à la demande ; distinguer région prédéfinie, générée, ouverte et découverte individuellement. |
| EXT-02 | P1 | Prévisualisation, validation, ouverture administrative, audit ; préserver régions ouvertes, identifiants, propriétés, routes et sauvegardes. |
| FAUNE-01 | P1 | Habitats et génération de faune et monstres selon profondeur, distance aux côtes, climat et ressources ; rencontres rares, non garanties. |
| FAUNE-02 | P1 | Quelques espèces, observation, évitement et rencontres ; réutiliser navigation et combat. Vérifier sécurité du départ et traversées sans rencontre possibles. |
| FAUNE-03 | P2 | Individus persistants, territoires, migrations, besoins, santé, populations et créatures légendaires éventuellement uniques ; bestiaire à valider. |
| LAB-GEO | P0/P1 | Carte sans brouillard, graines, densités, distances, profondeur, habitats, prévisualisation des extensions ; inspection et simulation de rencontres, interventions administratives tracées. |

Extensions indépendantes des versions logicielles. Préparer migration des sauvegardes et politique de frontières avant réalisation. Ne pas bloquer l'alpha sur le bestiaire avancé. Aucun code ni test modifié ; version jouable inchangée. Paramètres et priorités à arbitrer en atelier.

## Backlog de livraison MVP — 15 décembre 2026

DevPilot cycle nominal qualifié (PR #9 Archipel, PR #30 DevPilot), oracle crew en CI (#10). Audit statique sur 9a0541275bd19809f1b52d83e323d1654592ad56 : play.html M2.2.4c dispose déjà d'interpolation, échantillonnage positions, cache carte 250 ms, FPS HUD et RTT ; drawMap(true) reste appelé à chaque frame en mer, eau, marqueurs et labels sont redessinés ; test_motion.cjs repose sur DOM/canvas simulés, pas de mesure réelle du rendu. sailing.js generate impose 1–3 îles hors départ, reveal parcourt all(), atlas exécuté côté serveur via navigation.cjs et server.py. Ce sont des pistes, pas des goulots démontrés. Priorité utilisateur : fluidité puis monde serveur cohérent, préserver boucle MVP et anciennes conceptions. Tickets de cadrage non autorisés, pas de label ready avant oracle/politique revue. Aucun code ni test exécuté.

- [MVP-PERF-01 — Navigation — instrumentation locale du rendu](https://github.com/Ryxeuf/archipel/issues/11)
- [MVP-PERF-02 — Navigation — établir la référence navigateur réelle](https://github.com/Ryxeuf/archipel/issues/12)
- [MVP-PERF-03 — Navigation — réduire le coût de rendu mesuré](https://github.com/Ryxeuf/archipel/issues/13)
- [MVP-GEO-01 — Monde — audit de la génération et de l’autorité serveur M2.2.4](https://github.com/Ryxeuf/archipel/issues/14)
- [MVP-GEO-02 — Monde — secteurs océaniques et archipels cohérents](https://github.com/Ryxeuf/archipel/issues/15)
- [MVP-SIM-01 — Monde persistant — audit de la continuité sans joueur](https://github.com/Ryxeuf/archipel/issues/16)

Ordre : PERF-01 → PERF-02 → PERF-03 (découpage selon mesures) ; GEO-01 en parallèle de cadrage, puis GEO-02 ; SIM-01 après GEO-01. Préserver la version et les sauvegardes jusqu'à arbitrage. Pas de changement de stack implicite. Ne pas confondre backlog GitHub avec file locale exécutable.

15/12/2026 — Préparation PERF-01 (issue #11) : oracle indépendant test_perf_probe.py/.cjs, fondé sur le DOM/canvas simulé de test_motion. Contrat opt-in ?perf=1, window.archipelPerf.reset()/report(), rapport JSON v1 à cinq métriques bornées à 600 observations, contexte numérique sans session, compte 0/null pour absence de mesure. Le test négatif est attendu tant que l'API n'existe pas ; il n'entre pas encore dans la CI obligatoire. Le test simulé n'est pas une mesure de FPS réelle, et ne prouve pas l'instrumentation réseau positive ; recette navigateur et revue requises. Pas de changement du jeu, version ou sauvegarde. Aucun test exécuté ici.

16 décembre 2026 · [PERF-01A à E](specs/MVP-PERF-01-SPLIT.md) avant la référence
navigateur #12, puis optimisation mesurée #13. Aucun changement de gameplay.

16 décembre · [Audit GEO et SIM](specs/MVP-GEO-SIM-AUDIT.md). Préserver la v2,
clarifier la visibilité et comparer les variantes sur copies avant migration.

### Suivi performance #21 et #22

La PR #28 active les mesures de rendu sur demande. Le test de reprise exclut les pauses courtes. Le scénario réseau de #22 distingue les réponses valides des erreurs HTTP et JSON.

### PERF-01D et E

Diagnostic local repliable, export JSON et recette Chromium à deux clients. Commandes et limites dans docs/specs/MVP-PERF-01-SPLIT.md. Prochaine mesure avec --benchmark pour #12.

### GEO-02 — expérience hors ligne

Trois graines sur 4096 secteurs chacune et rechargement v2 vérifiés. Voir docs/specs/MVP-GEO-SIM-AUDIT.md. La production conserve la v2.

### Référence PERF-02

Huit observations de 60 s consignées dans docs/specs/MVP-PERF-02.md avec les données par segment. Étape suivante pour #13, évaluer uniquement les chemins de dessin de l’eau.
