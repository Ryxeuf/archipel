# Vérification d’Archipel v0.10

Les parcours utilisent le fichier HTML autonome sous Chromium 158.0.8127.107, piloté par ChromeDriver sous Linux.

## Aventure, rencontres et météo

| Contrôle | Résultat observé |
| --- | --- |
| Migration v0.9.2 | Le fichier du véritable tag v0.9.2 a produit une sauvegarde v6. La v0.10 l’a reprise en v7 avec compétences, expérience, leçon en cours, mission active, itinéraire, cap et relevé du marché. |
| Génération de l’épave | Trois graines et plusieurs ordres de génération ont donné des positions reproductibles dans la plage prévue. La révélation de la piste laisse la brume et les découvertes intactes. La fouille distante est refusée. |
| Chasse au trésor en solitaire | Un capitaine novice accepte la piste, rallie l’épave et l’île en caps manuels, débarque et marche jusqu’au coffre. L’ouverture paie 90 PO une seule fois, y compris après rechargement. La quête historique conserve sa progression. |
| Pêcheurs | La rencontre apparaît après 280 unités. Le capitaine peut stopper le navire dans le journal. Hors de portée, le bouton d’échange explique la limite. Après rechargement, l’achat de trois vivres débite 12 PO une seule fois. |
| Caboteur | Une offre distincte apparaît après 950 unités. Le refus n’altère ni la cale ni la trésorerie et survit au rechargement. Aucun doublon ne réapparaît. |
| Météo | Les conditions sont reproductibles, visibles sur la carte et leur coefficient se retrouve dans le déplacement réel. Le premier jour reste en mer maniable. |
| Prévision | Une traversée franchit une limite de bulletin. L’estimation avancée reste à moins d’un pas de mesure de la durée réelle et se distingue de l’aperçu à vitesse courante. Le calcul laisse la partie intacte. |
| Mobile | À 390 × 844 pixels CSS sous émulation tactile, des appuis réels acceptent la rumeur et tracent un cap manuel. Le dialogue et la carte tiennent dans l’écran. |
| Hors ligne | Chromium simule un réseau coupé pendant le parcours. Le jeu reste utilisable, sans erreur JavaScript ni chargement HTTP(S). |

## Régressions

- 13 contrôles d’apprentissage, 9 contrôles de capacités, 23 contrôles d’expédition, 15 contrôles d’économie et 4 cas complémentaires de voyage.
- 9 traversées accélérées couvrant trois graines et trois équipages, avec comparaison aux prévisions.
- Comparaison du témoin graphique Pilot 01 et des sprites historiques sur ordinateur et mobile simulé. Les interactions portuaires, l’exploration, les collisions, la sauvegarde, le pont et les sprites de secours ont été vérifiés.
- 3 tests de la chaîne de préparation des sprites. Vérification des fichiers générés et de leur incorporation dans le prototype.

## Reproduction

```sh
export PYTHONDONTWRITEBYTECODE=1
python3 tests/test_adventures.py --screenshots
python3 tests/test_progression.py
python3 tests/test_capabilities.py
python3 tests/test_expedition.py
python3 tests/test_economy.py
python3 tests/test_voyage_edges.py
python3 tests/test_pilot_assets.py
python3 -m unittest discover -s tests -p test_prepare_assets.py
python3 tools/prepare_assets.py --check
python3 tools/embed.py --check
```

Les tests accélèrent certaines traversées en appelant les fonctions de déplacement et d’horloge du jeu. Le contrôle mobile porte sur l’émulation Chromium.

[Journal des aventures sur mobile](screenshots/adventure-mobile.png)
