# Publication HTTPS du jeu solo

## Décision du 13 décembre 2026

La demande du propriétaire porte sur Symfony stable sous Docker et sur la desserte de `archipel.ryxeuf.fr` par Traefyx. Le [calendrier Symfony](https://symfony.com/releases) et Composer indiquent la version 8.2.1. Le verrou Composer fixe les dépendances. L’installation se fait dans une étape Docker distincte de l’exécution sous FrankenPHP avec PHP 8.5, comme pour le choix de serveur d’Améthyste.

Le sous-dossier `backend/` évite de mélanger les classes PHP avec les sources JavaScript de `src/`. Le contrôleur lit le fichier autonome déjà construit, sans duplication dans Git ni changement de version du jeu. Le navigateur doit revalider la réponse. Le déploiement ne publie ni les sources ni le serveur expérimental Python. Aucune base de données n’est nécessaire pour le jeu solo.

Comme pour Nuffle Arena, les labels Compose déclarent le routeur sur `websecure` et le résolveur `letsencrypt`. Le registre est `traefyx/domains.yml`. Le fournisseur Docker découvre le service sans redémarrage du proxy. Aucun port de l’application n’est publié sur l’hôte.

## Recette reproductible

Depuis la racine du clone, suivre les [instructions de démarrage](../../README.md#déploiement-docker-avec-traefyx), puis vérifier le service et la configuration en production.

```sh
docker compose ps
docker compose exec -T app php bin/console lint:container
docker compose exec -T app php bin/console lint:yaml config/
curl -sSI http://archipel.ryxeuf.fr/
curl -fsS https://archipel.ryxeuf.fr/ | cmp - index.html
curl -fsS https://archipel.ryxeuf.fr/index.html | cmp - index.html
curl -sS -o /dev/null -w '%{http_code}\n' https://archipel.ryxeuf.fr/.env
```

Attendus pour la recette en ligne : service sain, redirection permanente vers HTTPS, certificat accepté, fichiers identiques et réponse 404 pour le fichier privé.

## Résultats mesurés le 13 décembre 2026

Le conteneur est sain avec Symfony 8.2.1 en production, débogage désactivé et PHP 8.5.13. La validation Composer pour une application, le conteneur de services et les six fichiers YAML passent les contrôles. Après correction des chemins de stockage de Caddy pour le compte non privilégié, les journaux confirment l’écriture sous `/tmp`.

Le serveur renvoie HTTP 308 puis HTTPS 200 avec un certificat Let's Encrypt pour le domaine demandé. Les deux réponses HTML sont identiques au fichier Git par comparaison octet par octet. La requête sur `/.env` renvoie 404. La recette vérifie la distribution du jeu, sans tester une partie dans le navigateur.

Dans deux dépôts locaux avec une commande Docker simulée, un échec laisse la révision à déployer, la relance réussit, le passage suivant ne reconstruit rien et une avance rapide redéclenche la construction.
