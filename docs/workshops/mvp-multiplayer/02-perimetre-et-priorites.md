# MVP multijoueur — Atelier 02 : Périmètre fonctionnel minimal

10 décembre 2026. Proposition à valider, non implémentée. Demande : cinq ateliers de recentrage, simplicité, plaisir, profondeur progressive, réutilisation de l'existant. [Cadrage](../../specs/MULTIPLAYER_MVP.md) · [Règles historiques](../../GAME_RULES.md).

## Principes et mécanismes
- MVP-W02-01 P0 avant alpha : monde partagé, autorité, comptes et identité, navigation, carte personnelle, stocks et transactions, sauvegarde/reconnexion, sécurité, administration minimale.
- MVP-W02-02 P1 indispensable au plaisir : recrutement et compétences historiques, cinq biens, trois coques, récolte, artisanat, épave et trésor, contrats simples, trafic PNJ, confrontation PNJ simple, échange direct.
- MVP-W02-03 P2 si utile après test : réputation locale, variété de missions, duels consentis, coopération contractuelle.
- MVP-W02-04 P3 report : simulation sociale, entreprises, démographie, justice, courrier, construction libre, flottes, colonisation, PvP libre.
- MVP-W02-05 Réutiliser v0.13.1 ; ne pas réimplémenter une capacité reçue.
- MVP-W02-06 Monde initial borné proposé 3 ports existants + îles et comptoirs déjà disponibles dans une zone limitée ; taille exacte après audit.
- MVP-W02-07 Géographie déterministe, cartographie individuelle ; découvertes ne déclenchent plus la création de trafic propre à chaque joueur : initialiser routes communes une fois.
- MVP-W02-08 Trésors et contrats distinguent contenu personnel explicitement financé et ressources communes uniques ; pas d'instance personnelle qui duplique un bien partagé.
- MVP-W02-09 Réapprovisionnement simplifié explicitement tracé, mêmes prix pour joueurs et PNJ.
- MVP-W02-10 Garder fallback graphique, finir seulement assets essentiels.

## Laboratoires reproductibles
L1 — priorité par valeur/dépendance/effort : indispensable si une boucle ou intégrité échoue sans fonctionnalité ; comparer société complète vs marchands simples.

L2 — stock 10, deux achats de 8 : si indivisibles, un seul achat ; si partiels explicites, 8 puis 2.

L3 — deux joueurs découvrent le même port : un port et une route réels, deux cartes personnelles.

L4 — même épave, réclamation simultanée d'un lot unique : une attribution ; contrat personnel distinct seulement si financé et identifié.

Les chiffres sont des hypothèses ou calculs pédagogiques, non mesures du jeu. Comparer sur copies isolées, mêmes graines et entrées, documenter état, commandes et résultats. Aucun test exécuté.

## Arbitrages recommandés
A : implémenter v0.14–20 avant réseau vs B : extraire socle (B) ; A : monde infini dès alpha vs B : zone bornée extensible (B) ; A : tous contenus partagés uniques vs B : biens partagés uniques et contrats personnels explicitement distincts (B).

## Recette
- Aucun doublon port/route/lot
- marché partagé
- contrats et gains uniques
- anciens parcours préservés
- fonctionnalités reportées non nécessaires pour jouer
- vérifier couverture avant déclarer livré.

## Statut et limites
Aucune validation individuelle, aucun changement de code, version ou sauvegarde. Les conceptions v0.14–20 sont conservées. Les paramètres nouveaux et choix de périmètre restent à confirmer.
