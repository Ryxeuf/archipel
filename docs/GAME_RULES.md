# Règles du jeu et équilibre

| Paramètre | Valeur |
| --- | --- |
| Vitesse de base de L’Éclaireur | 24 unités par seconde réelle |
| Heure de jeu | 4 secondes réelles, soit 96 secondes pour une journée |
| Consommation | 1 vivre par personne et par jour, capitaine compris |
| Solde | 3 PO par marin et par jour travaillé, avec compteurs individuels |
| Faim | Vitesse divisée par deux lorsque les vivres sont à zéro |
| Coque | Facteur de vitesse égal à 0,55 + 0,45 × intégrité / 100 |
| Voiles | +20 % par niveau |
| Navigateur | +0,25 % par point de la meilleure compétence de navigation active |
| Pêche | Une prise après 18 − 0,12 × compétence heures actives en mer, avec place à bord |
| Entretien autonome | Intervention après 4 heures de travail sous le seuil de coque, si bois disponible |
| Traversée de référence | 3 000 à 3 550 unités entre Port-Libre et le comptoir |
| Contrat de référence | 20 bois livrés, 240 PO, sans échéance |

Les vitesses, la cadence et la consommation de la v0.7.2 sont conservées. À pleine vitesse, 240 unités, soit la largeur d’un secteur, prennent environ 10 secondes ou 2,5 heures de jeu. Une traversée de quelques secteurs dépense donc peu de vivres. Le contrat se situe à la distance d’une expédition, à environ 31–37 heures de jeu à l’aller sur un navire intact sans bonus. Un aller-retour représente environ 2,6–3,1 jours de jeu. Pour un capitaine et deux marins sans pêche, cela représente environ 7–9 vivres, avant incident et selon les compteurs. Le débit réel en cas de dégâts, de faim, de travail ou de solde impayée se calcule dans le simulateur.

La mission est rentable surtout si le bois provient d’un producteur comme Boisvert ou de la récolte. Un achat intégral à Port-Libre peut coûter davantage que la récompense. Les provisions suffisent généralement au premier aller-retour en équipage réduit si elles ont été préservées. Un navire endommagé, un équipage plus nombreux ou un départ avec peu de vivres rendent la pêche et les escales plus utiles. Une éventuelle accélération de la cadence reste configurable via `CONFIG.tickMs`. Elle affecterait simultanément les salaires, la faim, les tâches et le marché et mérite une itération d’équilibrage dédiée.

L’escale à terre dans un port suspend les rations, les soldes et les tâches automatiques du navire. Le temps, le réapprovisionnement des marchés et les marchands continuent. L’exploration d’une île sauvage et la présence à bord, y compris au quai, conservent le rythme ordinaire.

Le simulateur de préparation recopie l’état du navire et appelle les fonctions de navigabilité et de consommation utilisées par la partie. Il suppose des étapes en ligne droite, aucun temps passé aux escales et un intervalle horaire complet avant le premier prélèvement. Les estimations ignorent les transactions, affectations et réparations manuelles futures. La production de pêche affichée couvre les prochaines 24 heures à la mer. L’autonomie indique le premier épuisement des réserves dans un calcul limité à 365 jours.

## Marchés régionaux en v0.9

Chaque comptoir garde sa marchandise de spécialité. Son profil dépend de la graine et de l’identifiant du port. Toutes les 8 heures de jeu, sa production ajoute 8 à 12 unités jusqu’à une cible de 106 à 130. Les autres marchandises sont consommées à raison de 2 à 4 unités par intervalle, ou 4 à 6 pour les vivres. Le comptoir retrouve progressivement un petit niveau de subsistance lorsqu’il passe sous son plancher local. Les prix continuent à dépendre du stock effectif.

Découvrir un comptoir ouvre jusqu’à deux liaisons complémentaires à une distance de 220 à 950 unités. Chaque liaison possède un navire avec 360 PO de fonds, une cale de 12 unités et une vitesse de 13 unités par seconde. Le marchand charge quand le prix de vente prévu dépasse son coût d’achat et tient compte des cargaisons déjà en route vers le même marché. La vente se fait au prix en vigueur à l’arrivée. Les prix du joueur et ceux des marchands utilisent les mêmes fonctions.

Le carnet enregistre les prix d’achat et de vente ainsi que le stock lors d’une consultation du marché. Les comparaisons portent sur ces relevés, par unité et avant les coûts du trajet. Un comptoir connu garde ses derniers relevés jusqu’à la consultation suivante.

## Capacités de navigation en v0.9.1

| Capacité | Navigation requise | Conditions |
| --- | ---: | --- |
| Consulter la carte globale | 0 | Être à la Table des cartes sur le pont |
| Tracer un cap manuel | 0 | Être à bord et choisir un point à 240 unités ou moins |
| Mettre le cap sur Port-Libre | 0 | Être à bord |
| Mettre automatiquement le cap sur un autre lieu | 20 | Être à bord. Le lieu doit être découvert ou désigné par une mission active |
| Ajouter, retirer ou réordonner les escales | 40 | Être à la Table des cartes équipée |
| Consulter les prévisions avancées | 60 | Être à la Table des cartes équipée |

Les seuils sont réglables dans `CAPABILITY_RULES`. Le capitaine est prioritaire s’il remplit les conditions. La délégation sélectionne un seul marin disponible, affecté à Navigation et sans solde impayée. Le meilleur niveau admissible départage les marins. Deux compétences insuffisantes ne s’additionnent pas. Une prévision ou une modification d’escale est ponctuelle et peut être faite pendant une veille de navigation. Un marin occupé à une tâche incompatible ne peut pas prendre cette action.

Le cap déjà engagé continue après une perte de qualification. Le prochain cap automatique est contrôlé au départ suivant. Le départ vers Port-Libre reste possible en mer et l’itinéraire enregistré reste consultable. Une nouvelle partie commence avec un capitaine à 15 en Navigation et à 0 dans les autres compétences. Une sauvegarde ancienne sans valeur de Navigation reçoit 60 pour conserver l’accès aux outils déjà utilisés. Les niveaux enregistrés sont conservés dans l’intervalle de 0 à 100.

L’aperçu ordinaire utilise la distance et la vitesse actuelle. L’estimation avancée détaille aussi les ressources et les soldes sur le trajet simulé. La pêche, l’entretien, la consommation, les salaires, les améliorations et les bonus de vitesse conservent leurs règles. La taverne de Port-Libre propose un marin capable d’exercer toutes les capacités de navigation actuelles s’il est recruté et affecté au poste.
