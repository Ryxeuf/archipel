# Vérification d’Archipel v0.11

Les parcours utilisent le HTML autonome. Les tests navigateur sont réalisés sous Chromium et ChromeDriver avec émulation tactile à 390 × 844 pixels CSS.

| Contrôle | Résultat observé |
| --- | --- |
| Migration v0.10 | Une sauvegarde issue du tag v0.10 est reprise en v8 avec indice de trésor, rencontre, formation, route et compétences. |
| Génération | Trois graines donnent des positions reproductibles dans le rayon prévu. Accepter le signalement ne modifie ni les découvertes ni la brume. |
| Engagement | Un novice peut atteindre le corsaire en caps manuels. Les appels métier refusent l’engagement à terre, hors de portée, en mouvement ou à 15 % de coque. |
| Garde et reprise | Le premier tour retire 14 points au corsaire et 5 au navire joueur. Le rechargement conserve le tour et les coques. Le cap, la réparation manuelle et l’entretien automatique sont suspendus pendant le combat. |
| Victoire | L’adversaire ne riposte pas au tour final. La prime de 85 PO est versée une seule fois après répétition des actions et rechargement. |
| Retrait | La position, la cale et la trésorerie sont conservées. Le cap manuel redevient disponible. |
| Défaite | La coque reste à 15 %. Le test vérifie la perte de 20 PO avec une trésorerie suffisante et de 7 PO avec une trésorerie de 7 PO. Le retour à Port-Libre reste possible. |
| Tactile | Des appuis émulés acceptent le signalement, tracent un cap manuel, engagent le combat et sélectionnent la garde. |
| Hors ligne | Le navigateur fonctionne avec le réseau coupé, sans erreur JavaScript ni chargement HTTP(S). |

## Régressions

- 9 contrôles d’aventure, 13 d’apprentissage, 9 de capacités, 23 d’expédition, 15 d’économie et 4 cas complémentaires de voyage.
- 9 traversées accélérées sur trois graines et trois équipages.
- Témoins Pilot 01 et Pilot 02 vérifiés sur ordinateur et en émulation mobile. Les tests de préparation des sprites et les vérifications d’incorporation ont été rejoués.

## Reproduction

```sh
export PYTHONDONTWRITEBYTECODE=1
for suite in combat adventures progression capabilities expedition economy voyage_edges pilot_assets pilot_terrain; do
  python3 "tests/test_$suite.py"
done
python3 -m unittest discover -s tests -p test_prepare_assets.py
python3 tools/prepare_assets.py --check
python3 tools/embed.py --check
```

Les traversées accélérées utilisent les fonctions de déplacement et d’horloge du jeu. Le tactile a été testé en émulation Chromium.

[Combat sur mobile](screenshots/combat-mobile.png)
