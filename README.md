# Archipel

Prototype solo d’exploration maritime, de commerce et de gestion d’équipage. **Version v0.9**.

## Jouer hors ligne

Ouvrir [index.html](index.html) dans un navigateur récent. Ce fichier contient le jeu et ses sprites. Le navigateur stocke la partie localement et le menu **Transférer une sauvegarde** permet de l’exporter en JSON.

Les prototypes antérieurs sont disponibles aux tags [v0.8](https://github.com/Ryxeuf/archipel/tree/v0.8) et [v0.7.2](https://github.com/Ryxeuf/archipel/tree/v0.7.2). La v0.9 reprend une sauvegarde antérieure accessible dans le même stockage, ou son export JSON.

## Essayer la première expédition

1. Depuis Port-Libre, ouvrir **Missions** et accepter **Au-delà des eaux connues**.
2. Préparer les 20 bois. Boisvert produit du bois. Sur la partie de départ, la vente d’un lot de vivres peut aider à financer les achats au marché.
3. Depuis **Navire**, rejoindre la **Table des cartes**. Dans la carte globale, ouvrir **Préparer l’expédition**. Consulter les projections, puis ajouter une escale connue et la destination, dans l’ordre souhaité.
4. Prendre le départ. À chaque escale, ravitailler si nécessaire puis reprendre manuellement l’itinéraire.
5. Au comptoir de destination, ouvrir **Missions → Actives → Livrer la cargaison**. Utiliser **Retour à Port-Libre** pour rentrer, ou programmer un autre port connu.

## Observer le commerce régional

1. Rejoindre un comptoir et ouvrir **Marché → Production, besoins et arrivages**. Le marché distingue sa production, les marchandises en demande et les navires chargés en approche.
2. Ouvrir un autre marché, puis le **Carnet des marchés** depuis **Ports** ou **Marché**. Choisir le bois, les vivres ou le fer pour comparer les derniers prix relevés et leur date.
3. Revenir au comptoir pour actualiser les prix. Les marchands régionaux achètent sur leurs propres fonds et leur cargaison rejoint le stock du port à l’arrivée.

## Modifier et vérifier le prototype

Modifier les sections historiques dans `index.html` et les nouveaux modules dans `src/`. Pour réintégrer les modules dans le fichier autonome, exécuter `python3 tools/embed.py`. Vérifier ensuite avec `python3 tools/embed.py --check`.

Les [règles du jeu](docs/GAME_RULES.md), l’[architecture](docs/ARCHITECTURE.md), la [feuille de route](docs/ROADMAP.md) et l’[état du projet](docs/PROJECT_STATUS.md) détaillent le fonctionnement de la v0.8. Voir [le rapport de tests v0.9](docs/TEST_REPORT_V0.9.md) pour les vérifications économiques et [le rapport v0.8](docs/TEST_REPORT.md) pour les contrôles du parcours d’expédition.
