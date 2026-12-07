# Vérification d’Archipel v0.8

## Exécution

Le banc lance le fichier autonome `index.html` dans Chromium via ChromeDriver. Le test de migration génère sa sauvegarde depuis le fichier historique du tag `v0.7.2`. Il vérifie la migration locale au démarrage puis l’import du même fichier JSON par le menu du jeu.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 tests/test_expedition.py --screenshots
```

La commande nécessite Python 3, Chromium et le ChromeDriver correspondant dans le `PATH`. Exécution vérifiée avec Chromium 158.0.8127.107 sous Linux. `--screenshots` recrée les deux captures.

## Résultats des 23 contrôles

| N° | Résultat observé |
| --- | --- |
| 1 | La sauvegarde v0.7.2 conserve le cap, la coque, la cargaison, l’or, l’équipage, l’aménagement, la carte, le contrat et l’île déjà récoltée. Une mission disponible et un itinéraire utilisable sont initialisés. |
| 2 | L’offre de transport est disponible à Port-Libre. Le repère du comptoir est absent de la carte avant acceptation. |
| 3 | L’acceptation ajoute la mission au journal actif sans changer la cargaison ni l’or. |
| 4 | Le numéro, les coordonnées et le nom du comptoir restent identiques pour la même graine avec une génération des secteurs dans un autre ordre. |
| 5 | Le repère, sa fiche et la légende de mission apparaissent sur la carte globale avant la découverte naturelle du comptoir. |
| 6 | La prévision calcule le trajet et la consommation du capitaine. Six unités de vivres supplémentaires apportent six jours d’autonomie. |
| 7 | La réserve permet de charger cinq unités de plus dans la configuration vérifiée et ajoute cinq jours d’autonomie. |
| 8 | L’affectation du navigateur augmente la vitesse et réduit la durée prévue à trajet constant. |
| 9 | L’affectation du pêcheur augmente la pêche prévue. Le marin rapporte effectivement des vivres pendant la traversée. |
| 10 | Le planificateur ajoute, réordonne et retire les escales. Il recalcule les étapes et la prévision. |
| 11 | Le départ fixe le cap sur Boisvert et le navire se déplace progressivement vers le port. |
| 12 | L’interruption immobilise le navire, conserve les escales et autorise la reprise. Un détour vers Port-Libre conserve aussi le trajet. Le pilote marque un arrêt à Boisvert. |
| 13 | La livraison au bon comptoir avec 19 des 20 bois requis est refusée. L’or et les stocks restent identiques. |
| 14 | Le journal permet la livraison après le repérage de Boisvert, les achats au marché et la traversée vers le comptoir. La cale perd 20 bois et l’or augmente du montant annoncé. |
| 15 | Le bois livré est ajouté au stock réel du comptoir et visible sur les étals du marché. |
| 16 | Une demande répétée de livraison, y compris après rechargement, laisse l’or et la cargaison à leur valeur d’après-livraison. |
| 17 | L’abandon retire la mission des missions actives et rend la livraison indisponible. |
| 18 | Une sauvegarde manuelle en pleine traversée restaure la mission, le trajet, le cap, la position, la cargaison et l’heure. La route peut se poursuivre jusqu’au comptoir. |
| 19 | Les quatre services restent accessibles à pied depuis le quai. Le retour au navire fonctionne depuis le cartographe. |
| 20 | La marche sur le pont, l’accès à la carte par la table, le zoom et le retour à la navigation fonctionnent. |
| 21 | Le capitaine rejoint l’île des Brumes, récolte une ressource naturelle et retourne au navire par la plage. |
| 22 | À 390 × 844 pixels CSS, la mission ouvre l’accès à la table des cartes. Le planificateur tient dans la largeur et permet de lancer le voyage. |
| 23 | Aucune entrée d’erreur dans Chromium ni ressource HTTP(S) chargée par le jeu. |

## Traversées accélérées

Les neuf combinaisons ont atteint leur comptoir et livré la cargaison. Chaque simulation commence avec 18 vivres et 24 bois. Le tableau indique la durée mesurée en secondes du jeu en temps réel, les vivres à l’arrivée et le produit de la pêche.

| Graine | Équipage | Durée | Vivres restants | Vivres pêchés | Soldes payées |
| --- | --- | ---: | ---: | ---: | ---: |
| `premiers-vents` | Capitaine seul | 145,50 s | 17 | 0 | 0 PO |
| `premiers-vents` | Capitaine et pêcheur | 145,50 s | 17 | 2 | 3 PO |
| `premiers-vents` | Capitaine, navigateur et pêcheur | 126,25 s | 18 | 3 | 6 PO |
| `îles-du-sud` | Capitaine seul | 133,75 s | 17 | 0 | 0 PO |
| `îles-du-sud` | Capitaine et pêcheur | 133,75 s | 19 | 3 | 3 PO |
| `îles-du-sud` | Capitaine, navigateur et pêcheur | 120,25 s | 17 | 2 | 6 PO |
| `contre-courant` | Capitaine seul | 135,75 s | 17 | 0 | 0 PO |
| `contre-courant` | Capitaine et pêcheur | 135,75 s | 19 | 3 | 3 PO |
| `contre-courant` | Capitaine, navigateur et pêcheur | 125,75 s | 17 | 2 | 6 PO |

Les prévisions correspondent aux vivres restants, à la pêche et aux soldes observées pour les neuf traversées. L’écart maximal sur la durée est de 0,215 s, inférieur au pas d’accélération de 0,25 s.

## Vérifications complémentaires

```sh
PYTHONDONTWRITEBYTECODE=1 python3 tests/test_voyage_edges.py
python3 tools/embed.py --check
```

Les quatre scénarios complémentaires passent dans Chromium.

- L’abandon d’une mission retire sa destination encore inconnue du cap et des étapes, en laissant le navire à sa position et l’inventaire intact.
- La préparation ouverte depuis une mission sélectionne son comptoir. Le clavier suit l’escale déplacée, la fiche d’un port se réactive à l’arrêt et les arrivées sont conservées dans l’ordre.
- Un charpentier sur une coque à 76 % consomme 4 bois en deux réparations, ou 2 avec l’établi. Avec 22 bois au départ, seule la configuration équipée conserve les 20 bois requis. L’ajout d’un quatrième marin grâce aux couchettes accroît les rations et les soldes prévues.
- Un départ à court de vivres affiche l’alerte et reste possible. L’export puis l’import d’un fichier v0.8 en cours de trajet restaurent la mission, le cap et l’itinéraire.

Les contrôles de régression de la v0.7.2 ont aussi été exécutés contre le nouveau fichier. Ils passent pour le bouton de retour en haut à droite, la récolte épuisée, les services portuaires, l’accès à la carte globale par le pont et la consultation centrée depuis la terre et le laboratoire.

## Méthode et limites

- La partie principale commence avec les ressources de départ. Après le repérage de Boisvert par la carte locale et le retour à Port-Libre, le capitaine lance l’itinéraire, vend 5 vivres et achète 20 bois à Boisvert. Sa cargaison à la reprise contient 24 bois et 13 vivres. Le trajet conserve les déplacements et les prélèvements du moteur avec une heure de jeu toutes les 4 secondes simulées.
- Le cas de refus ramène temporairement le bois en cale à 19 au comptoir, puis rétablit la quantité issue des transactions avant le clic de livraison. Les tests isolés d’autonomie, de pêche et de migration initialisent les données qu’ils comparent. Les neuf simulations initialisent leurs équipages et cargaisons de départ puis utilisent les fonctions réelles de navigation, de consommation et de livraison.
- L’interface mobile a été vérifiée sous émulation Chromium à 390 × 844 pixels CSS, avec défilement vertical du planificateur et lancement du cap. Le rendu sur un appareil physique et les autres navigateurs restent à vérifier.

## Captures

- [Ordinateur](screenshots/expedition-desktop.png) — Itinéraire à deux escales, avec Boisvert et le comptoir sur la carte globale.
- [Mobile](screenshots/expedition-mobile.png) — Prévision et escale dans le planificateur à 390 × 844 pixels CSS.
