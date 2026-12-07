# État du projet — v0.8

La version jouable couvre l’acceptation d’une mission maritime à Port-Libre, l’acquisition des marchandises, la préparation à la Table des cartes, la navigation avec escales, la livraison et le retour. Le prototype fonctionne hors ligne avec le même pont, les mêmes services portuaires et le mode laboratoire.

## Limites de cette itération

- Le catalogue contient un contrat longue distance et le journal sait représenter plusieurs missions actives. Les missions d’exploration, d’escorte et les autres types restent dans la feuille de route.
- Les itinéraires sont des lignes droites entre lieux connus. Les besoins de marché des comptoirs restent simples et le trafic marchand autonome dessert les trois ports du pacte.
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
