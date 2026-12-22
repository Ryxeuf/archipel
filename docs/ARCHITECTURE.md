# Architecture d'Archipel

## M2, jeu partagé actuel

Repère de lecture au 21 décembre 2026. Chemins relatifs à `archipel-m2/multiplayer/`
sauf mention contraire. [État vérifié](PROJECT_STATE.md) · [Démarrage](DEVELOPMENT.md).

| Besoin | Entrée | Responsabilité |
|---|---|---|
| Web | Racine, `compose.yaml` + `compose.override.yaml`, `archipel-m2/Caddyfile` | Traefik, FrankenPHP, redirection de `/` et `/index.html` vers `/play`, ancien `/m2` retiré |
| Chargement | `backend/src/Controller/ArchipelPlayController.php` | Symfony 8.2 relaie `GET /play` vers `m2:8080/`, cookie et HTML privé |
| Navigateur | `play.html` | État W, Canvas 2D, commandes et réconciliation. Chercher par nom de fonction dans ce grand fichier |
| API | `server.py`, Handler | Caddy retire `/play` devant `/api/*`. HTTP JSON par interrogation périodique |
| Calcul | `passage.py:Simulator`, `navigation.cjs` | Processus Node réutilisé sous verrou, une ligne JSON par demande |
| Règles | `sailing.js`, `crew.js` | Navigation et temps partagés, ordres serveur dans le second |
| Carte | `atlas.cjs`, `knowledge.py` | Génération et indices privés dans Node, projection par capitaine avant toute réponse joueur |
| Monde | `ocean.py`, `passage.py` | Marchands et économie, puis trajets, entretien et rattrapage |
| Diagnostic | `perf-probe.js`, `admin.html` | Mesures locales facultatives. Routes `/admin` et `/admin/state` séparées sous Basic |

### Du clic à la sauvegarde

1. `Handler.session` reconnaît `archipel_m1` (Secure, HttpOnly, chemin /play) ou crée
   un profil. Le serveur injecte l'état initial, `sailing.js` et la sonde dans le HTML.
2. `publishWorld` envoie à `POST /play/api/sync` un instantané compact, la révision,
   un identifiant d'ordre, le cap, jusqu'à 32 ordres d'équipage et les échanges éventuels.
   `retryPacket` conserve la requête en attente. Le serveur mémorise le dernier reçu.
3. Dans une transaction SQLite, `synchronize` rattrape le temps et fusionne les états,
   rétablit les champs contrôlés, valide atlas, ordres et cap puis applique les variations
   de stocks et les échanges. Vérifier la fraîcheur des données **avant** de calculer un prix.
4. `applyServerWorldCore` réconcilie la réponse, les cellules révélées et les actions locales.
   `pollGame` interroge le serveur toutes les 600 ms quand disponible. En traversée,
   `GET /play/api/positions` lit un échantillon léger entre deux synchronisations complètes.
5. `frame`, `displayedShip`, `drawMapCore`, `drawChartWater` et `chartPoints` assurent le rendu.
   Ne jamais persister la projection visuelle. `resumePassage` appelle `GET /play/api/resume`.
   Une reprise avec état revendique la révision. Un ancien ordre concurrent peut recevoir 409.

### Autorité et continuité

- Le serveur arbitre les caps, les découvertes, les contrats et les ordres de mission,
  d’aventure et de combat. Les champs privés sont exclus de `merge_changes` avant le
  rapprochement des modifications locales (par exemple le chantier).
- L’atlas v2, son origine `0,0` et la graine historique restent inchangés. Dans Node,
  `generate` crée les secteurs et `reveal` valide la portée. L’état SQLite et son reçu
  complet restent privés. `captain_view` projette les lieux connus et les seuls points
  d’objectif autorisés, sans transmettre les autres lieux du secteur. Le terrain local
  exige un relevé. Un achat ou un indice ne dévoile aucune cellule de brouillard.
  Les marchands visibles ne divulguent pas d’identifiants de routes vers des ports inconnus.
  Les positions des autres joueurs gardent le rayon de 160 unités, les détails à terre
  sont limités à une scène commune.
- `WorldServer.service_actions` traite environ chaque seconde l'horloge commune
  (4 s par heure de jeu, au plus 900 intervalles par appel), les quatre marchands
  et les trajets. `catch_up` avance par blocs de 60 s au plus et peut les enchaîner au retour.
  `maintain` traite l'arrêt selon l'escale, la construction et le temps écoulé.
- SQLite en WAL sur `m2-world:/data/world.sqlite3`. `voyagers` conserve profil, état,
  révision, présence et reçu. `passages` suit les traversées. `ocean` stocke horloge et flotte.
  `supplies` conserve quantités communes, `offers` et `proceeds` le marché entre capitaines,
  `radio` les messages. Préserver le volume et les identifiants. Tester sur copie isolée.

## Variantes historiques

`multiplayer/` à la racine contient M1, essai distinct de traversée partagée.
La suite de ce document décrit le **solo** et ses règles de stockage. Le contrôleur
`GameController` sert ce fichier dans la configuration de base sans la surcharge M2.

`index.html` reste l’unité de distribution. Il contient les sprites incorporés, le moteur historique et les nouvelles sections injectées à partir de `src/`. `tools/embed.py` met ces sections à jour sans dépendance de construction externe.


| Composant | Responsabilité |
| --- | --- |
| `src/ship-hour.js` | Rations, solde, travail et vitesse. Les mêmes fonctions opèrent sur la partie et sur une copie de prévision. |
| `src/missions.js` | Catalogue, destination procédurale, état et historique, livraison et règlement. |
| `src/voyages.js` | Liste d’étapes, transitions d’itinéraire et simulation d’un trajet. |
| `src/capabilities.js` | Registre des prérequis, sélection d’un exécutant, compétences du capitaine et des pilotes PNJ. |
| `src/progression.js` | Rendement dégressif, crédit individuel et pratique des postes en déplacement. |
| `src/training.js` | Inscription à une leçon, éligibilité des participants, heures suivies et versement unique de l’expérience. |
| `src/adventures.js` | Piste d’aventure, localisation déterministe, interactions de proximité, rencontres et récompenses. |
| `src/activities-ui.js` | Suivi des activités dans le journal, dérivé de la partie. |
| `src/save-recovery.js` | Reprise locale, sélection de la sauvegarde valide et protection du fichier illisible. |
| `src/construction.js` | Recettes, profils de coque et cycle des commandes de chantier. |
| `src/combat.js` | Contrat de patrouille, engagement, tours et règlement des issues. |
| `src/weather.js` | Conditions de mer déterministes par période et multiplicateur appliqué au mouvement. |
| `src/adventures-ui.js`, `src/adventures.html`, `src/adventures.css` | Journal des aventures et indications sur la carte maritime. |
| `src/navigation-controls.js` | Validation des demandes de cap, des destinations et du départ d’une étape. |
| `src/capabilities-ui.js` et `src/capabilities.css` | Présentation des compétences, de la délégation et du relèvement de mission. |
| `src/maritime-ui.js` | Journal maritime, consultation de destination et tableau de préparation. |
| `src/maritime.html` et `src/maritime.css` | Fenêtres, libellés, états visuels et adaptation mobile. |
| `src/economy.js` | Profils de marché, liaisons régionales et règlement des cargaisons |
| `src/economy-ui.js`, `src/economy.html`, `src/economy.css` | Marché local et relevés datés du carnet |
| Moteur historique du HTML | Carte et brume, navigation continue, ports et commerce, exploration terrestre, pont, ressources visuelles, sauvegardes. |

Les missions et les étapes référencent les identifiants du générateur de secteurs. La mission calcule un aperçu à partir de la graine et matérialise le secteur à l’acceptation. Les données de visibilité sont écrites par l’exploration normale. Le cap reconnaît le propriétaire de la navigation planifiée afin qu’un changement manuel n’avance pas l’itinéraire.

Le stockage local v10 migre les clés v9, v8, v7, v6, v5, v4, v3, v2 puis v1. La partie contient les secteurs, inventaires, découvertes, personnages, missions et étapes. Les sauvegardes d’une version antérieure restent dans leur clé. Les transactions, récompenses et changements d’étape associés sont enregistrés ensemble dans le même instantané JSON.

`evaluateCapability` prend un identifiant et un contexte contenant les personnages, le poste et l’équipement. Il renvoie l’exécutant et les prérequis, ou la raison du refus. `shipCapability` compose ce contexte à partir de l’état du joueur. Les commandes de cap, les modifications d’itinéraire, le calcul avancé et le départ des navires PNJ appellent le registre côté moteur. Un cap validé est écrit dans l’état du navire puis exécuté par la boucle de déplacement. La perte d’un exécutant concerne la prochaine demande.

Les tâches métier appellent le même registre via `workDecision`. Le moteur de déplacement crédite la pratique de la navigation et de la vigie selon les unités effectivement parcourues. L’heure de simulation traite les soldes et les travaux. La prévision réutilise ces fonctions avec une copie de l’équipage et du capitaine. `W.training` mémorise les identifiants du binôme, la compétence, les heures validées et la dernière heure traitée. L’attribution de l’expérience et la clôture du cours sont enregistrées ensemble.

L’aventure ajoute ses repères à la carte via `adventureMapMarkers`. La brume et les découvertes dépendent de la vigie. Le coffre est dessiné sur une case existante et le contrôle de récompense exige que le capitaine l’ait rejointe. `advanceNavigation` crédite les distances réellement parcourues aux rencontres et utilise `advancePassage` pour calculer le mouvement. Le simulateur appelle `advancePassage` sur des copies en passant les conditions de l’heure de trajet prévue.

Pour une extraction ultérieure, repérer en priorité le générateur et les stocks, l’état versionné, les horloges de simulation et le rendu des scènes. Les sources v0.8 utilisent encore les données et le cycle d’affichage de la page. Une séparation complète du moteur et une persistance serveur relèvent des phases suivantes.


Le réseau régional utilise les aperçus du générateur existant pour choisir ses ports. Une liaison a un identifiant dérivé de ses deux extrémités. Les navires régionaux, leurs cargaisons, les registres de livraison et les relevés du capitaine sont enregistrés dans `W.economy`. Le pilote du joueur et la brume continuent à dépendre de l’état de navigation et des découvertes.
