# Interface de jeu M2 • 23 décembre 2026

Périmètre validé par Rémy le 23 décembre dans la discussion de refonte. Les [captures et arbitrages](../workshops/M2-P0/README.md) concernent le client multijoueur de /play.

| Chantier | Comportement attendu |
|---|---|
| UI-01 | Occuper la fenêtre, conserver les zones sûres et le plein écran. Ouvrir Détails sans déplacer le navire ni modifier la taille de la carte. |
| ART-01 | Utiliser le lot tropical par défaut. Un échec de chargement laisse les symboles et les tuiles incorporés utilisables. |
| UI-02 | Sur la carte centrée, distinguer la voile dorée, les ports du pacte et les comptoirs. La carte globale conserve des symboles compacts. Respecter les découvertes de chaque capitaine. |
| UI-03 | Afficher en priorité les alertes, l’or, les vivres et la coque sur écran étroit. Faire défiler le bandeau pour lire les autres mesures. Montrer la progression si la distance initiale est connue. |
| UI-04 | Toucher le cartouche ou la silhouette d’un bâtiment doit lancer le déplacement jusqu’à son entrée puis ouvrir le service. Conserver le menu Services du port. |

## Ressources et exploitation

Les quatre WebP originaux du jeu sont préparés à partir d’illustrations générées pour Archipel. Ils résident dans archipel-m2/multiplayer. Le navigateur demande harbor.webp (atlas, 576 × 384) et headings.webp (caps du navire) sur la carte, captain.webp à terre et quay.webp au port. Le serveur limite les lectures aux quatre routes nommées sous /api/art/. Le proxy retire le préfixe /play. Le cache privé dure un jour. Incrémenter le paramètre v du fichier modifié lors de son remplacement.

Les rectangles dans play.html séparent les six sprites à la première lecture. Les masques de clic suivent leur transparence et les bâtiments suivent les entrées de SERVICES. Le décor commun repose sur la grille 7 × 7. Le monde, les déplacements, les stocks et les sauvegardes restent sous les mêmes règles. Les variantes ?art=pilot01 et ?art=pilot02 restent sélectionnables. Utiliser ?art=classic pour comparer les symboles historiques.

## Vérification

Exécuter les suites m2 et e2e de tools/verify.py. Le scénario Chromium sans sonde contrôle le chargement, la stabilité de la carte avec Détails, les cibles des cartouches et le déplacement vers le marché à la souris et au toucher. En complément, bloquer /play/api/art/* et vérifier l’accès aux quatre services puis le retour à bord. Le jeu reste navigable sans les images.

## Navigation • retour mobile du 23 décembre

La caméra centrée déduit le zoom de la fenêtre du navigateur. Les ports, les îles et le navire utilisent cette même échelle. Le panneau Ports réduit la surface visible et recentre le cadre sans changer les distances affichées. Les coordonnées du monde et la durée des traversées restent identiques.

Le navire utilise huit orientations selon le cap vers sa cible. Les vues vers l’ouest sont obtenues par symétrie. Le sillage suit l’angle exact. En cas d’image indisponible, une flèche indique la direction.

| [Carte centrée](../workshops/M2-P0/cap-sud-ouest.jpg) | [Carte réduite avec Ports](../workshops/M2-P0/cap-ports.jpg) |
|---|---|
| ![Route sud-ouest](../workshops/M2-P0/cap-sud-ouest.jpg) | ![Même route et même échelle](../workshops/M2-P0/cap-ports.jpg) |

Captures de la carte dans Chromium à 390 × 844, avec les positions réelles des trois ports de départ et des îles de test. La largeur de dessin des ports passait de 172 à 105 px CSS. Elle reste à 70 px dans les deux vues. Les centres de Port-Libre et Boisvert passent de 109 à 149 px de distance en vue centrée ouverte.

La suite M2 contrôle les huit caps, l’arrêt et la séparation des ports. La suite e2e ouvre et referme Ports dans Chromium et compare la géométrie à chaque étape.
