# Vérification d’Archipel v0.13

Les parcours navigateur chargent le HTML autonome. Le contrôle tactile utilise Chromium à 390 × 844 pixels CSS.

| Contrôle | Résultat observé |
| --- | --- |
| Partie mixte v0.12 | Une sauvegarde issue du vrai tag v0.12 réunit une victoire, un indice de coffre, une formation et un chantier à deux heures, un contrat et un cap engagé. La reprise en v10 conserve ces états, la cargaison et les compétences. |
| Tableau de suivi | Les activités actives correspondent à la partie. Les raccourcis ouvrent les fiches existantes et l’état est identique après sauvegarde puis rechargement. |
| Tactile | Un appui ouvre le journal d’aventure depuis le tableau. La fenêtre tient à 390 × 844. |
| Début de partie | Le tableau indique où trouver les premières offres de Port-Libre. Il affiche la patrouille dès que le signalement est ouvert. |
| Sauvegarde en arrière-plan | L’événement de changement de visibilité sauvegarde l’état courant. Une clé modifiée depuis le dernier instantané est préservée dans ce scénario. |
| Ancienne clé illisible | En l’absence de clé courante, le fichier legacy illisible est préservé et la génération valide suivante est reprise. |
| Deux générations illisibles | Des clés v10 et v9 invalides laissent place à une véritable sauvegarde v0.11. Le brut v10 reste disponible après rechargement. |
| Export du secours | L’archive téléchargée correspond octet pour octet au fichier illisible fourni au navigateur. |
| Import invalide | Un JSON tronqué et une position d’exploration invalide sont refusés. La partie, son emplacement local et son archive restent intacts. |
| Secours existant | Deux fichiers illisibles distincts sont préservés lorsque l’emplacement de secours est occupé, même après une demande de sauvegarde. |
| Hors ligne | Les parcours fonctionnent avec le réseau coupé, sans erreur JavaScript ni chargement HTTP(S). |

## Régressions

- 10 contrôles de construction, 9 de combat, 9 d’aventure, 13 d’apprentissage, 9 de capacités, 23 d’expédition, 15 d’économie et 4 cas complémentaires de voyage.
- 9 traversées accélérées couvrant trois graines et trois équipages, comparées aux prévisions.
- Témoins Pilot 01 et Pilot 02 vérifiés sur ordinateur et en émulation mobile. Les tests de préparation des sprites, le contrôle d’incorporation des sources et la syntaxe JavaScript ont été rejoués.

## Reproduction

```sh
python3 tools/verify.py
python3 -B tests/test_consolidation.py --screenshots
```

Certains scénarios accélèrent le mouvement et les heures de jeu ou préparent le niveau et la cargaison nécessaires à une comparaison. La récupération exige une sauvegarde encore lisible pour restaurer les progrès. Lorsque l’archivage est impossible, le fichier original est conservé. La partie ouverte en mémoire peut être exportée.

[Suivi des activités sur mobile](screenshots/consolidation-mobile.png)
