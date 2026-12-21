# Archipel

Jeu navigateur de navigation, d’exploration et de commerce. **M2.2.4c · client 0.13.2**.

## Jouer à M2 en local

Avec Python 3.11+ et Node 20+, lancer `python3 -B archipel-m2/multiplayer/dev.py`.
Ouvrir [le jeu](http://127.0.0.1:8080/play) dans deux profils pour jouer à deux.
Ce monde de développement est supprimé à l'arrêt. En déploiement Compose, M2 conserve
les parties dans SQLite et identifie chaque profil par cookie.

[État réel](docs/PROJECT_STATE.md) · [Roadmap MVP](docs/MVP_ROADMAP.md) ·
[Tests et démarrage](docs/DEVELOPMENT.md) · [Index](docs/INDEX.md)

## Ancien prototype M1 de traversée partagée

Lancer `python3 multiplayer/server.py` puis ouvrir `http://127.0.0.1:8080`. Deux navigateurs peuvent livrer des vivres au même entrepôt. [Essai entre PC et téléphone](multiplayer/README.md).

## Jouer hors ligne au prototype solo v0.13.2

Ouvrir [index.html](index.html) dans un navigateur récent. Ce fichier contient le jeu et ses sprites. Le navigateur stocke la partie localement et le menu **Transférer une sauvegarde** permet de l’exporter en JSON.

Pour voir le mobilier du pont, ajouter `?art=pilot02` à l’adresse du fichier puis ouvrir **Navire**. La Table des cartes est visible dès le départ. La réserve, l’établi et les couchettes apparaissent après leur installation au chantier. Le mobilier est aussi disponible avec `?art=pilot01`. L’ouverture normale utilise les dessins historiques. [Captures et vérifications du pont](docs/TEST_GRAPHICS_G2.md).

La v0.13 reprend les sauvegardes antérieures accessibles dans le même stockage. Si le navigateur isole les fichiers HTML, exporter la partie en JSON depuis l’ancienne version puis l’importer dans la nouvelle. Les versions antérieures sont disponibles aux tags [v0.12](https://github.com/Ryxeuf/archipel/tree/v0.12), [v0.11](https://github.com/Ryxeuf/archipel/tree/v0.11), [v0.10](https://github.com/Ryxeuf/archipel/tree/v0.10), [v0.9.2](https://github.com/Ryxeuf/archipel/tree/v0.9.2), [v0.9.1](https://github.com/Ryxeuf/archipel/tree/v0.9.1), [v0.9](https://github.com/Ryxeuf/archipel/tree/v0.9), [v0.8](https://github.com/Ryxeuf/archipel/tree/v0.8) et [v0.7.2](https://github.com/Ryxeuf/archipel/tree/v0.7.2).

## Première traversée sur téléphone

Depuis la carte à Port-Libre, acceptez la livraison proposée (5 vivres, 50 PO). Touchez le repère ◆ pour faire route vers le port indiqué. Touchez ailleurs pour corriger votre cap. Le relèvement de Port-Libre reste disponible en mer. À destination, appuyez sur **Livrer la cargaison**. Une nouvelle partie commence avec 18 vivres.

Les nouvelles parties regroupent les terres en archipels. Une partie importée ou reprise conserve sa géographie d’origine.

## Suivre ses activités et reprendre une partie

Ouvrir **Missions** pour retrouver la cargaison d’un contrat, une aventure, la patrouille, une commande de chantier ou la prochaine escale. Si une sauvegarde locale est illisible, le jeu essaie une version antérieure. Le menu **Transférer une sauvegarde** indique la récupération et permet de télécharger le fichier brut conservé.

## Construire une coque

Depuis **Navire → Atelier**, rejoignez le poste du pont et fabriquez des planches et des ferrures. À quai, ouvrez **Chantier naval → Construction navale** pour comparer les deux modèles, commander une coque et l’installer lorsqu’elle est prête. L’atelier permet aussi de suivre la commande en mer.

## Affronter la Patrouille des Brisants

Depuis Port-Libre, ouvrir **Missions → Patrouille corsaire** et accepter le signalement. Suivre le relèvement sur la carte ou tracer un cap direct avec un navigateur qualifié. Immobiliser le navire dans le rayon d’engagement et ouvrir le signalement depuis la carte pour engager le combat.

## Suivre Le dernier fanal

À Port-Libre, ouvrir **Missions → Aventures** et relever la position signalée. Utiliser le relèvement sur la carte maritime pour avancer en caps manuels ou tracer un cap direct avec un navigateur qualifié. Immobiliser le navire à proximité de l’épave, puis la fouiller. Suivre la piste jusqu’à l’île, débarquer et rejoindre le coffre à pied. La météo en cours figure sur la carte. Les rencontres en mer apparaissent lorsqu’un navire est à portée.

## Former l’équipage

Recruter un navigateur à la taverne de Port-Libre. À bord et à quai, ouvrir **Équipage**, mettre le capitaine et le marin au repos, puis sélectionner **Navigation**, le marin comme formateur et le capitaine comme élève. Une leçon demande quatre heures de jeu. Le menu indique l’avancement et les éventuelles interruptions. Après la leçon, les participants peuvent reprendre leurs affectations.

## Essayer la première expédition

1. Depuis Port-Libre, ouvrir **Missions** et accepter **Au-delà des eaux connues**.
2. Préparer les 20 bois. Boisvert produit du bois. Sur la partie de départ, la vente d’un lot de vivres peut aider à financer les achats au marché.
3. Depuis **Navire**, rejoindre la **Table des cartes** et ouvrir **Préparer l’expédition**. Le capitaine d’une nouvelle partie peut consulter la distance et la durée estimée. En solitaire, suivre le relèvement indiqué sur la carte maritime par une succession de caps manuels.
4. Pour déléguer, recruter à la taverne de Port-Libre un marin qualifié et l’affecter à **Navigation** dans **Équipage**. Les niveaux 20, 40 et 60 ouvrent respectivement le cap automatique, la modification des escales et les prévisions avancées. Reprendre le voyage après chaque escale.
5. Au comptoir de destination, ouvrir **Missions → Actives → Livrer la cargaison**. Utiliser **Retour à Port-Libre** pour rentrer, ou programmer un autre port connu.

## Observer le commerce régional

1. Rejoindre un comptoir et ouvrir **Marché → Production, besoins et arrivages**. Le marché distingue sa production, les marchandises en demande et les navires chargés en approche.
2. Ouvrir un autre marché, puis le **Carnet des marchés** depuis **Ports** ou **Marché**. Choisir le bois, les vivres ou le fer pour comparer les derniers prix relevés et leur date.
3. Revenir au comptoir pour actualiser les prix. Les marchands régionaux achètent sur leurs propres fonds et leur cargaison rejoint le stock du port à l’arrivée.

## Modifier et vérifier le prototype

Modifier les sections historiques dans `index.html` et les nouveaux modules dans `src/`. Pour réintégrer les modules dans le fichier autonome, exécuter `python3 tools/embed.py`. Vérifier ensuite avec `python3 tools/embed.py --check`.

Pour reconstruire les sprites Pilot 01, installer les dépendances de `tools/requirements-assets.txt`, exécuter `python3 tools/prepare_assets.py`, puis `python3 tools/embed.py`. Les sources, les pivots et la procédure de vérification sont décrits dans le [guide des assets](docs/ASSET_INTEGRATION.md).

Exécuter `python3 tools/verify.py` pour rejouer la suite. Elle utilise Node.js, Chromium, ChromeDriver et les dépendances de préparation des sprites.

Les [règles du jeu](docs/GAME_RULES.md), l’[architecture](docs/ARCHITECTURE.md), la [feuille de route](docs/ROADMAP.md) et l’[état du projet](docs/PROJECT_STATUS.md) détaillent le prototype. Les résultats et les commandes de vérification figurent dans le [rapport de tests v0.13](docs/TEST_REPORT_V0.13.md).

## Jouer en HTTPS

[Ouvrir Archipel](https://archipel.ryxeuf.fr). Avec la surcharge Compose, la racine mène à M2. La sauvegarde du solo reste locale et distincte de celle du serveur.

## Déploiement Docker avec Traefyx

Le serveur doit disposer de Docker Compose et du réseau externe `traefik-network` utilisé par Traefyx. Sur un nouveau clone, créer le secret une seule fois à la racine du dépôt puis démarrer le service.

```sh
(umask 077; set -C; docker run --rm dunglas/frankenphp:1-php8.5 php -r 'echo "APP_SECRET=",bin2hex(random_bytes(32)),PHP_EOL;' > .env)
docker compose up -d --build --wait
docker compose exec app php bin/console about
```

Conserver le fichier local `.env` hors de Git. Voir [le déploiement M2](docs/DEVELOPMENT.md) et la [recette HTTPS solo historique](docs/specs/DEPLOIEMENT_HTTPS.md).

## Mise à jour du serveur par cron

Utiliser un compte ayant accès au clone, à Git, à `flock` et à Docker. Après la mise à jour de `main`, le script reconstruit le service si le commit diffère de la dernière révision déployée avec succès. Une erreur de déploiement entraîne une nouvelle tentative au prochain passage.

Pour installer la tâche, récupérer le script une première fois sur `main` avec `git pull --ff-only origin main`, puis lancer `./deploy.sh`. Dans `crontab -e`, adapter le chemin du clone. Exemple toutes les cinq minutes :

```cron
*/5 * * * * /srv/archipel/deploy.sh >> "$HOME/archipel-deploy.log" 2>&1
```

Le script reste silencieux si le serveur est à jour ou si une exécution est déjà en cours. Les mises à jour et les erreurs apparaissent dans le journal. Le 13 décembre 2026, la recette sur deux dépôts locaux a vérifié la mise à jour en avance rapide, la relance sans changement, le verrou concurrent et le refus d'une branche différente ou de fichiers suivis modifiés.
