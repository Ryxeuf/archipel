# Archipel · client v0.13.2 et monde partagé

Pour le dépôt actuel, voir [le guide de développement](../docs/DEVELOPMENT.md).
Les instructions d'extraction ci-dessous concernent les anciens packs. Pour la sauvegarde,
choisir un emplacement privé hors du dépôt et éviter d'écraser une copie existante.

Extraire à la racine du dépôt Symfony, au même niveau que compose.yaml. Le pack remplace le précédent compose.override.yaml et le dossier archipel-m2. Fusionner les éventuels ajustements locaux avant extraction. Le contrôleur sous backend/src/Controller est intégré à l’image lors du build.

    docker compose config --quiet
    docker compose up -d --build --force-recreate --wait app m2
    docker compose exec -T app php bin/console router:match /play

Ouvrir / ou /play. Depuis #57, les joueurs entrent sans invitation. L’administration reste protégée. Le nom interne m2 conserve le volume existant. Les profils navigateur sont distingués par cookie. Un nouvel appareil ou un cookie supprimé démarre un capitaine. Garder un seul onglet de jeu actif par profil. Une révision concurrente recharge la dernière sauvegarde validée.

## Serveur
Symfony sert /play via ArchipelPlayController et le service interne. Caddy redirige la racine vers /play, redirige /index.html et transmet /play/api/sync au moteur Python. Le moteur crée ses tables dans /data/world.sqlite3 sur le volume m2-world. Il conserve les anciennes tables. Cette version démarre des parties v0.13.2 dans des tables dédiées. Elle ne convertit ni le format simplifié M2 ni les sauvegardes locales antérieures. Pour sauvegarder le monde avant mise à jour, depuis le projet déjà en marche :

    docker compose exec -T m2 python -c "import sqlite3; sqlite3.connect('/data/world.sqlite3').backup(sqlite3.connect('/tmp/archipel-backup.sqlite3'))"
    docker compose cp m2:/tmp/archipel-backup.sqlite3 ./archipel-backup.sqlite3

## Vérification
Avec deux profils, rejoindre Port-Libre et débarquer. Dans Menu, ouvrir les échanges et déposer cinq vivres. Acheter depuis le second profil. Vérifier les soldes au prochain cycle. Explorer les Brumes depuis un seul appareil, revenir au port et recharger pour vérifier les découvertes. Les voiles bleues et les étiquettes de capitaine indiquent les autres joueurs à portée.

## M2.2.1 et M2.2.2 · heure commune et navigation

L’heure de référence est celle de la table ocean. Quatre secondes réelles font une heure de jeu. Le serveur lit les ordres de cap et d’arrêt et calcule les déplacements avec les règles de sailing.js. La carte interpole les positions reçues. Les trajets confirmés se poursuivent sans navigateur, jusqu’à l’arrivée ou la prochaine escale. Les anciennes traversées enregistrées sont reprises par le moteur. Utiliser Arrêter pour interrompre une traversée.

Les clients s’actualisent toutes les 600 ms en premier plan. La synchronisation transmet encore une sauvegarde complète pour les actions hors navigation, notamment les autres marchandises et les combats. Ces états restent en partie fournis par les clients. Utiliser ce prototype avec des joueurs invités. Les équipages sont également simulés hors ligne. Les marchands et les stocks des trois ports principaux évoluent en permanence.

## Capitainerie
Ouvrir /admin avec le compte admin. Obtenir son secret propre, créé dans le volume au premier démarrage, avec :

    docker compose exec -T m2 cat /data/admin-invitation

La page consulte /admin/state toutes les deux secondes. Elle affiche les capitaines enregistrés, les positions, les destinations, les quatre marchands, les stocks des trois ports et l’heure du monde. Le bouton Figer la vue suspend uniquement le rafraîchissement du tableau de bord. La présence est estimée à partir des synchronisations des sept dernières secondes.

## Mise à jour du pack Navigation persistante
Sauvegarder la base comme indiqué plus haut, extraire le ZIP à la racine du même projet et relancer les deux services comme indiqué en début de document. La recréation de app recharge le routage Caddy. Fermer les anciens onglets avant la mise à jour et rouvrir /play pour charger le nouveau protocole. Les identifiants par navigateur et les données de jeu utilisent le même volume SQLite. La mise à jour ne requiert aucune installation de Node.js sur l’hôte.

## M2.2.3 · Équipage
Depuis M2.2.2, extraire le pack à la racine et lancer docker compose up -d --build --force-recreate --wait m2 puis recharger les onglets du jeu. La base et le volume existants sont réutilisés.

Les affectations, engagements, départs, apprentissages, récoltes et achats passent par des ordres au serveur. Les vivres, les salaires, les dettes et le travail progressent également à l’arrêt en mer. En escale portuaire les vivres et les soldes sont suspendus dès l’accostage. La formation exige des participants au repos, à bord du navire à quai. La capitainerie expose effectif, stock alimentaire et impayés. Les autres inventaires, l’or hors transactions gérées et les aventures restent partiellement fournis par le client.

## M2.2.4 · Exploration et cartographie

Depuis M2.2.3, sauvegarder la base comme indiqué plus haut, fermer les onglets du jeu puis extraire à la racine du projet. Conserver le volume m2-world et le nom du projet Compose.

    docker compose config --quiet
    docker compose up -d --build --force-recreate --wait m2

Recharger /play sur chaque appareil. Pour une première installation, utiliser les commandes en début de document avec app et m2.

La géographie reste en version 2 avec la graine premiers-vents. Les secteurs sont reproductibles et les cartes personnelles restent dans les sauvegardes SQLite. Le serveur conserve les secteurs et découvertes déjà enregistrés. Les nouvelles cases visibles dépendent du trajet et de la vigie. Une carte achetée donne la position, seul le passage à portée produit un relevé vendable. Les ressources d’une case sont communes et épuisables. L’indice des Brumes reste individuel.

Les aperçus du navigateur utilisent les mêmes règles et peuvent contenir des coordonnées masquées par le brouillard. Cette version ne garantit pas leur confidentialité. À terre, le serveur vérifie l’accessibilité depuis le débarcadère, sans chronométrer chaque pas. Certaines actions du chantier naval, de combat et d’aventure modifient encore les sauvegardes côté client.

Test local depuis archipel-m2/multiplayer avec Python 3.11+ et Node 18+ dans une base temporaire :

    python -B test_atlas.py

## M2.2.4c · Navigation locale

Sur M2.2.4, a ou b, extraire le correctif à la racine. Avec le montage de répertoire fourni, lancer docker compose restart m2 puis recharger /play sur chaque appareil. Conserver la base et le volume. Déployer le serveur et le client ensemble.

Le client anime immédiatement le cap choisi. Les confirmations du serveur corrigent la vitesse affichée. La projection est bornée à 6 s sans confirmation. Le trajet, les découvertes et les arrivées sont validés par le serveur. Pendant la traversée, les positions sont lues via /play/api/positions, avec un état plus complet environ toutes les 4,8 s et à chaque ordre. Le brouillard est transmis par différences. Le chat et les nouveaux marqueurs peuvent donc apparaître avec quelques secondes de décalage. Hors navigation, la synchronisation habituelle est conservée.

En navigation, FPS mesure les appels de rendu et ms le dernier aller-retour HTTP. Ces valeurs ne mesurent pas la vitesse du bateau. Tests depuis archipel-m2/multiplayer avec Python 3.11+ et Node 20+, sur base temporaire et interface simulée :

    node test_motion.cjs
    python -B test_atlas.py
    python -B test_positions.py
    python -B test_navigation_http.py
