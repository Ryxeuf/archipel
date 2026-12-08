# Vérification d’Archipel v0.9.1

Les neuf contrôles de capacités ont réussi sous Chromium 158.0.8127.107, sous Linux. Les tests chargent directement le fichier autonome `index.html` et utilisent ChromeDriver.

## Capacités et délégation

| Contrôle | Résultat observé |
| --- | --- |
| Migration v0.9 | Une sauvegarde créée par le jeu du tag `v0.9` est chargée depuis la clé v4 et enregistrée en v5. Le capitaine reçoit 60 en Navigation. Le cap, la mission active, les escales, l’or et le carnet des marchés sont conservés. Depuis la table des cartes, le capitaine accède aux prévisions avancées. |
| Début de partie | Le capitaine commence à 15. Il peut consulter la carte à la table, obtenir une estimation de distance et de durée et prendre un cap manuel jusqu’à 240 unités. Les appels métier refusent le cap automatique vers le comptoir de mission, l’ajout d’escale et la prévision avancée. Le retour à Port-Libre reste disponible. |
| Seuils et exécutants | Deux marins à 35 ne débloquent pas la planification. Un marin à 40 la débloque et atteint la prévision à 60. Le registre identifie un seul exécutant et tient compte de l’affectation et de la solde. |
| Poste, équipement et disponibilité | Le registre refuse un outil ou un poste manquant et une tâche continue incompatible. Dans le jeu, la prévision et la modification des escales sont refusées lorsque le capitaine quitte la position de la table. |
| Capitaines marchands | Le seuil de cap automatique est identique pour un pilote marchand. L’autorisation est refusée à 19 et accordée à 20. |
| Recrutement, impayé et retour | La taverne de Port-Libre présente un navigateur qualifié. Son recrutement et son affectation à Navigation ouvrent les actions. La réaffectation puis l’impayé bloquent les nouveaux caps, et le navire poursuit son étape vers Boisvert. Le cap engagé, l’impayé et l’étape restante survivent au rechargement. Le navire peut ensuite revenir à Port-Libre. |
| Mission longue en solo | Le capitaine novice accepte le contrat, rejoint Boisvert, vend 5 vivres et achète 20 bois. Il rejoint le comptoir en 15 caps manuels depuis Boisvert, sans saut de position, puis livre les 20 bois avec changement de stock et versement de la récompense. |
| Écran étroit | À 390 × 844 pixels CSS sous émulation tactile, les compétences restent visibles et la préparation affiche les seuils manquants avec une estimation simple. Un appui sur la carte maritime trace un cap manuel. |
| Navigateur | Le journal Chromium ne contient aucune erreur et le jeu ne charge aucune ressource HTTP(S). |

## Régressions

- Les **23 contrôles d’expédition**, les **9 traversées accélérées** et les **4 cas complémentaires de voyage** ont réussi.
- Les **15 contrôles d’économie** ont réussi, y compris les stocks, les relevés datés et le transit marchand sauvegardé.
- Les sections de `index.html` correspondent à leurs sources.

## Reproduction

```sh
export PYTHONDONTWRITEBYTECODE=1
python3 tests/test_capabilities.py --screenshots
python3 tests/test_expedition.py
python3 tests/test_economy.py
python3 tests/test_voyage_edges.py
python3 tools/embed.py --check
```

Les tests avancent l’horloge et appellent le moteur de mouvement pour accélérer les traversées. La mission solo utilise les ressources d’une nouvelle partie et le cap manuel du jeu. Les tests isolés initialisent le niveau, la position à la table et les compteurs d’équipage utiles à chaque comparaison. Le contrôle mobile porte sur l’émulation Chromium.

[Préparation d’expédition sur mobile](screenshots/capabilities-mobile.png)
