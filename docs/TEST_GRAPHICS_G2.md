# Recette G2 — Mobilier du pont

Ouvrir `index.html?art=pilot01` ou `index.html?art=pilot02`, puis **Navire**. La Table des cartes est visible dès le départ. La réserve, l’établi et les couchettes s’affichent lorsque ces modules sont installés au chantier. L’atelier fixe conserve un dessin distinct de l’établi installé.

Les quatre PNG de 64 × 64 px utilisent le pivot de leur manifeste (32, 53), placé sur la case du mobilier. Le tri de profondeur et les zones de clic utilisent toujours les positions logiques. La version v0.13.1 lit et écrit le format de sauvegarde v10.

Sur les grands sprites, le haut de l’image peut dépasser la zone d’interaction. Utiliser l’appui du meuble sur le pont ou le libellé de la station.

| Format | Pont historique | Pont Pilot |
| --- | --- | --- |
| Ordinateur | [Capture](screenshots/pilot-deck-desktop-legacy.png) | [Pilot 01](screenshots/pilot-deck-desktop-pilot01.png) |
| Mobile émulé, 390 × 844 CSS | [Capture](screenshots/pilot-deck-mobile-legacy.png) | [Pilot 02](screenshots/pilot-deck-mobile-pilot02.png) |

Le test Chromium compare deux configurations d’aménagement dans chaque mode. Le pont historique et le secours complet concordent pixel pour pixel avec la référence v0.13. Dans les deux modes Pilot, les quatre sprites sont dessinés aux pivots attendus. La Table des cartes, l’atelier et les modules restent accessibles par leurs chemins existants. La capacité de la réserve, le coût des réparations et le nombre de places restent identiques. Les parcours s’exécutent avec le réseau coupé.

```sh
python3 -B tests/test_pilot_deck.py --screenshots
python3 tools/verify.py
```
