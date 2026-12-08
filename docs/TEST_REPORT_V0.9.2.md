# Vérification d’Archipel v0.9.2

Les suites ont chargé le HTML autonome destiné au tag v0.9.2 sous Chromium 158.0.8127.107, piloté par ChromeDriver sous Linux.

## Apprentissage, formation et sauvegarde

| Contrôle | Résultat observé |
| --- | --- |
| Migration v0.9.1 | Le fichier du véritable tag v0.9.1 a produit la sauvegarde v5. La v0.9.2 l’a reprise en v6 avec compétences, début de pratique du marin, mission active, cap, étapes et carnet du marché. |
| Nouvelle partie | Le capitaine commence à 15 en Navigation, peut changer d’affectation depuis Équipage et doit recruter avant de suivre une leçon. |
| Navigation et vigie | L’expérience augmente lors du déplacement. Elle reste identique à quai, après l’arrêt et lorsqu’un cap existe mais que le moteur ne déplace pas le navire. |
| Pêche et entretien | Une prise ou une réparation effective crédite la pratique. Pêcher à quai ou attendre sans bois ne rapporte aucun point. |
| Récolte | Novice, chaque intervenant récolte une unité. À 60, le capitaine ou un marin qualifié peut prélever une deuxième unité. Le gisement, la place en cale et les points attribués reflètent les quantités prélevées. |
| Maîtrise | La même réparation fait franchir plus tôt un niveau au débutant. Le coût augmente par tranches de 20 niveaux. |
| Prévision | Une prévision déléguée compte la pêche du capitaine. La simulation laisse intacte la partie réelle et son résultat est cohérent avec la traversée. |
| Niveau gagné en traversée | Le calcul partagé tient compte du gain de vitesse au changement de niveau. Le test de frontière confirme l’arrivée avant un prélèvement de vivres. |
| Délégation et autonomie | Un capitaine à 19 franchit le seuil de 20 après quatre heures admissibles. Après le renvoi du formateur, il lance seul le cap automatique du contrat. Les seuils de niveau et d’écart, les doublons d’inscription et les participants identiques ont été vérifiés. |
| Interruption | Le départ en mer, le débarquement et un impayé mettent la leçon en pause. Le paiement permet la reprise. L’annulation ne crédite aucune expérience. |
| Sauvegarde v6 | La sauvegarde locale puis l’export et l’import JSON reprennent deux heures validées, les participants et leurs postes. La leçon se termine une seule fois après reprise. |
| Mobile | À 390 × 844 pixels CSS sous émulation tactile, le départ de la formation a été déclenché par un appui sur le bouton, puis le cours a été annulé depuis Équipage. |
| Hors ligne | Aucune erreur JavaScript ni requête HTTP(S) relevée dans ces parcours. |

## Régressions

- **9 contrôles des capacités**, dont la livraison du contrat en solitaire, le retour de sécurité et le cap engagé après la perte du navigateur.
- **23 contrôles d’expédition**, **15 contrôles d’économie** et **4 cas complémentaires de voyage**.
- **9 traversées accélérées** couvrant trois graines et trois équipages. Les contrôles comparent la durée, la pêche, les vivres et les soldes aux prévisions.
- Vérification de l’incorporation des sources dans `index.html` et du format des modifications Git.

## Reproduction

```sh
export PYTHONDONTWRITEBYTECODE=1
python3 tests/test_progression.py --screenshots
python3 tests/test_capabilities.py
python3 tests/test_expedition.py
python3 tests/test_economy.py
python3 tests/test_voyage_edges.py
python3 tools/embed.py --check
```

Certains scénarios accélèrent le mouvement et les heures de jeu ou positionnent un personnage juste avant un seuil. Le contrôle mobile se limite à l’émulation Chromium.

[Formation sur mobile](screenshots/progression-mobile.png)
