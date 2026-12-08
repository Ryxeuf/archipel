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

Le raccord entre l’eau et le sable reste à produire. Le pack fournit aussi des candidats pour le pont et la marche, à valider dans leurs chantiers respectifs.
