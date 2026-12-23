# Archipel • Refonte P0 du 23 décembre 2026

Synthèse de la proposition et de l’accord de Rémy sur les cinq chantiers P0. Les maquettes Capitaine et Horizon conduisent à une interface adaptative unique. Le bandeau compact sur téléphone et le panneau Détails réutilisent les mêmes commandes que sur ordinateur. Les décors de démonstration fixes ne permettent pas de respecter la carte personnelle et les positions dynamiques. La carte reste donc calculée par le jeu, avec des sprites séparés. Les ports partagent encore la même place. La personnalisation par port, le nouvel inventaire, les portraits d’équipage et les animations restent hors du lot.

## Captures du client

Monde local temporaire, Chromium 158, 390 × 844 et 1 366 × 768. Il s’agit du client M2 servi par dev.py. Le code de la maquette autonome ne sert pas à la simulation.

| Format | Mer | Quai |
|---|---|---|
| Téléphone | [Carte](mer-mobile.jpg) | [Escale](quai-mobile.jpg) |
| Ordinateur | [Carte](mer-desktop.jpg) | [Escale](quai-desktop.jpg) |

## Vérifications locales

Les 48 scripts M2 passent. En complément des contrôles [de réception](../../specs/M2-INTERFACE-P0.md), essai tactile sous Chromium aux formats 320 × 568, 390 × 844, 844 × 390 et 1 366 × 768. Le marché, le chantier naval, le cartographe et la taverne ouvrent chacun leur fenêtre après le déplacement. Le retour à bord fonctionne aussi à 390 × 844 avec les trois WebP bloqués. Ces mesures concernent des écrans simulés.

## Premier embarquement et navigation compacte

Le joueur nomme son bateau et choisit Soleil, Lagon ou Braise. Les trois voilures utilisent la même coque et les mêmes règles. Les variantes des atlas sont calculées une fois par couleur et réutilisées sur les caps et au quai. La préférence locale est associée à l’identifiant du capitaine dans ce navigateur. Elle reste hors des sauvegardes du monde et ne change pas la représentation chez les autres joueurs.

Le bandeau ouvre le détail des ressources. Le menu et ce panneau permettent de modifier le navire. Le bouton de liste à droite affiche les actions secondaires, les missions et la météo sans redimensionner la carte. Une pastille signale les actions disponibles.

| Accueil | À quai | Ressources |
|---|---|---|
| ![Accueil](accueil.jpg) | ![À quai](bord.jpg) | ![Ressources](ressources.jpg) |

[Vue ordinateur](bord-desktop.jpg)

Contrôles locaux sur monde temporaire avec Chromium en 320 × 620, 390 × 844, 844 × 390 et 1280 × 800. Vérifier la saisie vide, la reprise après rechargement, l’annulation de la personnalisation, les alertes de vivres et de coque, le défilement des détails et la stabilité de la carte. Exécuter également `python tools/verify.py m2`.
