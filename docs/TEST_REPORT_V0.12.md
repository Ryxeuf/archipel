# Vérification d’Archipel v0.12

Les parcours utilisent le HTML autonome dans Chromium avec ChromeDriver. Le test tactile utilise une fenêtre émulée de 390 × 844 pixels CSS.

| Contrôle | Résultat observé |
| --- | --- |
| Migration v0.11 | Une sauvegarde issue du tag v0.11 est reprise en v9 avec combat résolu, indice de trésor, cale, réserve, améliorations et cap. |
| Artisanat | Le capitaine rejoint l’atelier à pied. Quatre planches et deux ferrures consomment huit bois et quatre fers. Chaque pièce occupe une place et les appels métier hors poste sont refusés. |
| Débit de la commande | Les matériaux et 45 PO sont prélevés une fois. Le chantier avance heure par heure. |
| Suspension et reprise | Le suivi à bord indique l’attente en mer. L’horloge du chantier reste figée à Boisvert. La commande sauvegardée après trois heures reprend à Port-Libre et se termine après huit heures admissibles. |
| Coque de transport | Le montage séparé à Boisvert donne une cale de 80 unités et multiplie la vitesse par 0,92. Le moteur de déplacement utilise cette vitesse et le montage survit au rechargement. |
| Coque fine | La fabrication se termine après douze heures. Le montage est refusé avec 62 unités, puis accepté à 60. La vitesse est multipliée par 1,12. |
| Annulation | Le remboursement est bloqué si la cale est trop pleine. L’or et les six pièces sont restitués une seule fois après libération de place. |
| Recyclage | Une pièce peut être recyclée à cale pleine. Une fabrication suivie d’un recyclage coûte une unité de matière. |
| Tactile | Un appui émulé passe la commande. Son état et son avancement restent lisibles sur écran étroit. |
| Hors ligne | Le parcours fonctionne avec le réseau coupé, sans erreur JavaScript ni chargement HTTP(S). |

## Régressions

- 9 contrôles de combat, 9 d’aventure, 13 d’apprentissage, 9 de capacités, 23 d’expédition, 15 d’économie et 4 cas complémentaires de voyage.
- 9 traversées accélérées couvrant trois graines et trois équipages, comparées aux prévisions.
- Témoins Pilot 01 et Pilot 02 vérifiés sur ordinateur et en émulation mobile. Les tests de préparation des sprites et le contrôle de l’incorporation des sources ont été rejoués.

## Reproduction

```sh
export PYTHONDONTWRITEBYTECODE=1
for suite in construction combat adventures progression capabilities expedition economy voyage_edges pilot_assets pilot_terrain; do
  python3 "tests/test_$suite.py"
done
python3 -m unittest discover -s tests -p test_prepare_assets.py
python3 tools/prepare_assets.py --check
python3 tools/embed.py --check
```

Certains scénarios préparent la cale et accélèrent les heures et les déplacements via le moteur. Le tactile est testé en émulation Chromium.

[Chantier naval sur mobile](screenshots/construction-mobile.png)
