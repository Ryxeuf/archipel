# Archipel · client v0.13.2 et monde partagé

Extraire à la racine du dépôt Symfony, au même niveau que compose.yaml. Le pack remplace le précédent compose.override.yaml et le dossier archipel-m2. Fusionner les éventuels ajustements locaux avant extraction. Le contrôleur sous backend/src/Controller est intégré à l’image lors du build.

    docker compose config --quiet
    docker compose up -d --build --force-recreate --wait app m2
    docker compose exec -T app php bin/console router:match /play
    docker compose exec -T m2 cat /data/invitation

Ouvrir / puis Rejoindre le jeu. Identifiant capitaine et mot de passe affiché par la dernière commande. Le nom interne m2 conserve le volume existant. Les profils navigateur sont distingués par cookie. Un nouvel appareil ou un cookie supprimé démarre un capitaine. Garder un seul onglet de jeu actif par profil. Une révision concurrente recharge la dernière sauvegarde validée.

## Serveur
Symfony sert /play via ArchipelPlayController et le service interne. Caddy sert l’accueil, redirige /index.html et transmet /play/api/sync au moteur Python. Le moteur crée ses tables dans /data/world.sqlite3 sur le volume m2-world. Il conserve les anciennes tables. Cette version démarre des parties v0.13.2 dans des tables dédiées. Elle ne convertit ni le format simplifié M2 ni les sauvegardes locales antérieures. Pour sauvegarder le monde avant mise à jour, depuis le projet déjà en marche :

    docker compose exec -T m2 python -c "import sqlite3; sqlite3.connect('/data/world.sqlite3').backup(sqlite3.connect('/tmp/archipel-backup.sqlite3'))"
    docker compose cp m2:/tmp/archipel-backup.sqlite3 ./archipel-backup.sqlite3

## Vérification
Avec deux profils, rejoindre Port-Libre et débarquer. Dans Menu, ouvrir les échanges et déposer cinq vivres. Acheter depuis le second profil. Vérifier les soldes au prochain cycle. Explorer les Brumes depuis un seul appareil, revenir au port et recharger pour vérifier les découvertes. Les voiles bleues et les étiquettes de capitaine indiquent les autres joueurs à portée.

Les trois ports fondateurs et quatre marchands avancent sur le serveur toutes les quatre secondes. Les profils synchronisent leurs sauvegardes, les variations des stocks, les arbres et les vivres récoltés environ toutes les 1,2 seconde. La radio est dans Menu. Les découvertes et le brouillard restent individuels. Le serveur accepte les états issus du navigateur. Le navigateur simule la navigation active et les activités locales. Après un départ confirmé, le moteur reprend la traversée en arrière-plan. Les derniers ordres en attente peuvent être perdus si la connexion est coupée. Version pour testeurs invités.


## Navigation persistante
Pour mettre à jour le pack Monde partagé, extraire à la racine du même projet et reconstruire le service m2. Son Dockerfile installe Node.js dans le conteneur Python pour exécuter les mêmes règles que le navigateur. Les tables SQLite existantes et le fichier d’invitation sont réutilisés.

    docker compose config --quiet
    docker compose up -d --build --force-recreate --wait m2
    docker compose exec -T m2 node --version

Attendre « Cap enregistré » avant de fermer la page. Pour immobiliser le navire, utiliser la commande d’arrêt. La pause de l’interface est locale. Après un changement d’onglet, le serveur reprend le dernier trajet confirmé. Sans signal de fermeture, il attend 3,5 secondes puis rattrape le temps écoulé depuis la dernière synchronisation. Les trajets déjà présents au premier démarrage reprennent à la mise à jour. Les redémarrages suivants utilisent le point de passage horodaté.

Le moteur calcule la traversée jusqu’à l’arrivée ou la prochaine escale de l’itinéraire. Il applique les règles de vitesse, météo, vivres, équipage, expérience et découverte. Les combats engagés et les activités à terre restent hors de ce calcul. Pour vérifier, fixer un cap à plus de 200 unités, quitter l’onglet cinq secondes et revenir. Vérifier la progression sur la carte, puis fermer et rouvrir après l’arrivée.
