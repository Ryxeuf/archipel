# Archipel — Art Pack Pilot 02

Pack technique candidat, non encore intégré au jeu. Complète Pilot 01, sans le remplacer.

## Contenu
- `assets/raw/pilot-02/sailor-reference.png` : planche générée originale RGBA 1254 × 1254 (16 poses).
- `assets/processed/pilot-02/characters/sailor-reference-walk.png` : atlas RGBA 256 × 256, trames 64 × 64, pivot (32,53). Lignes SE, SO, NO, NE, soit dx>0, dy>0, dx<0, dy<0 ; colonnes 0 à 3, première pose utilisée au repos. Une même échelle est appliquée à toutes les poses. La marche est un candidat graphique : vérifier alternance des pieds, orientation, stabilité et cadence dans le moteur. Pas encore de calques de vêtements ni d'outils.
- `assets/processed/pilot-02/terrain/` : 7 tuiles de base (herbe, sable, terre, rue pavée, planches, eau peu profonde, eau profonde) et 14 transitions herbe/sable ; PNG 64 × 32, pivot (32,16), projection 2:1, atlas 448 × 96. Le bitmask des transitions est décrit dans le manifeste : partager les valeurs de coins entre cellules voisines pour un raccord cohérent. Les autres transitions (eau/sable, terre/herbe, etc.) ne sont pas incluses. Textures procédurales originales dans une palette compatible avec le pack pilote, sans modification de la grille du moteur.
- `assets/processed/pilot-02/manifest.json` : métadonnées et rectangles d'atlas ; candidat, ne pas écraser le manifeste existant.
- `assets/processed/pilot-02/previews/` : test graphique 7 × 7 et aperçu animé des directions.
- `tools/prepare_pilot02.py` : reconstruction déterministe (Python 3, Pillow, numpy).

## Reproduction
Depuis la racine du pack (ou du dépôt après fusion des dossiers) :

```sh
python -m pip install Pillow numpy
python tools/prepare_pilot02.py
```

Le script contrôle 16 trames non vides et non coupées ainsi que la géométrie d'un assemblage 7 × 7 (49 × 1024 pixels opaques, ni recouvrement, ni trous intérieurs). La preview est une scène artificielle, pas une capture du jeu. Les résultats visuels et la marche doivent être validés en jeu.

## Intégration par Codex
Consulter `docs/ASSET_INTEGRATION.md`, `docs/ART_DIRECTION.md` et `docs/ROADMAP.md` du dépôt Archipel. Copier les dossiers du pack sans écraser d'assets existants. Mettre à jour le pipeline d'incorporation hors ligne et conserver les anciens sprites en secours. Pour les sols, commencer par les clés `grass`, `sand`, `street`; le pont et les eaux nécessitent une adaptation du rendu existant. Les transitions demandent des règles purement visuelles de sélection par coins partagés, sans changement de biomes, collisions, sauvegardes ni génération logique. Pour les personnages, tester d'abord le nouvel atlas sur une seule variante, en conservant le capitaine et les autres variantes existantes ; vérifier l'ordre des directions, la sélection, la profondeur et le cycle de marche. Ne pas généraliser à tous les marins si cela efface leur identité. Respecter l'échelle logique locale 84 × 42 et les stations du pont. Préserver le fichier autonome et `python3 tools/embed.py --check`.
