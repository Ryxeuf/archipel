# Feuille de route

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
| v0.13.1 | Premier mobilier graphique du pont — livrée |
| v0.14 — P0 | Économie et chaînes de production — à spécifier |
| v0.15 — P0 | Autonomie des PNJ et gestion humaine de l’équipage — à spécifier |
| v0.16 — P1 | Piraterie, combat libre et abordage — à spécifier |
| v0.17 — P1 | Réputation et factions — à spécifier |
| v0.18 — P1 | Missions émergentes et circulation de l’information — à spécifier |
| v0.19 — P2 | Construction et personnalisation des navires — à spécifier |
| v0.20 — P0 transversal | Consolidation, simulation et équilibrage global — à spécifier |
| En parallèle | Structuration progressive du moteur et laboratoire |
| En parallèle | Art Pack Pilot 01 : pipeline et intégration progressive des sprites ([spécifications](ASSET_INTEGRATION.md)) |
| Phase suivante | Architecture serveur persistante |
| v1.0 | Première alpha multijoueur |

Les flottes, la colonisation, les compagnies avancées, la géopolitique, les races multiples et les matérias restent hors du périmètre immédiat.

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

## v0.14 — Économie et chaînes de production (P0)

**Objectif :** des besoins et opportunités qui résultent de l’activité du monde, non de scripts déclenchés uniquement par le joueur.

- v0.14a : définir un catalogue limité de matières premières, produits transformés et consommables, les recettes, capacités de stockage, coûts, cycles de production et besoins des établissements. Réutiliser en priorité bois, fer, vivres, planches et ferrures ; tout nouvel item attend un arbitrage de conception.
- v0.14b : faire consommer les intrants réellement disponibles, produire uniquement lorsque les conditions sont réunies, tracer les sources et puits de marchandises et de monnaie. Les marchés et ateliers du joueur et des PNJ partagent les mêmes règles. Définir les prix, stocks de sécurité, budgets, pertes et mécanismes de reprise ; pas de création cachée de ressources.
- v0.14c : rendre le trafic marchand sensible aux besoins, prix, coûts et risques ; découpler l’activité régionale de la découverte personnelle du joueur. Simuler d’abord l’archipel initial et une région bornée, puis définir l’activation déterministe des secteurs distants sans révéler la carte.
- v0.14d : laboratoire économique, historique des flux, pénuries, prix et rentabilité ; première demande d’approvisionnement observable, sans système complet de contrats dynamiques (v0.18).

**Validation :** chaîne de transformation avec intrants manquants puis réapprovisionnement ; conservation des stocks et fonds hors sources/puits explicites ; aucun stock négatif ni double vente ; route rentable et route déficitaire ; pénurie consécutive à une interruption de trafic, puis reprise ; simulation de 30 et 90 jours avec et sans intervention du joueur, reproductible à graine et commandes identiques ; découverte sans réinitialisation de l’économie ; reprise des sauvegardes et accessibilité de la boucle initiale.

**À arbitrer avant développement :** granularité des ressources, acteurs propriétaires des stocks et fonds, travail nécessaire à la production, modèle de prix, économie des ports non découverts, limites des pénuries et de la faillite. Les taux et recettes restent provisoires.

## v0.15 — Autonomie des PNJ et gestion humaine de l’équipage (P0)

Dépend de v0.14. Donner aux personnages une identité persistante, des traits, préférences et objectifs, puis introduire fatigue, moral, loyauté et repos avec délégation et alertes plutôt que microgestion permanente. Étendre les compétences et l’apprentissage aux capitaines PNJ. Utiliser une sélection d’objectifs par utilité et des états d’exécution explicables ; commencer par commerce, recrutement, ravitaillement et entretien. Prévoir arbitrage des tâches concurrentes, échecs et réévaluation. Les blessures et conséquences de combat seront approfondies en v0.16. Une IA générative n’est pas requise.

**Validation :** deux profils prennent des décisions distinctes sous les mêmes contraintes ; un PNJ peut mener une boucle rentable sans joueur ; absence de double affectation ou progression gratuite ; repos et délégation utiles ; pénurie ou impayé entraîne une réaction intelligible, avec possibilité de récupération ; décisions reproductibles et sauvegardées.

## v0.16 — Piraterie, combat libre et abordage (P1)

Dépend de v0.15. Interception des navires réellement simulés, choix d’engager, fuir ou se rendre ; tester un combat tactique avec distance, orientation, armes, munitions, équipage et dégâts localisés. Introduire le transfert de cargaison et l’abordage minimal après validation du combat naval. Définir blessures, naufrage, mort et récupération avant d’appliquer des pertes irréversibles. Conserver l’affrontement scénarisé existant comme régression.

**Validation :** confrontation non scénarisée entre acteurs, fuite viable, munitions et dommages persistants, butin transféré sans duplication, conséquences sur le trafic et les stocks, reprise de navigation et sauvegarde pendant les phases autorisées. Pas de PvP réseau.

## v0.17 — Réputation et factions (P1)

Dépend de v0.16. Introduire quelques factions régionales et des relations distinctes par acteur ; tracer actes observés, témoins, signalements et propagation de l’information. Réputation locale, réactions commerciales et portuaires, primes et possibilités de réhabilitation. Pas de géopolitique complète ni de conquête.

**Validation :** une attaque connue modifie les relations concernées sans omniscience globale ; une action non observée ne génère pas automatiquement une sanction universelle ; accès alternatif aux services essentiels, règles identiques pour les PNJ.

## v0.18 — Missions émergentes et circulation de l’information (P1)

Dépend de v0.14 à v0.17. Générer des demandes à partir de pénuries, risques, expéditions et besoins réels : livraison, escorte, exploration, recherche et sauvetage. Définir émetteur, budget, conditions, échéance éventuelle, réservation et résolution par un acteur. Étendre le carnet de marchés aux rumeurs, cartes et signalements datés, transmissibles et potentiellement obsolètes. Les contrats scénarisés restent compatibles.

**Validation :** une pénurie crée une demande financée, un PNJ ou joueur peut la satisfaire une seule fois ; annulation ou expiration cohérente si le besoin disparaît ; informations partielles et datées, aucune découverte implicite, pas de duplication de récompense.

## v0.19 — Construction et personnalisation des navires (P2)

Dépend des recettes v0.14 et des besoins de combat v0.16. Étendre coques et modules, implantation du pont, stations, capacité, poids et compromis de vitesse ; prérequis artisanaux et coûts réels ; tester des spécialisations commerce, exploration et combat. Séparer apparence, empreinte, collision et effet métier.

**Validation :** configurations distinctes sans modèle dominant évident, stations accessibles, aucune superposition invalide, cargaison et équipage préservés lors d’un changement admissible, coûts et délais cohérents, sauvegarde et repli graphique.

## v0.20 — Consolidation, simulation et équilibrage global (P0 transversal)

Intégrer les systèmes précédents et finaliser le laboratoire commencé en v0.14. Tester plusieurs graines et horizons, économie sans intervention, comportements concurrents, événements de rupture et reprise après absence simulée. Mesurer temps de simulation, mémoire et taille de sauvegarde. Identifier les invariants, commandes, événements et données à transférer côté serveur ; arbitrer le modèle temporel et les conflits entre acteurs avant le réseau.

**Critère de passage vers le serveur :** règles fondamentales documentées et validées ; boucles jouables de marchand, explorateur et pirate ; absence de blocage économique systémique dans les scénarios de référence ; simulations reproductibles, sauvegardes migrables et tests de régression réussis. L’équilibrage final reste itératif.

## Phase serveur persistante puis v1.0

Après validation du prototype : autorité serveur, persistance, authentification, concurrence des commandes, reprise après déconnexion, synchronisation des vues et protection contre la triche. Alpha multijoueur seulement après vérification des interactions entre plusieurs joueurs et PNJ. Ne pas anticiper ici le choix définitif de base de données, transport réseau ou framework.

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
