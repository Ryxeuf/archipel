# Archipel · La traversée de Boisvert (M1)

## Jouer à deux sur le même Wi-Fi

1. Extraire entièrement le ZIP, ou ouvrir le dépôt Archipel. Depuis le répertoire contenant `index.html`, lancer `python3 multiplayer/server.py --host 0.0.0.0 --port 8080` sur le PC (Python 3.9 ou ultérieur).
2. Sur le PC, ouvrir `http://localhost:8080`. Sur le téléphone connecté au même réseau, ouvrir `http://ADRESSE-LAN-DU-PC:8080` en remplaçant le nom par l’adresse locale du PC. Sous Linux, `hostname -I` affiche les adresses. Laisser le serveur lancé pendant la partie.
3. Dans chaque navigateur, rejoindre la traversée, accepter le contrat et appareiller pour Boisvert. En ligne directe, la traversée dure environ 9 secondes. Au quai, livrer les 5 vivres. Après les deux livraisons, l’entrepôt passe de 30 à 40 et chaque capitaine gagne 50 PO.
4. Recharger la même adresse avec le même navigateur pour reprendre. Le serveur conserve la partie dans `~/archipel-m1.sqlite3`. Utiliser `--db CHEMIN` pour choisir un autre monde. Ctrl+C arrête le serveur.

**Essayer le marché.** Après les deux livraisons dans un monde neuf, Boisvert affiche 40 vivres. Sur le premier appareil, toucher **Acheter le lot**. Les deux appareils affichent ensuite 35 vivres. L’acheteur a payé 30 PO, sa cale contient 18 vivres et son reçu reste consultable après reconnexion. La cale accueille 65 vivres. Si le prix change entre l’affichage et l’achat, le joueur peut consulter le nouveau tarif avant de renouveler son ordre.

Pour piloter au doigt, toucher un point de mer puis un autre pendant la traversée. Le trait doré indique la destination. **Stopper en mer** immobilise le navire à sa position courante. Toucher le dessin ou le nom du port permet de rejoindre son quai. Les deux capitaines peuvent suivre des caps différents. Un ordre en cours se poursuit pendant une déconnexion.

**Mise à jour de la première version M1.** Arrêter l’ancien serveur et relancer la même commande depuis le nouveau dossier, avec le même fichier SQLite. La mise à jour conserve les capitaines, les livraisons et les trajets engagés.

La première page ouvre la carte partagée, avec la route Port-Libre–Boisvert et les navires à portée. Le lien « Ouvrir le jeu solo » donne accès au prototype complet. Pour jouer hors ligne, ouvrir directement `index.html`. Le jeu solo et le monde partagé ont chacun leur sauvegarde.

Cette tranche de jeu est prévue pour un essai sur réseau local de confiance. L'identité invitée repose sur le cookie de chaque navigateur. Deux onglets d’un même profil retrouvent le même capitaine. Une deuxième fenêtre privée permet de créer un second capitaine sur un seul appareil. Chaque nouveau capitaine dispose d'un contrat unique. Les autres capitaines voient le stock actualisé en moins d'une seconde en conditions locales usuelles. La cargaison et la prime sont vérifiées côté serveur.

## Revente v0.13.6-m1

À Port-Libre, revendre les lots achetés à Boisvert dans l’ordre d’achat. La première offre est de 45 PO pour cinq vivres. Elle baisse de 5 PO tous les dix vivres reçus jusqu’à 10 PO. Le budget partagé initial est de 400 PO, sans recharge automatique. La marge réalisée utilise le coût historique du lot.

## M2 local
Après le contrat initial, la guilde de Port-Libre confie cinq vivres scellés pour Boisvert. La prime de 20 PO est réservée au départ. Les achats au marché alimentent la bourse initiale de 500 PO. À Port-Libre, recruter un navigateur permet de relever le banc du Nord. Le gréement amélioré accélère toutes les traversées. Au quai, un capitaine peut proposer une copie de son relevé aux autres pour 10 PO. Le vendeur conserve son original. La radio est commune au monde local.

## La Mouette, marchand autonome
Le navire orange débute à Boisvert avec 120 PO. Après 12 secondes, il examine le marché et part avec cinq vivres si la marge prévue est positive et la reprise finançable. À quai, le registre indique le dernier achat ou la dernière vente du marchand dans ce port. Si le commerce se bloque, livrer du fret peut faire baisser le prix à Boisvert. Le budget de reprise de Port-Libre reste limité. Le serveur fait avancer le marchand même sans navigateur connecté. Après arrêt, il termine le trajet engagé sans simuler de nouveaux voyages pendant la coupure.

### Recette locale réalisée
Deux sessions HTTP avec cookies distincts. Migration depuis v0.13.6 pendant une traversée sous contrat, livraison et rejet du second paiement. Dernier lot acheté par un joueur : le marchand attend. Avec 40 vivres disponibles : achat pour 30 PO, stock 35, état du marchand conservé au redémarrage en mer, vente unique pour 45 PO, stock de reprise 5. Contrôle du registre aux deux quais et de la visibilité. Les échéances ont été avancées sur une base temporaire pour les tests. La boucle serveur a également été vérifiée sans client connecté. Rendu sur appareil physique non testé.

## Échanges au quai
Deux capitaines doivent être dans le même port. Achète un lot à Boisvert, ouvre Échanges au quai et fixe son prix total (1 à 999 PO). Un autre capitaine peut acheter le lot s’il a les fonds et la place en cale. Le paiement et les cinq vivres changent de main ensemble. Le prix payé devient son coût de revient. Une offre par vendeur ; retrait libre ou automatique au départ, à la livraison du contrat initial ou à la revente au port.
