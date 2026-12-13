# Expérience M1 · 13 décembre 2026

Après la traversée solo v0.13.2, l'expérience suivante consiste à faire livrer deux capitaines dans un même port et à leur montrer l'effet de chaque livraison. Le client présente la liaison existante entre Port-Libre et Boisvert et les coordonnées du jeu solo. La carte et le mouvement de ce client couvrent une route fixe pour tester le partage du monde.

Le serveur Python standard et SQLite permettent un essai sur le réseau local sans installer de dépendances. Une variante exclusivement HTML avec stockage dans le navigateur ne répondrait pas à l’essai sur deux appareils. L'architecture de production et le choix de stack à long terme restent ouverts. La prochaine extension proposée est le pilotage partagé par cap manuel.

Les PNJ, les marchés autonomes et le grand large restent jouables dans le fichier solo complet. Leurs simulations locales ne participent pas aux transactions du serveur.
