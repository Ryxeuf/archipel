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
| En parallèle | Structuration progressive du moteur |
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

L’architecture serveur persistante constitue la phase suivante. Le chantier graphique se poursuit en parallèle.

## Chantier graphique transversal — Art Pack Pilot 01

En parallèle de v0.9.1/v0.9.2, préparer les huit planches sources (72 visuels, dont 13 personnages statiques et des variantes). Intégrer le pilote après stabilisation des compétences et avant/pendant les aventures de v0.10, sans bloquer les livraisons métier ni modifier la numérotation des versions.

- G0 — Importer les sources et l'inventaire, nettoyer l'alpha, découper et normaliser les PNG ; produire un manifeste d'assets et une chaîne d'incorporation hors ligne reproductible.
- G1 — Scène témoin Port-Libre et île sauvage : ressources et bâtiments, tuiles raccordables, états épuisés, lisibilité et interactions préservées.
- G2 — Pont et équipements : Table des cartes, réserve, établi et couchettes dans le témoin. Les cases, la profondeur et les effets des équipements sont conservés. [Recette du pont](TEST_GRAPHICS_G2.md).
- G3 — Personnages : portraits puis atlas de marche quatre directions, quatre trames par direction, identité et équipement découplés des compétences ; calques modulaires progressivement.
- G4 — Étendre aux visuels d'aventures, de combat et de construction au rythme des fonctionnalités correspondantes.

**Critères de validation :** intégrer progressivement en conservant les sprites historiques en secours ; comparer les scènes sur ordinateur et mobile ; vérifier ancrages, transparence, ordre de profondeur, clics et cheminements, sauvegarde, poids et performances ; conserver le HTML autonome sans réseau et réussir les tests de non-régression. Voir [le guide d'intégration détaillé](ASSET_INTEGRATION.md).

**État du pilote** — Huit planches copiées et vérifiées, huit objets normalisés et quatre ressources disponibles dans le premier témoin G1 avec `?art=pilot01`. Port-Libre et l’île des Brumes ont été testés hors ligne sur ordinateur et mobile simulé. Le détourage des bâtiments, les nouveaux états épuisés, les raccords du terrain restent à traiter. Voir [le rapport G0/G1](TEST_GRAPHICS_G0.md).

**Pilot 02** — Le témoin G1 incorpore six tuiles du pack et trois variantes pour le raccord eau-sable au débarcadère sauvage. Port-Libre et l’île des Brumes ont été testés hors ligne sur ordinateur et mobile simulé. L’atlas de marche de 16 trames reste candidat pour une variante de marin en G3. Voir [la recette terrain](TEST_GRAPHICS_G1.md) et [le guide des assets](ASSET_INTEGRATION.md#8-art-pack-pilot-02--premières-ressources-normalisées).
