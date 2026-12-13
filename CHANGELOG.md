# Historique des versions

## v0.13.6-m1 — Revente à Port-Libre

- Comparaison des prix, revente à quai et marge réelle par lot.

## v0.13.5-m1 — Marché partagé de Boisvert

- Achats de lots de cinq vivres à quai. Le prix suit le stock. Les livraisons réapprovisionnent le même entrepôt.
- Prix accepté, stock, fonds et capacité vérifiés par le serveur. Dernier reçu personnel disponible après reconnexion.

## v0.13.4-m1 — Cap manuel en multijoueur

- Destination au toucher, correction en mouvement, arrêt en mer et accostage aux deux ports.
- Reprise des trajets en cours, y compris ceux créés dans la première version M1.

## v0.13.3-m1 — Première traversée partagée

- Essai LAN entre deux capitaines invités, présence à portée, contrat et stock commun persistant à Boisvert.
- Serveur de test Python/SQLite avec reprise après redémarrage. Le jeu solo complet reste distribué en v0.13.2.

## v0.13.2 — Première traversée

- Contrat court proposé sur la carte de Port-Libre, suivi de la cargaison et livraison à quai.
- Relèvement de Port-Libre pendant le trajet. Le repère contractuel reste distinct d’une découverte personnelle.
- Archipels groupés et secteurs de haute mer pour les nouveaux mondes. Les anciennes graines sauvegardées continuent à utiliser leur générateur initial.

## v0.13.1 — Mobilier du pont dans les modes Pilot

- Les modes `?art=pilot01` et `?art=pilot02` illustrent la Table des cartes, la réserve de vivres, l’établi installé et les couchettes installées.
- Les sprites suivent les cases, les entrées et l’ordre de dessin du pont. Le dessin historique prend le relais si une image est indisponible.

## v0.13 — Consolidation du MVP

- Le journal des missions regroupe le suivi des contrats, des aventures, de la patrouille, du chantier et de la prochaine escale.
- Au lancement, une sauvegarde illisible est écartée au profit de la version locale lisible la plus récente. Le fichier brut peut être téléchargé depuis le menu de sauvegarde. Passer à un autre onglet déclenche aussi une sauvegarde lorsque le navigateur l’autorise.
- Les sauvegardes v0.12 sont reprises en v10. La commande `python3 tools/verify.py` lance la validation du HTML autonome, du jeu et des témoins graphiques.

## v0.12 — Construction navale et artisanat

- L’atelier du pont transforme le bois en planches et le fer en ferrures. Les pièces utilisent de la place en cale.
- Le chantier fabrique une coque de transport de 80 unités ou une coque fine plus rapide de 60 unités, avant améliorations. La coque standard reste disponible et les changements préservent l’équipage et les aménagements.
- Les commandes de chantier avancent au port d’origine, reprennent après un départ en mer et survivent au rechargement. Une commande en cours peut être annulée au chantier si la cale peut recevoir le remboursement.
- Les sauvegardes v0.11 sont reprises en v9. La vitesse et la capacité du modèle installé sont utilisées par le mouvement et les prévisions.

## v0.11 — Piraterie et combat naval

- À Port-Libre, un signalement mène à la Patrouille des Brisants. La position du corsaire dépend de la graine et apparaît sur la carte après acceptation.
- Le combat s’engage volontairement à l’arrêt. À chaque tour, le capitaine choisit une offensive, la protection de la coque ou le retrait. Une victoire rapporte 85 PO. Les dommages, l’issue et le paiement sont sauvegardés.
- Les sauvegardes v0.10 sont reprises en v8. La patrouille s’ajoute aux missions, aux aventures et à la circulation commerciale.

## v0.10 — Aventures, épaves, trésors, météo et rencontres

- **Le dernier fanal** part d’une rumeur à Port-Libre. Il mène à une épave puis à un coffre sur une véritable île du monde. Les coordonnées des étapes sont déterministes et le coffre peut être ouvert une seule fois.
- Deux rencontres côtières proposent d’acheter des vivres ou de vendre du bois pendant les traversées. Le journal garde le résultat et le navire conserve son cap.
- La météo suit l’heure de jeu et modifie la vitesse du navire. Le bulletin est visible sur la carte et les prévisions avancées simulent les changements en route.
- Reprise des sauvegardes v0.9.2. Les étapes d’aventure, rencontres résolues et récompenses sont enregistrées avec le reste de la partie.

## En développement — pilote graphique G0/G1

- Préparation reproductible de huit objets Pilot 01 à partir des planches copiées dans `assets/raw/pilot-01/`.
- Témoin facultatif `?art=pilot01` pour le palmier, le rocher, les baies et le coffre fermé à Port-Libre et sur l’île des Brumes. Les sprites historiques sont aussi intégrés au fichier hors ligne.
- Comparaison avant/après sur ordinateur et mobile simulé, mesures et liste des visuels à reprendre dans le [rapport G0/G1](docs/TEST_GRAPHICS_G0.md).

## v0.9.2 — Apprentissage, formation et spécialisation

- Progression individuelle liée aux distances parcourues et au travail accompli. Chaque niveau coûte davantage de points à mesure que le personnage se spécialise.
- Affectation du capitaine et formation à quai entre deux personnages au repos. Les heures de cours sont sauvegardées et le niveau acquis reste à l’élève après le départ du formateur.
- Capacités métier partagées pour la pêche, la vigie, l’entretien et la récolte. À 60 en Récolte, un personnage peut prendre une deuxième unité sur le même gisement selon le stock et la place en cale.
- Reprise des sauvegardes v0.9.1 avec les compétences et l’expérience de l’équipage, la navigation, les missions et le commerce. Prévisions mises à jour pour les affectations du capitaine.

## v0.9.1 — Compétences, capacités et délégation

- Compétences individuelles du capitaine. La navigation débute à 15 sur 100 pour une nouvelle partie et à 60 lors de la reprise d’une ancienne partie sans compétence de navigation enregistrée.
- Registre de capacités partagé avec les marchands PNJ. Une action mobilise un seul personnage disponible. La délégation requiert un marin qualifié, affecté à la navigation et à jour de sa solde.
- Cap automatique à partir de 20, édition des escales à partir de 40 et prévisions avancées à partir de 60. La Table des cartes, le cap manuel et le retour de sécurité vers Port-Libre restent disponibles. La carte maritime affiche le relèvement de la mission pour guider les trajets en solitaire.
- Un capitaine peut conserver le cap engagé après la réaffectation ou un impayé de son navigateur. Les étapes préparées restent en mémoire et chaque nouveau départ vérifie la capacité requise.
- La taverne de Port-Libre propose un navigateur qualifié. Les fenêtres Équipage, Ports et Préparer l’expédition indiquent les prérequis et le personnage qui peut agir.
- Migration du stockage local vers v5 et conservation de l’import et de l’export JSON. Les découvertes, missions, itinéraires et données du commerce régional sont repris.

## v0.9 — Économie procédurale

- Profils de production et de consommation propres aux comptoirs. Leurs stocks modifient les prix et les besoins affichés.
- Liaisons régionales avec marchands persistants, achats réels, déplacement visible et cargaisons versées au marché à l’arrivée.
- Carnet des marchés avec relevés datés et comparaison par marchandise. Le marché local affiche ses arrivages.
- Migration des parties v0.8, y compris les missions, l’itinéraire et la cargaison. Conservation des références v0.8 et v0.7.2 dans Git.

## v0.8 — Missions maritimes et logistique

- Journal maritime avec offres, missions actives et historique. Premier contrat de Port-Libre vers un comptoir procédural. Livraison de 20 bois au marché destinataire et paiement unique de 240 PO.
- Repères de mission sur les cartes, sélection d’une destination depuis la carte globale et tableau de préparation à la Table des cartes.
- Itinéraires réordonnables avec pause, changement de cap et reprise manuelle entre les étapes.
- Prévisions fondées sur la simulation réelle des rations, des soldes, des réparations, de la pêche et de la vitesse.
- Migration de la v0.7.2, sauvegarde des missions et itinéraires et conservation de l’import/export JSON.
- Extraction progressive des nouveaux composants, tests automatisés et captures ordinateur et mobile.

## v0.7.2 — Carte globale depuis le pont

Accès réservé à la Table des cartes et retour du capitaine à son poste. Référence conservée par le tag `v0.7.2`.

## v0.7.1 — Retour à bord et récolte

Trajet terrestre jusqu’au quai ou à la plage suivi de l’embarquement depuis un bouton fixe. Récolte désactivée sur place à l’épuisement du gisement.

## v0.7 — Aménagement

Réserve de vivres, établi et couchettes répartis dans deux emplacements du pont.
