# MVP-05/06 et premier effet économique en commun

Une identité invitée est créée sur demande et retrouvée par cookie. Le serveur conserve l’empreinte de la clé. Le client lit un instantané au premier plan et adresse des ordres par POST avec la révision observée. Le serveur choisit les coordonnées, le temps d'arrivée, la quantité et le paiement. Le départ est possible dans les deux sens. La position intermédiaire et la visibilité à 65 unités sont calculées avec la même heure pour les deux capitaines ; le voyage engagé arrive à son terme même après déconnexion.

La commande de livraison exige une escale à Boisvert, le contrat accepté et les 5 vivres en cale. Une transaction SQLite débite la cale, ajoute 50 PO, clôt le contrat et crédite l’entrepôt. Une ancienne révision est refusée et la lecture suivante restitue l’état acquis. Ce premier essai utilise des primes scénarisées et un entrepôt commun consultable à distance.

Recette reproductible depuis la racine : `python3 -B tests/test_shared_crossing.py`. Elle couvre livraison anticipée refusée, double demande d’identité séquentielle, ordres concurrents y compris répétition, intégrité des stocks et reprise avec le même cookie après redémarrage. [Protocole pour deux joueurs](../../multiplayer/README.md).

## Cap manuel du 13 décembre 2026

Le serveur accepte une destination dans le secteur 210 × 125. À cinq unités ou moins d’un quai, il fixe l’arrivée au port. Il calcule la position courante à l’heure de réception de chaque correction, puis la durée du nouveau segment à 12 unités par seconde. Une escale exige une arrivée au quai. Les arrêts et les destinations en eau libre laissent le navire en mer. L’instantané commun utilise la même interpolation pour le capitaine et les navires visibles. La base conserve les deux extrémités du segment et l’heure d’arrivée. La migration des anciens trajets réutilise leur port de départ et leur échéance initiale.

## Premier achat partagé · v0.13.5-m1

Le serveur cote cinq vivres selon la formule d’achat du jeu solo (base 5, stock de référence 40, coefficient de rareté, majoration de 12 %, arrondi supérieur à l’unité). L’achat est réservé au quai de Boisvert et respecte la capacité de 65. L’ordre inclut la révision du capitaine et le prix total vu au clic. Le serveur recalcule ce prix sous verrou et valide stock, port, cale et fonds. Une modification du tarif appelle une nouvelle décision du joueur. Stock, or, cargaison, reçu et révision sont inscrits dans la même transaction. Une répétition d’un ordre déjà exécuté est refusée par la révision et le reçu reste consultable.

Le registre des ventes est créé au démarrage y compris sur une ancienne base. Les recettes restent dans le registre du port. Les primes de la mission existante continuent à être scénarisées. Aucun réapprovisionnement passif : les cinq unités livrées sont disponibles à l’achat dès la validation de la livraison.

## Revente v0.13.6-m1

À Port-Libre, revendre les lots achetés à Boisvert dans l’ordre d’achat. La première offre est de 45 PO pour cinq vivres. Elle baisse de 5 PO tous les dix vivres reçus jusqu’à 10 PO. Le budget partagé initial est de 400 PO, sans recharge automatique. La marge réalisée utilise le coût historique du lot.
