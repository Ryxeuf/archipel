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

Les trois ports fondateurs et quatre marchands avancent sur le serveur toutes les quatre secondes. Les profils synchronisent leurs sauvegardes, les variations des stocks, les arbres et les vivres récoltés environ toutes les 1,2 seconde. La radio est dans Menu. Les découvertes et le brouillard restent individuels. Le serveur accepte les états issus du navigateur. Les progressions, déplacements, aventures, constructions, combats et routes régionales restent simulés côté client. Les derniers ordres en attente peuvent être perdus si la connexion est coupée. Version pour testeurs invités.
