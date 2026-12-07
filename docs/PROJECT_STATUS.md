# État du projet — v0.9

Les comptoirs ont des profils de production et de besoins déterministes. Les liaisons régionales se déploient à mesure que le joueur découvre les comptoirs. Leurs marchands prélèvent les marchandises au départ et les ajoutent à l’inventaire réel du port à l’arrivée. Le carnet des marchés mémorise les cotations constatées par le capitaine.

## Limites de la v0.9

- Le réseau régional est local aux comptoirs découverts. Les ports non sondés peuvent recevoir des navires sur les liaisons déjà ouvertes et leurs noms restent à découvrir.
- Les prix relevés sont des instantanés. Les stocks et les prix courants se consultent sur place.
- Les liaisons relient des paires de marchés et suivent une route directe. Les aventures, les épaves, la météo et les rencontres relèvent de la v0.10.
- Les mesures mobiles utilisent une émulation Chromium. Voir [le rapport de tests v0.9](TEST_REPORT_V0.9.md).

## Référence v0.8

La version jouable couvre l’acceptation d’une mission maritime à Port-Libre, l’acquisition des marchandises, la préparation à la Table des cartes, la navigation avec escales, la livraison et le retour. Le prototype fonctionne hors ligne avec le même pont, les mêmes services portuaires et le mode laboratoire.

## Limites de cette itération

- Le catalogue contient un contrat longue distance et le journal sait représenter plusieurs missions actives. Les missions d’exploration, d’escorte et les autres types restent dans la feuille de route.
- Dans la référence v0.8, les itinéraires sont des lignes droites entre lieux connus, avec des besoins simples et un trafic autonome autour des trois ports du pacte.
- Le calcul de préparation dépend des hypothèses affichées, notamment la phase de la prochaine heure de jeu et les opérations aux escales. Un séjour réel à quai modifie les stocks, le temps et l’économie.
- Les données sont locales au navigateur. Les vérifications mobiles utilisent les dimensions et interactions émulées par Chromium.
- Les premiers niveaux disposent d’assez de vivres pour une expédition en équipage réduit. L’équilibrage accéléré documente les écarts entre configurations dans le [rapport des tests](TEST_REPORT.md).

## Corrections pendant la vérification

- Un comptoir encore inconnu sort du cap et des étapes préparées après l’abandon de la dernière mission qui le désignait.
- La préparation ouverte depuis une mission reprend son comptoir. Les états d’escale et d’arrivée restent lisibles et le focus suit l’étape réordonnée au clavier.
- La prévision d’entretien signale si les réparations peuvent consommer le bois qui manque ensuite à la livraison.

## Références

- [Fichier jouable](../index.html)
- [Feuille de route](ROADMAP.md)
- [Règles et paramètres](GAME_RULES.md)
- [Rapport des tests](TEST_REPORT.md)
