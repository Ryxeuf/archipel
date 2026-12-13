# Archipel · La traversée de Boisvert (M1)

## Jouer à deux sur le même Wi-Fi

1. Extraire entièrement le ZIP, ou ouvrir le dépôt Archipel. Depuis le répertoire contenant `index.html`, lancer `python3 multiplayer/server.py --host 0.0.0.0 --port 8080` sur le PC (Python 3.9 ou ultérieur).
2. Sur le PC, ouvrir `http://localhost:8080`. Sur le téléphone connecté au même réseau, ouvrir `http://ADRESSE-LAN-DU-PC:8080` en remplaçant le nom par l’adresse locale du PC. Sous Linux, `hostname -I` affiche les adresses. Laisser le serveur lancé pendant la partie.
3. Dans chaque navigateur, rejoindre la traversée, accepter le contrat et appareiller pour Boisvert. La traversée dure environ 9 secondes. Au quai, livrer les 5 vivres. Après les deux livraisons, l’entrepôt passe de 30 à 40 et chaque capitaine gagne 50 PO.
4. Recharger la même adresse avec le même navigateur pour reprendre. Le serveur conserve la partie dans `~/archipel-m1.sqlite3`. Utiliser `--db CHEMIN` pour choisir un autre monde. Ctrl+C arrête le serveur.

La première page ouvre la carte partagée, avec la route Port-Libre–Boisvert et les navires à portée. Le lien « Ouvrir le jeu solo » donne accès au prototype complet. Pour jouer hors ligne, ouvrir directement `index.html`. Le jeu solo et le monde partagé ont chacun leur sauvegarde.

Cette tranche de jeu est prévue pour un essai sur réseau local de confiance. L'identité invitée repose sur le cookie de chaque navigateur. Deux onglets d’un même profil retrouvent le même capitaine. Une deuxième fenêtre privée permet de créer un second capitaine sur un seul appareil. Chaque nouveau capitaine dispose d'un contrat unique. Les autres capitaines voient le stock actualisé en moins d'une seconde en conditions locales usuelles. La cargaison et la prime sont vérifiées côté serveur.
