# Expérience M1 · 13 décembre 2026

Après la traversée solo v0.13.2, l'expérience suivante consiste à faire livrer deux capitaines dans un même port et à leur montrer l'effet de chaque livraison. Le client présente la liaison existante entre Port-Libre et Boisvert et les coordonnées du jeu solo. La carte et le mouvement de ce client couvrent une route fixe pour tester le partage du monde.

Le serveur Python standard et SQLite permettent un essai sur le réseau local sans installer de dépendances. Une variante exclusivement HTML avec stockage dans le navigateur ne répondrait pas à l’essai sur deux appareils. L'architecture de production et le choix de stack à long terme restent ouverts. La prochaine extension proposée est le pilotage partagé par cap manuel.

Les PNJ, les marchés autonomes et le grand large restent jouables dans le fichier solo complet. Leurs simulations locales ne participent pas aux transactions du serveur.

## Reprise du 13 décembre · navigation libre

Après accord de Rémy pour enchaîner, le chantier proposé est celui du cap tactile en réseau. Le périmètre de l’essai reste le secteur des deux ports. Le serveur fixe les positions et valide les accostages tandis que le joueur choisit sa destination en touchant la carte. Les raccourcis portuaires permettent de rejouer le premier contrat. Le modèle géographique étendu du solo reste un chantier ultérieur.

## Marché de Boisvert · 13 décembre

La demande de poursuite conduit au ticket MVP-07. Le premier achat utilise le même stock que le contrat, en lots de cinq pour réutiliser la convention du solo. Le tarif affiché engage le montant maximum que le joueur a accepté ; toute variation, même à la baisse, entraîne une nouvelle cotation. La revente au retour et les autres marchandises sont reportées pour isoler l’essai sur les achats concurrents.

## Revente v0.13.6-m1

À Port-Libre, revendre les lots achetés à Boisvert dans l’ordre d’achat. La première offre est de 45 PO pour cinq vivres. Elle baisse de 5 PO tous les dix vivres reçus jusqu’à 10 PO. Le budget partagé initial est de 400 PO, sans recharge automatique. La marge réalisée utilise le coût historique du lot.
