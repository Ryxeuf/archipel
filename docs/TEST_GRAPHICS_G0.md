# Recette graphique G0/G1 — Pilot 01

Le témoin s’ouvre en ajoutant `?art=pilot01` à l’adresse d’`index.html`. Débarquer à Port-Libre pour voir le palmier et le rocher. L’île des Brumes montre aussi le buisson à baies et le coffre fermé. Sans ce paramètre, le jeu emploie le catalogue historique. Le rendu conserve les atlas de marche d’origine sur le pont.

## Captures avant/après

Même graine (`premiers-vents`), même position et même caméra pour chaque paire. Les captures « avant » viennent du HTML au tag `v0.9.2`. Les captures « après » utilisent le HTML du chantier avec le témoin activé.

| Scène | Format | Avant | Après |
| --- | --- | --- | --- |
| Port-Libre | 1440 × 1000, DPR 1 | [Historique](screenshots/pilot-desktop-p0-legacy.png) | [Pilot 01](screenshots/pilot-desktop-p0-pilot01.png) |
| Île des Brumes | 1440 × 1000, DPR 1 | [Historique](screenshots/pilot-desktop-i0-legacy.png) | [Pilot 01](screenshots/pilot-desktop-i0-pilot01.png) |
| Port-Libre | 390 × 844 CSS, DPR 2 | [Historique](screenshots/pilot-mobile-p0-legacy.png) | [Pilot 01](screenshots/pilot-mobile-p0-pilot01.png) |
| Île des Brumes | 390 × 844 CSS, DPR 2 | [Historique](screenshots/pilot-mobile-i0-legacy.png) | [Pilot 01](screenshots/pilot-mobile-i0-pilot01.png) |

La [planche comparative sur fonds clair et sombre](screenshots/pilot01-comparaison.png) montre les quatre sprites à la même échelle. Les palmes de premier plan recouvrent encore partiellement le coffre sur l’île des Brumes. Le coffre reste identifiable et sa case reste accessible au clic et au toucher.

## Résultats

| Contrôle | Résultat |
| --- | --- |
| Sources | 8 PNG vérifiés par SHA-256 et identiques aux originaux de `data/`. Inventaire également copié à l’identique. |
| Sorties G0 | 8 PNG RGBA 64 × 64 avec marge transparente, rectangles sans chevauchement, manifeste et registre régénérés à l’identique. Les tests contrôlent les clés intégrées, les marges et les PNG orphelins. |
| Scènes G1 | Port-Libre et île des Brumes rendus dans les deux profils. Les canevas sans `?art=pilot01` correspondent pixel pour pixel au rendu historique. |
| Secours | Après avoir rendu le PNG du palmier illisible, le dessin du sprite correspond pixel pour pixel à l’historique. |
| Port et île | Les quatre services ouvrent depuis leur label ou la silhouette du bâtiment, après déplacement jusqu’à l’entrée. Les rochers et bâtiments restent infranchissables. La récolte épuise les baies et le bois. Le coffre peut être examiné, puis son état et la position sont restaurés au rechargement. |
| Pont | Déplacement d’un marin et pixels distincts sur deux trames de marche. Accès à la table des cartes et retour sur le pont à la case prévue. |
| Hors ligne | HTML chargé par `file://`, réseau désactivé dans Chromium, aucune ressource HTTP(S) relevée. |
| Régressions du jeu | Cinq suites réussies : expédition, économie, capacités, progression, cas limites de voyage. Elles couvrent notamment les sauvegardes historiques, les missions, le commerce, le laboratoire, les aménagements et la formation. |

## Performances

Chromium et ChromeDriver 158.0.8127.107 sous Linux. Les tests mobiles utilisent l’émulation tactile de Chromium sur le même ordinateur. Le chargement correspond à la médiane de sept ouvertures locales par profil, entrelacées après échauffement, avec cache réseau désactivé et stockage local vidé entre les mesures. Le dessin comprend `drawLocal()` et la lecture d’un pixel Canvas. La médiane et le 95e centile sont calculés sur 60 dessins après 20 dessins d’échauffement. Ce test force une lecture de pixels pour chaque dessin.

| Profil et scène | Chargement avant → après | Dessin médian avant → après | Dessin p95 avant → après |
| --- | ---: | ---: | ---: |
| Ordinateur, Port-Libre | 19,8 → 20,7 ms | 3,1 → 3,1 ms | 3,2 → 3,3 ms |
| Ordinateur, île des Brumes | 19,8 → 20,7 ms | 3,2 → 3,2 ms | 3,4 → 3,3 ms |
| Mobile simulé, Port-Libre | 57,6 → 68,8 ms | 2,4 → 2,5 ms | 2,6 → 2,6 ms |
| Mobile simulé, île des Brumes | 57,6 → 68,8 ms | 2,5 → 2,4 ms | 2,6 → 2,6 ms |

- HTML autonome de **256 863 → 283 115 octets**, soit **+26 252 octets (+10,2 %)**, y compris le catalogue expérimental lorsque l’on ouvre le jeu en mode historique.
- Les quatre PNG expérimentaux pèsent **18 876 octets**. Les quatre images historiques correspondantes occupent **1 826 octets** et sont toujours incorporées.
- Les quatre images décodées par Chromium en mode Pilot représentent **64 Kio** de pixels RGBA supplémentaires. Cette estimation couvre les pixels décodés, hors allocations du navigateur, copies et GPU.
- Pillow a décodé les quatre PNG en **0,190 ms** pour l’historique et **0,328 ms** pour le pilote. Médiane de sept séries de 50 décodages mémoire.

## Reproduction

Utiliser Python avec Pillow 13.0.0 (zlib-ng 1.3.1 dans l’environnement de référence), Chromium et ChromeDriver dans le `PATH`. Lancer les commandes depuis la racine du dépôt.

```sh
python3 tools/prepare_assets.py
python3 tools/embed.py
python3 tools/prepare_assets.py --check
python3 tools/embed.py --check
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p test_prepare_assets.py
python3 tools/preview_pilot.py

reference=$(mktemp -d)
git show v0.9.2:index.html > "$reference/index.html"
PYTHONDONTWRITEBYTECODE=1 python3 tests/test_pilot_assets.py \
  --before "$reference/index.html" --screenshots

for suite in expedition economy capabilities progression voyage_edges; do
  PYTHONDONTWRITEBYTECODE=1 python3 "tests/test_$suite.py" || exit 1
done
```

Les huit rectangles, gabarits et points de contact sont éditables dans `assets/pilot-01-crops.json`. Le [guide d’intégration](ASSET_INTEGRATION.md) décrit leur normalisation.

## Visuels à régénérer ou à reprendre

| Visuel | Reprise attendue |
| --- | --- |
| Souche, coffre ouvert/vide et buisson cueilli | La [recette G1](TEST_GRAPHICS_G1.md#souche-et-coffre-vidé) couvre les nouvelles variantes de la souche et du coffre vide. Le jeu retire le buisson quand il est épuisé. |
| Taverne, marché, chantier naval et cartographe | Détourer sur un véritable canal alpha, ou régénérer si le damier est fusionné à la silhouette. Contrôler aussi le tronçon de quai et le panneau de la planche. |
| Tuiles de sol, rue, quai, planches et eau | Les blocs Pilot 01 demandent des surfaces planes et des raccords 2:1. Éprouver d’abord les 21 tuiles candidates Pilot 02 en jeu, puis compléter les raccords manquants, notamment eau/sable. |
| Personnages | Les 13 poses Pilot 01 servent de références pour les portraits et costumes. Éprouver l’atlas candidat Pilot 02 en mouvement avant de produire d’autres atlas à quatre directions et quatre trames par direction. |
| Table des cartes, établi, réserve, couchettes et autres éléments du pont | Les quatre PNG déjà normalisés demandent une calibration en scène. Reprendre les socles et débords si nécessaire. Barre, trappe, mât, accessoires et coque séparée restent à préparer pour G2. |
