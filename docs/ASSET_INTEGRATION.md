# Intégration des assets — Art Pack Pilot 01

Le premier lot G0 produit huit PNG normalisés. Le témoin G1 intègre quatre ressources du lot avec `?art=pilot01` sur le prototype v0.9.2 en Canvas 2D. La direction artistique associe pixel art isométrique détaillé, couleurs tropicales et silhouettes lisibles. Voir [le rapport G0/G1](TEST_GRAPHICS_G0.md).

## 1. Sources graphiques

Les huit originaux et leur inventaire sont conservés sous `data/assets/archipel-art-pilot-01-sources/assets/raw/pilot-01/`. Le pipeline lit leurs copies à l’identique dans `assets/raw/pilot-01/` et vérifie les SHA-256 avant toute découpe. Les identifiants de cellules servent de repères. Les rectangles réellement calibrés sont dans `assets/pilot-01-crops.json`.

Les deux planches complémentaires d’états épuisés sont conservées sous `assets/raw/pilot-01/states/`, avec leur propre inventaire et les références visuelles utilisées. Le pipeline vérifie leurs SHA-256, puis normalise la souche et le coffre vidé sur le même cadre et le même pivot que le premier lot. Les deux états utilisent les clés de dessin existantes `stump` et `clue_empty`. Voir [les captures des états épuisés](TEST_GRAPHICS_G1.md#souche-et-coffre-vidé).

| Planche | Disposition indicative | Nombre | Statut |
| --- | --- | ---: | --- |
| terrain-environment.png | 4 × 4, 2 cellules vides | 14 | découpe, raccords et normalisation |
| crew-01.png | 5 × 1 | 5 | poses fixes, références de style |
| ship-furniture.png | 3 × 2 | 6 | découpe et ancrages |
| port-buildings.png | 3 × 2 | 6 | fond à détourer ou régénérer |
| deck-modules.png | 3 × 3 | 9 | découpe, empreintes et ancrages |
| harbor-props.png | 4 × 3 | 12 | découpe et nettoyage |
| crew-02.png | 4 × 2 | 8 | poses fixes, références de style |
| island-resources.png | 4 × 3 | 12 | découpe, états des ressources |
| **Total** | | **72** | variantes et doublons compris |

Les 8 sources inspectées sont des PNG RGBA 1448 × 1086. Les sept planches hors bâtiments ont environ 55–71 % de pixels d'alpha <= 8 (selon la planche : 54,2–71,0 %), mais cela ne garantit pas la propreté des contours. La planche bâtiments ne contient que 4,0 % de pixels d'alpha <= 8 ; 50,8 % ont un alpha compris entre 9 et 239. Le damier apparent ne doit pas être pris pour un véritable fond transparent. Ne pas appliquer un simple chroma key global sur une couleur présente dans les objets. Les feuilles ne sont ni des atlas d'animation ni des tilesets prêts pour le moteur. Certaines silhouettes dépassent la grille indicative ; découper par rectangles ajustés et vérifier visuellement.

## 2. Contraintes du moteur existant

- `index.html` est l'unité de distribution hors ligne. `tools/prepare_assets.py` génère le registre du pilote en base64, puis `tools/embed.py` l'incorpore avec les autres modules de `src/`. Le bloc historique fournit les images et les masques de clic des services, ainsi que les images de secours.
- `ASSETS` contient des PNG incorporés avec largeur, hauteur et ancre en pixels. `sprite(name,x,y,scale)` dessine les images dans le contexte local avec lissage désactivé et une échelle par défaut 84/64. `drawLocal()` dessine les terrains puis trie les objets selon x+y. Les tuiles sources actuelles font 64 × 32 et l'empreinte locale affichée à l'échelle logique fait 84 × 42. Ne pas changer la grille ni la projection 2:1, la caméra, les coordonnées de jeu ou les points d'interaction.
- `insideServiceSprite()` utilise les dimensions, l'ancrage et l'alpha de l'image pour la sélection des bâtiments. Tester les clics, les labels, les entrées de services et l'ordre de profondeur après remplacement ; éviter les zones opaques parasites.
- Le pont est actuellement dessiné par Canvas (`drawDeckHull`, `drawDeck`, fonctions de mobilier). La carte maritime est un rendu distinct. Ne pas remplacer le pont navigable par l'image décorative d'un navire entier. Ne pas changer `deckTiles`, stations, accès, emplacements des modules ou collisions pour une simple refonte visuelle.
- `drawDeckCharacter()` utilise pour les marins des trames de 64 × 64, 4 images de marche par direction, sur une feuille 256 × 256 ; le pivot actuel est (32,53). L'ordre actuel des lignes correspond à dx>0, dy>0, dx<0, dy<0 ; conserver cette convention ou fournir une conversion explicite. Le capitaine a actuellement une pose statique avec déplacement animé. Ne pas sacrifier l'animation des marins au profit de poses fixes.
- Conserver le mode laboratoire, les sauvegardes JSON, les identifiants de gameplay et les comportements existants. Un changement de sprite ne doit pas changer les stocks, prix, compétences, missions, capacités, pathfinding ou le nombre de cases occupées.

## 3. Pipeline du premier lot

Installer Pillow dans un environnement Python de développement, puis lancer les commandes depuis la racine.

```sh
python3 -m pip install -r tools/requirements-assets.txt
python3 tools/prepare_assets.py
python3 tools/embed.py
python3 tools/prepare_assets.py --check
python3 tools/embed.py --check
```

`prepare_assets.py` vérifie les fichiers PNG de l’inventaire puis applique les rectangles explicites de la recette. Le seuil alpha 96 isole la plus grande composante connexe des objets sélectionnés, en préservant les trous de la silhouette. Le redimensionnement Lanczos conserve les proportions. La recette fixe pour chaque objet le point de contact dans la silhouette redimensionnée. Le pipeline aligne ce point sur (32, 53) et vérifie qu’une marge transparente entoure le cadre de 64 × 64 px. Le manifeste enregistre les dimensions, le rectangle alpha, l’ancre, l’empreinte de référence, l’état de validation, le repli et les SHA-256. Seules les entrées avec une clé historique sont générées dans le registre du témoin.

`--check` recalcule et compare les sorties octet pour octet. Il signale aussi les PNG dont la recette a été retirée. La recette est validée avec Pillow 13.0.0 et zlib-ng 1.3.1. Une autre compilation de Pillow peut produire un flux PNG comprimé différent pour les mêmes pixels. `embed.py --check` fonctionne avec la bibliothèque standard et vérifie les sections incorporées.

Arborescence actuelle

```text
assets/
  raw/pilot-01/             # copies vérifiées de data/assets/
  pilot-01-crops.json       # rectangles, gabarits et points de contact
  processed/pilot-01/       # huit cadres PNG RGBA
  manifest.json
src/
  assets.generated.js       # quatre sprites incorporés à index.html
tools/
  prepare_assets.py
  preview_pilot.py
```

### Organisation cible des lots suivants

```text
assets/
  raw/pilot-01/             # originales, jamais modifiées
  processed/
    terrain/                # PNG RGBA normalisés
    environment/
    characters/
      portraits/
      sheets/
      layers/               # futur
    ships/
    deck/
    buildings/
    props/
    items/
  manifest.json             # métadonnées et correspondances stables
  previews/                 # scènes de vérification
tools/
  prepare_assets.py         # découpage/contrôles reproductibles
  embed_assets.py           # ou extension de embed.py
src/
  assets.generated.js       # généré et incorporé à index.html
```

Calibrer chaque lot avec ses rectangles réels et contrôler les contours sur fonds clair et sombre. Le nettoyage du premier lot s’applique aux huit objets calibrés. Les autres planches demanderont un détourage adapté ou des masques manuels, en particulier le faux damier des bâtiments et les tuiles raccordables.

### Tailles, empreintes et pivots

| Famille | Cible initiale | Pivot |
| --- | --- | --- |
| Sol | surface plane en losange 64 × 32 | centre (32,16) |
| Petits objets/ressources | départ 64 × 64, plus si nécessaire sans modifier l'empreinte | point de contact au sol, ajusté par objet |
| Bâtiments | commencer à l'échelle actuelle, autoriser une texture plus haute que 64 px si nécessaire | centre de l'empreinte logique au sol |
| Mobilier | échelle cohérente avec une case du pont, pas de socle décoratif bloquant | centre de la case/support |
| Personnages de scène | trames 64 × 64, option haute résolution seulement si justifiée | pieds (32,53) pour les marins existants |
| Portraits | 128 × 128 ou 256 × 256 proposés | sans pivot de scène |

Les tuiles générées ont des faces latérales et certaines ressemblent à des blocs ; produire des surfaces planes, des variantes de raccord et des bords exacts en 2:1 avant remplacement du sol. Ajouter des tuiles de quai/rue et planches de pont, absentes sous forme de tuiles répétables. Tester un assemblage 7 × 7, toutes orientations de transitions, absence de trous et de motifs trop répétitifs. L'eau du moteur reste en place tant qu'un rendu cohérent n'est pas validé. Redimensionner en conservant les proportions, sans déformer une image pour forcer son cadre. Évaluer les contours à l'échelle réelle (le nearest-neighbor au rendu reste requis, la préparation peut nécessiter un rééchantillonnage contrôlé et des retouches pixel par pixel). La hauteur graphique ne définit jamais une collision.

### Métadonnées

Exemple de structure (valeurs illustratives, pas un rectangle ou un pivot mesuré) :

```json
{
  "id": "terrain.grass",
  "file": "terrain/grass.png",
  "source": "terrain-environment.png",
  "size": [64, 32],
  "anchor": [32, 16],
  "footprint": [1, 1],
  "legacyKey": "grass",
  "state": "reviewed"
}
```

Inclure pour chaque sprite : identifiant visuel stable, fichier, source et rectangle de découpe réel, largeur/hauteur, pivot, empreinte logique de référence, échelle logique par scène si différente, états/animations éventuels, état de validation, clé historique et variante de secours. Le manifeste ne remplace pas les données métier de collision ou de station. Les atlas animés ont taille de trame, ordre des directions, nombre de trames et cadence. Le chargeur doit gérer les échecs sans rendre une action inaccessible.

## 4. Personnages et modularité

Les 13 visuels actuels sont des références de costumes et de morphologies, ou des portraits statiques après découpe. Ils ne constituent pas un jeu de calques interchangeables. Un personnage ne change pas automatiquement de visage, de corps ou de métier parce qu'il apprend une compétence ou change de poste.

Produire d'abord un personnage humain de référence, quatre directions cohérentes et quatre images par direction (repos + cycle de marche documenté ; si le repos partage la première image du cycle, le documenter). Préserver le pivot entre trames, la silhouette, l'échelle et les couleurs. Utiliser un atlas test 256 × 256 et contrôler en mouvement. Puis introduire des calques de peau/corps, coiffure/barbe, vêtements, couvre-chef et outils, synchronisés image par image. Le vêtement et l'outil doivent être indépendants de l'accès métier à une compétence. Ne pas créer un atlas par combinaison. Découpler identité visuelle, équipement et affectation. Les outils visibles par tâche et animations spécifiques (pêche, réparation, récolte, barre) viennent ensuite. Conserver la variante animée historique tant qu'une nouvelle animation complète n'est pas validée.

## 5. Ordre d'intégration

### Lot A — objets statiques et scène témoin
- Préparer arbre, rocher, baies, coffre fermé, table des cartes, établi, réserve et couchettes. Prévoir explicitement souche, coffre vide et états épuisés, absents des nouvelles planches ; conserver les anciens si nécessaire.
- Associer terrain et ressources aux clés existantes `grass`, `sand`, `street`, `tree`, `stump`, `rock`, `food`, `clue`, `clue_empty`. Un élément sans fonctionnalité métier (herbes, coquillages, eau, bananes, trésor générique) reste un concept ou décor non interactif, ne crée pas une nouvelle ressource.
- Préparer les bâtiments `tavern`, `market`, `yard`, `cartographer` uniquement après validation du détourage et des entrées. Garder les anciennes images en secours.
- Produire un aperçu comparatif de Port-Libre et d'une île sauvage, avec les anciens/nouveaux sprites à même zoom sur ordinateur et mobile.

### Lot B — pont
- Associer barre, table des cartes, cale/trappe, atelier, réserve alimentaire, couchettes, mât, accessoires à leurs stations actuelles. Conserver les formes procédurales du pont, les accès et les niveaux d'amélioration visibles. Éliminer ou adapter les socles de bois et les plantes décoratives des modules si elles se superposent au pont.
- La silhouette de sloop complète est réservée à une vignette de navire ou à un aperçu (après calibrage) ; la carte maritime garde ses marqueurs et la scène du pont reste navigable.
- Valider les personnages en mouvement derrière/devant mobilier, la profondeur x+y et les zones de clic indépendantes du visuel. Un équipement décoratif ne confère pas d'action ou bonus supplémentaire.

### Lot C — personnages, terrain et extensions
- Remplacer les portraits d'abord, puis les sprites animés après validation des quatre orientations. Éviter les variations de silhouette incohérentes et conserver l'identité persistante.
- Préparer les tuiles de transition, variantes de terrain, chemins et quai. Les ressources et éléments d'aventure supplémentaires seront intégrés quand le gameplay associé sera disponible.
- Générer les planches manquantes : atlas personnage de référence, états épuisés/ouverts, tuiles raccordables (sol, rue, bois), coque/pont et éléments séparés, variantes visuelles et futures épaves/ruines. Ne pas produire des dizaines d'atlas avant validation du pack pilote.

## 6. Contrôles et livrables

- Scripts reproductibles, manifeste validé : PNG décodables, dimensions conformes, rectangles non chevauchants ou explicitement approuvés, ancrages dans les cadres, alpha et marges corrects ; empreintes des sources enregistrées.
- Scènes de test : Port-Libre (4 services, entrées et labels), île sauvage (récolte et épuisement), pont (stations, mobilier, modules et déplacements), carte maritime/expédition, taverne (portraits), chargement d'une sauvegarde v0.9 ou version courante.
- Comparaison visuelle à taille réelle sur ordinateur et mobile, notamment 390 × 844 CSS, différents zooms/DPR et deux fonds contrastés. Aucun faux damier ni halo, profondeur cohérente, noms lisibles, boutons stables.
- Mesurer poids avant/après, durée de chargement, mémoire d'images et coût des frames ; éviter les PNG originaux de 1448 × 1086 dans le fichier de jeu. Définir un budget après mesure du pilote plutôt qu'un seuil arbitraire. Tester sans réseau et `python3 tools/embed.py --check`.
- Exécuter les tests existants de régression et compléter ceux du rendu. Pas de changement de version ou tag pour la documentation seule ; lors d'une livraison jouable suivre AGENTS.md. Actualiser le CHANGELOG, PROJECT_STATUS, ART_DIRECTION et le rapport de tests en distinguant assets bruts, préparés, intégrés et testés.

Critère de passage : une scène de port, une scène d'île et un pont cohérents visuellement, sans régression de gameplay ni dépendance réseau, et une chaîne de préparation documentée qui permette de remplacer ou d'ajouter un sprite sans modifier les règles du jeu.

## 7. Périmètre et état

Les huit planches sont inventoriées. Le registre du témoin contient le palmier, le rocher, les baies et le coffre fermé. La table des cartes, l’établi, la réserve et les couchettes sont découpés et disponibles comme candidats au chantier du pont. La souche, le coffre vidé, les bâtiments et les tuiles utilisent les sprites historiques en jeu. Les atlas de marche historiques restent actifs sur le pont. Le [rapport de recette](TEST_GRAPHICS_G0.md) détaille les captures, les tests et les visuels à reprendre avant d’élargir G1.

## 8. Art Pack Pilot 02 — premières ressources normalisées

Le contenu de l’archive Pilot 02 est conservé dans `data/assets/archipel-art-pilot-02/`. Les chemins ci-dessous sont relatifs à ce dossier.

- `assets/raw/pilot-02/sailor-reference.png` : source RGBA générée, 1254 × 1254.
- `assets/processed/pilot-02/characters/sailor-reference-walk.png` : atlas candidat 256 × 256, 16 trames 64 × 64, pivot (32,53), directions dans l'ordre dx>0 (SE), dy>0 (SO), dx<0 (NO), dy<0 (NE). La première trame sert au repos.
- `assets/processed/pilot-02/terrain/` : sept tuiles de base (herbe, sable, terre, rue pavée, planches, eaux peu profonde et profonde), quatorze transitions herbe/sable et atlas 448 × 96. Tuiles RGBA 64 × 32, pivot (32,16). Les transitions utilisent des coins partagés, bitmask documenté dans le manifeste. Les raccords eau/sable et autres familles ne sont pas fournis.
- `assets/processed/pilot-02/manifest.json` : métadonnées et rectangles d'atlas ; `previews/` : aperçu d'assemblage 7 × 7 et GIF de marche.
- `tools/prepare_pilot02.py` : reconstruction déterministe avec Pillow et NumPy.

**Vérifié hors jeu :** 16 trames présentes et non coupées ; 21 tuiles de dimensions exactes ; assemblage 7 × 7 sans trou intérieur ni chevauchement de pixels opaques. La scène de prévisualisation est artificielle. Les cycles de marche, les raccords à l'échelle de la caméra, la cohérence artistique et les interactions sont à valider dans le moteur. Les textures de sol sont générées procéduralement, dans la palette cible. Aucun changement de code ni de sauvegarde à ce stade.

Le témoin `?art=pilot02` incorpore les tuiles d’herbe, de sable, de rue et les trois raccords 06, 0c et 0e autour de la case de débarquement sauvage. Les textures viennent directement du pack conservé sous `data/`. Le pipeline vérifie leur format, leur ancrage et leur masque alpha commun. Si une tuile échoue au chargement, toute la scène utilise les sols historiques. Voir [la recette terrain et les captures](TEST_GRAPHICS_G1.md).

Pour le raccord eau-sable, `prepare_assets.py` produit trois variantes à partir du sable, de ses raccords 06 et 0c et de l’eau peu profonde. Le mélange et la transparence suivent la distance aux deux bords d’eau, dans le même repère que les tuiles du pack. Les trois PNG sont écrits sous `assets/processed/pilot-02/` et leurs sources, dimensions, pivots et SHA-256 figurent sous `pilot02Shore` dans le manifeste. Ils sont dessinés sur les cases existantes du débarcadère sauvage.

La prochaine validation de personnage portera sur une seule variante de marin. Les vêtements et outils modulaires, les états de ressources épuisées et les autres transitions restent à produire.

