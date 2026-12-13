# Archipel M2 sur Symfony et Docker
Extraire à la racine près de compose.yaml. Si compose.override.yaml existe déjà, fusionner ses services, réseaux et volumes avant utilisation. Le fichier supplémentaire est chargé automatiquement par docker compose et deploy.sh avec la découverte standard.
 
    docker compose config --quiet
    docker compose up -d --wait
    docker compose exec -T m2 cat /data/invitation

Ouvrir https://archipel.ryxeuf.fr/play avec le nom capitaine et le mot de passe affiché. Chaque profil navigateur reçoit son propre capitaine. Réserver ce mot de passe aux testeurs. La partie démarre dans le volume m2-world. Pour reprendre une base Python existante, arrêter l'ancien serveur, sauvegarder la base via SQLite puis, avant la première mise en route et sur volume neuf, importer la copie avec la commande suivante.

    docker compose run --rm -T m2 sh -c 'set -C; cat > /data/world.sqlite3' < sauvegarde.sqlite3

La session de capitaine dépend du cookie du domaine. Un changement de domaine crée une nouvelle identité. Le compte Symfony et le capitaine sont indépendants. La racine redirige vers le monde commun. Les changements futurs au Caddyfile du dépôt devront être reportés dans archipel-m2/Caddyfile tant que cette extension est active.
Pour désactiver M2, lancer docker compose stop m2 puis renommer compose.override.yaml et lancer docker compose up -d app. Garder le volume pour reprendre la partie.

## Monde commun
Pour mettre à jour le pack M2 Docker précédent, extraire à la racine du même projet et lancer :

    docker compose config --quiet
    docker compose up -d --force-recreate --wait app m2

La racine affiche un accueil public. Le bouton Rejoindre le jeu ouvre /play. Lors du changement de chemin, les anciens cookies limités à /m2/ ne sont pas transmis. Un nouveau capitaine est créé à la première connexion. L'invitation et le volume m2-world sont réutilisés. Chaque profil navigateur conserve son capitaine par cookie. Effacer les cookies crée un nouveau capitaine. Les sauvegardes solo locales ne sont pas importées.
Les six lieux de départ sont jouables. Explorer au sud-est depuis Port-Libre, récupérer une caisse aux Brumes puis continuer au sud-est jusqu’à Rochefer. Chaque épave renouvelle sa caisse après deux minutes. La guilde paie 25 PO si elle dispose des fonds. L’exploration terrestre, la construction, les combats et la génération au-delà du secteur initial restent à porter.
