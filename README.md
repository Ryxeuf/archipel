# Archipel

Prototype solo d’exploration maritime, de commerce et de gestion d’équipage. **Version v0.8**.

## Jouer hors ligne

Ouvrir [index.html](index.html) dans un navigateur récent. Ce fichier contient le jeu et ses sprites. Le navigateur stocke la partie localement et le menu **Transférer une sauvegarde** permet de l’exporter en JSON.

La version v0.7.2 est disponible dans [le tag Git v0.7.2](https://github.com/Ryxeuf/archipel/tree/v0.7.2). La v0.8 reprend une sauvegarde v0.7.2 accessible dans le même stockage, ou accepte son export JSON.

## Essayer la première expédition

1. Depuis Port-Libre, ouvrir **Missions** et accepter **Au-delà des eaux connues**.
2. Préparer les 20 bois. Boisvert produit du bois. Sur la partie de départ, la vente d’un lot de vivres peut aider à financer les achats au marché.
3. Depuis **Navire**, rejoindre la **Table des cartes**. Dans la carte globale, ouvrir **Préparer l’expédition**. Consulter les projections, puis ajouter une escale connue et la destination, dans l’ordre souhaité.
4. Prendre le départ. À chaque escale, ravitailler si nécessaire puis reprendre manuellement l’itinéraire.
5. Au comptoir de destination, ouvrir **Missions → Actives → Livrer la cargaison**. Utiliser **Retour à Port-Libre** pour rentrer, ou programmer un autre port connu.

## Modifier et vérifier le prototype

Modifier les sections historiques dans `index.html` et les nouveaux modules dans `src/`. Pour réintégrer les modules dans le fichier autonome, exécuter `python3 tools/embed.py`. Vérifier ensuite avec `python3 tools/embed.py --check`.

Les [règles du jeu](docs/GAME_RULES.md), l’[architecture](docs/ARCHITECTURE.md), la [feuille de route](docs/ROADMAP.md) et l’[état du projet](docs/PROJECT_STATUS.md) détaillent le fonctionnement de la v0.8. Voir [le rapport de tests](docs/TEST_REPORT.md) pour les prérequis, les commandes et les résultats.
