# Architecture du prototype

`index.html` reste l’unité de distribution. Il contient les sprites incorporés, le moteur historique et les nouvelles sections injectées à partir de `src/`. `tools/embed.py` met ces sections à jour sans dépendance de construction externe.

En ligne, Traefyx termine TLS et transmet les requêtes à FrankenPHP sur le port interne 8080. Le contrôleur Symfony de `backend/` sert le même fichier autonome sur `/` et `/index.html`. L’image embarque le jeu hors de la racine publique. Les sauvegardes restent locales. Le [déploiement HTTPS](specs/DEPLOIEMENT_HTTPS.md) est indépendant du prototype multijoueur Python.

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
