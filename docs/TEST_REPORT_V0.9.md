# Vérification d’Archipel v0.9

## Exécution

Le banc ouvre le fichier autonome `index.html` dans Chromium 158.0.8127.107 sous Linux. Il utilise Python 3, Chromium et le ChromeDriver correspondant. La sauvegarde antérieure est créée par le jeu extrait du tag `v0.8`.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 tests/test_economy.py --screenshots
PYTHONDONTWRITEBYTECODE=1 python3 tests/test_expedition.py
PYTHONDONTWRITEBYTECODE=1 python3 tests/test_voyage_edges.py
python3 tools/embed.py --check
```

## Économie et commerce régional

Les 15 contrôles ont réussi.

| Contrôle | Résultat observé |
| --- | --- |
| Migration v0.8 | Le démarrage migre la sauvegarde locale vers v4. L’import du JSON v0.8 conserve aussi la mission, le trajet en cours, la cargaison, l’or, la coque, l’équipage, la réserve, les découvertes et les stocks. |
| Profils procéduraux | Les profils de trois graines sont reproductibles avec deux ordres de génération des secteurs. La génération de ces profils ne révèle ni comptoir ni cotation. |
| Production, besoins et prix | Le cycle de stock produit la spécialité d’un comptoir et consomme les importations de la configuration testée. Un stock plus rare coûte davantage. |
| Commerce du capitaine | Les achats et les ventes de vivres déplacent effectivement les marchandises entre le marché et la cale. Ils ajustent l’or, le registre et le relevé local. |
| Carnet | Les fenêtres Ports et Marché ouvrent le carnet. Le prix à Port-Libre est daté et le comptoir indiqué par une mission reste absent tant qu’il est inconnu. |
| Découverte | Une traversée physique révèle le Comptoir des Pêcheurs et active ses marchands une seule fois. La génération des extrémités de leurs liaisons laisse les autres ports sous la brume. |
| Départ marchand | L’Écume achète 12 vivres au Comptoir des Pêcheurs. Le stock du vendeur et la caisse du marchand diminuent du montant attendu. La position du navire évolue avant que le stock destinataire change. |
| Sauvegarde en mer | Après sauvegarde et rechargement, la position, le cap, les fonds et la cargaison du marchand en transit sont conservés. |
| Arrivée marchande | L’Écume atteint le Comptoir de la Forge 18 secondes simulées après rechargement. Le marché reçoit les 12 vivres, la caisse marchande reçoit le produit de la vente et une seule livraison est inscrite dans le registre. Le rechargement conserve le résultat. |
| Fraîcheur des relevés | Au large, les stocks, prix et heures affichés dans le carnet restent ceux du dernier relevé malgré les changements en arrière-plan. Les ports connus sans relevé affichent un message d’invitation au marché local. |
| Actualisation locale | Revenir au comptoir et ouvrir le marché met à jour son relevé, sans changer celui de Port-Libre. La livraison de L’Écume figure dans les derniers arrivages. |
| Écran étroit | Le marché et le carnet sont utilisables à 390 × 844 pixels CSS sous émulation tactile. La sélection du fer affiche le meilleur écart brut calculé à partir des prix relevés, ici +4 PO/u vers le Comptoir des Pêcheurs. |
| Données importées | Le chargement conserve le mouvement de stock valide et écarte les quantités et prix économiques mal formés. |
| Brume au laboratoire | Le registre des marchands indique un comptoir non cartographié sans en afficher le nom. |
| Navigateur | Le journal Chromium ne contient aucune erreur et le jeu ne charge aucune ressource HTTP(S). |

## Régressions

- Les **23 contrôles d’expédition** et les **9 traversées accélérées** ont réussi, y compris la migration v0.7.2, la navigation, la logistique, la pêche et la livraison au comptoir.
- Les **4 vérifications complémentaires** ont réussi. Elles couvrent l’abandon d’un cap, le planificateur et son historique, les effets de l’équipement, ainsi que l’alerte de vivres et le transfert d’une sauvegarde en mer.
- L’intégration des sources dans `index.html` a été vérifiée.

## Méthode et limites

Le banc avance l’horloge et appelle les fonctions de mouvement et d’économie du jeu pour suivre le transfert de bout en bout sans attendre la durée réelle. L’essai des prix initialise les stocks d’un comptoir pour isoler l’effet de la rareté. Les profils ont été comparés sur trois graines. La livraison avec sauvegarde en mer a été suivie sur une liaison de la graine `premiers-vents`. Le rendu mobile a été observé en émulation Chromium.

## Captures

- [Marché sur ordinateur](screenshots/economy-desktop.png) — Production, besoins, prochaine arrivée et dernière livraison au Comptoir de la Forge.
- [Carnet sur mobile](screenshots/economy-mobile.png) — Cotations de fer avec dates de relevé, écart brut et ports connus sans relevé.
