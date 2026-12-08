# Recette G1 — Terrains Pilot 02

Ouvrir `index.html?art=pilot02` et débarquer à Port-Libre ou sur l’île des Brumes. Le mode reprend les objets du Pilot 01 et ajoute trois sols (herbe, sable et rue) et trois raccords herbe/sable autour du débarcadère sauvage. Les bitmasks 06, 0c et 0e partagent les coins de la case de sable. La grille de jeu conserve les mêmes cases et états. Le dessin du terrain repasse intégralement sur les sols historiques si une tuile du lot est indisponible.

Les six PNG 64 × 32 viennent du pack sous `data/assets/archipel-art-pilot-02/`. Le pipeline vérifie le pivot (32, 16) et l’alpha commun avant de les incorporer. Les modes `pilot01` et historique restent accessibles.

## Captures comparatives

| Scène | Format | Pilot 01 | Pilot 02 |
| --- | --- | --- | --- |
| Port-Libre | 1440 × 1000, DPR 1 | [Avant](screenshots/terrain-desktop-p0-pilot01.png) | [Après](screenshots/terrain-desktop-p0-pilot02.png) |
| Île des Brumes | 1440 × 1000, DPR 1 | [Avant](screenshots/terrain-desktop-i0-pilot01.png) | [Après](screenshots/terrain-desktop-i0-pilot02.png) |
| Port-Libre | 390 × 844 CSS, DPR 2 | [Avant](screenshots/terrain-mobile-p0-pilot01.png) | [Après](screenshots/terrain-mobile-p0-pilot02.png) |
| Île des Brumes | 390 × 844 CSS, DPR 2 | [Avant](screenshots/terrain-mobile-i0-pilot01.png) | [Après](screenshots/terrain-mobile-i0-pilot02.png) |

## Tests et mesures

Chromium headless sous Linux, réseau désactivé, mobile simulé avec commandes tactiles. Les tests vérifient les trois raccords dans la scène réelle, le repli si un PNG échoue, l’identité de la grille, l’accès aux services et l’épuisement des ressources.

Le témoin Pilot 01, les trois tests de préparation des assets et les six suites de régression de la v0.10 passent également.

| Scène | Dessin médian Pilot 01 → Pilot 02 | p95 Pilot 01 → Pilot 02 |
| --- | ---: | ---: |
| Port-Libre, ordinateur | 3,1 → 3,1 ms | 3,2 → 3,2 ms |
| Île des Brumes, ordinateur | 3,2 → 3,2 ms | 3,3 → 3,3 ms |
| Port-Libre, mobile simulé | 2,4 → 2,5 ms | 2,6 → 2,6 ms |
| Île des Brumes, mobile simulé | 2,5 → 2,5 ms | 2,6 → 2,6 ms |

Mesures sur 60 dessins après 20 dessins d’échauffement, avec lecture d’un pixel Canvas à chaque mesure. Le HTML autonome passe de 306 343 à 332 636 octets sur la base v0.10 (+26 293 octets).

```sh
python3 tools/prepare_assets.py
python3 tools/embed.py
python3 tools/prepare_assets.py --check
python3 tools/embed.py --check
PYTHONDONTWRITEBYTECODE=1 python3 tests/test_pilot_terrain.py --screenshots
```

## Raccord eau-sable sur la v0.13

`?art=pilot02` ajoute trois tuiles semi-transparentes au débarcadère sauvage et à ses deux prolongements. La bande d’eau peu profonde se fond dans le fond marin existant. Le repère de débarquement reste visible. L’herbe du reste de l’île et les quais de Port-Libre gardent leur rendu.

| Écran | Avant | Après |
| --- | --- | --- |
| Ordinateur, 1440 × 1000, DPR 1 | [Littoral précédent](screenshots/shore-desktop-before.png) | [Raccord eau-sable](screenshots/shore-desktop-after.png) |
| Mobile simulé, 390 × 844 CSS, DPR 2 | [Littoral précédent](screenshots/shore-mobile-before.png) | [Raccord eau-sable](screenshots/shore-mobile-after.png) |

La recette vérifie les trois tuiles effectivement dessinées, le rendu de Port-Libre identique pixel pour pixel, la grille de l’île identique et le retour aux sols historiques après échec de décodage d’une tuile de rive. Les clics, les appuis tactiles, les services, la récolte et le coffre sont testés hors ligne.

Les quatre tests du pipeline et les dix suites Chromium de régression de la v0.13 passent également.

Sur l’île des Brumes, le dessin médian reste à 3,2 ms sur ordinateur et passe de 2,5 à 2,4 ms sur mobile simulé. Le p95 passe respectivement de 3,4 à 3,3 ms et de 2,6 à 2,5 ms. Le HTML autonome passe de 379 512 à 392 990 octets (+13 478 octets) sur la base v0.13.

```sh
reference=$(mktemp -d)
git show v0.13:index.html > "$reference/index.html"
PYTHONDONTWRITEBYTECODE=1 python3 tests/test_pilot_terrain.py \
  --before-shore "$reference/index.html" --screenshots
```

Le raccord est limité au débarcadère sauvage. Le pack fournit aussi des candidats pour le pont et la marche, à valider dans leurs chantiers respectifs.

## Souche et coffre vidé

Dans les témoins `?art=pilot01` et `?art=pilot02`, une souche assortie au palmier apparaît après la dernière coupe. L’examen du coffre révèle un coffre ouvert et vide. Les images historiques restent disponibles pour le mode standard et en secours. Les baies épuisées disparaissent selon la règle existante.

| Écran | Sprites historiques | Pilot 01 |
| --- | --- | --- |
| Ordinateur, 1440 × 1000, DPR 1 | [Avant](screenshots/depleted-desktop-before.png) | [Après](screenshots/depleted-desktop-after.png) |
| Mobile simulé, 390 × 844 CSS, DPR 2 | [Avant](screenshots/depleted-mobile-before.png) | [Après](screenshots/depleted-mobile-after.png) |

Les mêmes états épuisés, position et caméra sont repris dans les captures. La recette hors ligne vérifie l’épuisement du bois et des baies, l’examen du coffre, le dessin des deux nouveaux PNG et le repli si leur décodage échoue. Le dessin médian reste à 3,2 ms sur ordinateur et passe de 2,5 à 2,4 ms sur mobile simulé. Le HTML autonome passe de 392 990 à 402 793 octets (+9 803 octets). Les deux PNG normalisés pèsent 7 150 octets au total.

```sh
reference=$(mktemp -d)
git show 5eb0f39:index.html > "$reference/index.html"
PYTHONDONTWRITEBYTECODE=1 python3 tests/test_pilot_resource_states.py \
  --before "$reference/index.html" --screenshots
```
