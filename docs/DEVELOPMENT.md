# Développer et vérifier Archipel

Commandes depuis la racine. Le chemin court M2 fonctionne avec Python 3.11+ (sqlite3
avec fonctions JSON) et Node 20+. Exécuté ici le 21 décembre 2026 avec Python 3.12.16,
SQLite 3.55 et Node 24.24. Aucun paquet à installer pour le jeu M2 local ou sa suite de base.

## Démarrer le navigateur

```sh
python3 -B -c "import sqlite3, sys; print(sys.version, sqlite3.sqlite_version)"
node --version
python3 -B archipel-m2/multiplayer/dev.py
```

Ouvrir [le jeu](http://127.0.0.1:8080/play) dans deux profils distincts. Un onglet actif
par profil. Le serveur écoute en boucle locale et reproduit le préfixe de l'API.
**Ctrl+C supprime le monde de test.** Fermer les profils de test après usage.
Les GET de `/play` et `/play?perf=1` et la syntaxe du JS injecté ont été vérifiés.
Le serveur brut sans ce préfixe ne suffit pas pour le navigateur. Aucun build frontal M2.

## Choisir une validation

| Depuis la racine | Ce que la commande prouve |
|---|---|
| `python3 -B tools/verify.py fast` | Suite historique M2, mouvement, atlas, positions et client simulé sur HTTP |
| `python3 -B tools/verify.py m2` | 44 lanceurs à l'audit, dont fast, reprise SQLite/Node, échanges, géographie, perf et 32 réceptions livrées |
| `python3 -B tools/verify.py e2e` | Deux profils simultanés 1280×800 et 390×844 émulé, sans puis avec diagnostic. Google Chrome ou Chromium et ChromeDriver compatible dans PATH |
| `python3 -B tools/verify.py receptions` | Toutes les spécifications de réception, y compris les fonctions attendues. Signale chaque échec et sort en erreur si une seule manque |
| `python3 -B tools/verify.py` | Suite solo historique, identique à `solo`. Nécessite Chromium, ChromeDriver, Node et Pillow |

- Pour un seul domaine, utiliser [l'index](INDEX.md). Exemple depuis la racine,
  `python3 -B archipel-m2/multiplayer/test_exchange_http.py`. Les anciens scripts
  utilisant des chemins relatifs se lancent depuis `archipel-m2/multiplayer/`.
  `test_client.cjs` est lancé par `test_navigation_http.py` qui fournit l'origine et la session.
- Avant livraison M2, lancer `m2` puis `e2e`. Vérifier manuellement le parcours modifié
  sur bureau et téléphone. Les tests de mouvement simulés ne mesurent pas la fluidité réelle.
- GitHub Actions exécute ces deux commandes dans `m2-navigation` sur PR vers main
  et sur lancement manuel. Les nouvelles révisions d'une PR remplacent les runs obsolètes.
  Aucun filtre de chemins, paquet à mettre en cache ou compilation nécessaire.
- Laisser les assertions Python actives. Tout nouveau comportement livré avec un script
  `test_reception_*.py` doit rejoindre `RECEPTIONS` dans `tools/verify.py` au même moment.
  Les quatre écarts de référence au 21 décembre sont DA09-003/005/008/010
  ([état](PROJECT_STATE.md)). Ils échouaient avant cette PR.
- Aucun linter global ni vérificateur de types JS configuré. Contrôles de syntaxe vérifiés
  sur les scripts concernés, en complément des tests.

```sh
git diff --check
sh -n deploy.sh
node --check archipel-m2/multiplayer/navigation.cjs
node --check archipel-m2/multiplayer/sailing.js
node --check archipel-m2/multiplayer/crew.js
node --check archipel-m2/multiplayer/perf-probe.js
```

## Diagnostic

Activer [le panneau local](http://127.0.0.1:8080/play?perf=1). Comparer intervalles
d'images, dessin, application de l'état et réseau, à trajet et appareil identiques.
`python3 -B docs/specs/perf_summary.py docs/specs/perf-before.jsonl` restitue huit
scénarios archivés. Pour une nouvelle mesure, `python3 -B archipel-m2/multiplayer/test_perf_chromium.py --benchmark`
(durée d'environ quatre minutes, hors CI, [protocole](specs/MVP-PERF-02.md)).

## Solo et assets

Dans un environnement virtuel, installer avec `python3 -m pip install -r tools/requirements-assets.txt`
(Pillow 13.0.0 déjà présent ici). Pour réincorporer des sources **solo** modifiées,
`python3 -B tools/embed.py`. Vérifier avec `python3 -B tools/embed.py --check`.
Le contrôle de l'HTML et les quatre tests de `python3 -B -m unittest discover -s tests -p test_prepare_assets.py`
passent sur la base auditée. `python3 -B tools/prepare_assets.py --check` échoue dès
`tree.png` dans cet environnement. Les PNG divergents ont les mêmes pixels RGBA décodés.
Conserver la comparaison binaire. Aucune régénération effectuée. ChromeDriver est absent
ici, ce qui empêche les suites navigateur locales.

## Compose, backend et déploiement

Commandes relues dans les fichiers du dépôt, **non exécutées** ici (Docker, PHP et
Composer absents). Utiliser un environnement autorisé avec Docker Compose, réseau
externe `traefik-network` et `APP_SECRET` local déjà configuré. Ne jamais le publier.
L'image installe les dépendances Composer verrouillées puis chauffe le cache Symfony.
Le dépôt n'installe pas PHPUnit. Voir [consignes PHP](../backend/AGENTS.md).

```sh
docker compose config --quiet
docker compose up -d --build --wait app m2
docker compose exec -T app php bin/console about
docker compose exec -T app php bin/console router:match /play
docker compose exec -T app php bin/console lint:container
docker compose logs --tail=60 m2
```

Le déploiement autorisé se fait depuis un clone propre de main avec `./deploy.sh`.
Prévoir Git, flock, Docker et une sauvegarde SQLite **hors Git** selon
[l'installation M2](../archipel-m2/INSTALLATION.md). Le script verrouille, avance
en fast-forward, vérifie Compose, recrée app et m2 puis marque le succès après attente.
Ne pas supprimer le volume m2-world. Contrôler ensuite le proxy, la reprise et la version.
