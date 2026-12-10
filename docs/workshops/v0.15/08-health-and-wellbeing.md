# v0.15 — Atelier 08 : Santé, besoins et conditions de vie

**Archive reconstituée et enrichie**, pas transcription intégrale du chat. La liste numérotée du référentiel validé est reproduite telle qu'elle figure dans Git, sans reformulation. Les situations et laboratoires sont des reconstitutions ou exemples nouveaux, jamais présentés comme originaux vérifiés. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/HEALTH_AND_WELLBEING.md) · [Spécification](../../specs/V0.15.md).

## Intention et situation de jeu
Un équipage de quatre personnes navigue deux jours, l'un des marins est blessé et un autre accumule de la fatigue.

## Discussion, choix et conséquences
Besoins, fatigue physique/mentale, santé, blessures localisées, morale, émotions, stress et confort séparés. Nourriture, sommeil et soins réels, repos automatique, capacités temporaires distinctes de compétences. Incapacité temporaire pour tous en v0.15 ; mortalité définitive reportée.

## Laboratoire à reproduire
Propositions spec : 1 ration/j/personne, quatre marins deux jours =8 rations ; 100 sous-unités, rationnement 50/75/100/125 %. Fatigue travail +3/h×intensité, sommeil −(2+.03×confort)/h ; confort 50 -> −3,5/h, 8 h -> −28 (plancher zéro). Varier heures, confort et rationnement ; priorités 70/95 illustratives ; pas de cumul de malus duplicatif.

## Scénarios de recette
Pas de double consommation historique ; blessure peut bloquer tâche mais compétence conservée ; soins consomment moyens et temps ; couchettes partagées seulement quarts compatibles ; incapacité non mort ; sauvegarde convalescence et reprise.

## Référentiel validé intégral

# Santé et conditions de vie — atelier 8 de la v0.15

Statut : principes validés par Rémy ; modalités ci-dessous proposées pour réalisation. Voir [référentiel](NPC_AUTONOMY.md) et [spécification v0.15](../specs/V0.15.md). Aucune fonctionnalité n'est déclarée livrée ici.

## Principes validés (42)

- N8-01 Distinction entre besoins, fatigue, santé, émotions, moral et conditions de vie
- N8-02 Besoins physiologiques, sociaux et personnels variables selon les personnages
- N8-03 Satisfaction automatique des besoins courants sans microgestion obligatoire
- N8-04 Alimentation consommant des ressources réellement disponibles
- N8-05 Diversité et qualité alimentaire influençant à terme les conditions de vie
- N8-06 Eau potable distincte des vivres à terme, avec ravitaillement automatisable
- N8-07 Politiques de rationnement configurables avec conséquences réelles
- N8-08 Distinction entre besoin de sommeil, fatigue physique et fatigue mentale
- N8-09 Fatigue dépendant de l'intensité des activités et de l'environnement
- N8-10 Récupération dépendant du repos et de ses conditions
- N8-11 Fatigue affectant temporairement les capacités sans supprimer les compétences acquises
- N8-12 Possibilité de surmenage exceptionnel avec conséquences persistantes
- N8-13 Installations de vie et de repos ayant une utilité fonctionnelle
- N8-14 Capacité d'hébergement et confort constituant des contraintes distinctes
- N8-15 Partage des couchettes possible à des horaires compatibles
- N8-16 Services de confort et de repos à terre intégrés à l'économie réelle
- N8-17 Moral individuel distinct de la loyauté et de la personnalité
- N8-18 Émotions temporaires liées aux événements réellement vécus
- N8-19 Moral influencé par les besoins, les relations, les conditions et les accomplissements
- N8-20 Prévention du cumul artificiel des pénalités psychologiques et physiques
- N8-21 Distinction entre stress aigu et stress prolongé
- N8-22 Réactions psychologiques contextualisées plutôt que crises purement aléatoires
- N8-23 Liberté du joueur actif préservée malgré les états psychologiques simulés
- N8-24 Santé composée d'un état général, de blessures, de maladies et de capacités fonctionnelles
- N8-25 Blessures localisées ayant des conséquences adaptées aux parties du corps affectées
- N8-26 Risques de blessures liés également aux activités professionnelles et à l'environnement
- N8-27 Distinction entre compétences acquises et capacités physiques actuelles
- N8-28 Maladies structurées avec causes, symptômes, évolution et traitements
- N8-29 Propagation éventuelle des maladies contagieuses selon les contacts et déplacements réels
- N8-30 Soins nécessitant du temps, des capacités et des ressources réelles
- N8-31 Convalescence progressive et recherche autonome de conditions de récupération
- N8-32 Possibilité à terme de séquelles permanentes et de reconversion adaptée
- N8-33 Conservation de l'identité et de l'histoire des personnages décédés
- N8-34 Distinction entre compte joueur, personnage et organisation
- N8-35 Continuité possible du jeu après la disparition d'un personnage
- N8-36 Préservation automatique de la santé pendant la déconnexion dans les limites des moyens disponibles
- N8-37 Mode hivernage permettant une absence prolongée avec des conditions de vie adaptées
- N8-38 Éviter les conséquences irréversibles liées uniquement à la durée de déconnexion
- N8-39 Politiques de bien-être, repos et soins configurables et délégables
- N8-40 Interface synthétique expliquant les problèmes humains et les interventions nécessaires
- N8-41 Conditions de vie et santé influençant réellement l'économie et les décisions professionnelles
- N8-42 Introduction progressive des mécaniques de santé selon les dépendances de la roadmap

## Modalités fonctionnelles et vision

Arbitrage explicite : incapacité temporaire en v0.15, mortalité définitive à arbitrer ultérieurement. Aucun décès nouveau, séquelle permanente ou héritage dans cette version.

Besoins séparés de fatigue, moral, émotion, stress et état médical. Vivres génériques et hydratation incluse ; consommation unique par personne, y compris à terre via le compte/stock responsable de l'entretien, jamais simultanément ménage et navire. Préserver référence 1 vivre/personne/jour ; rationnement éventuel par compteur entier de sous-unités de ration sans fractionner silencieusement les biens du marché. Déficit alimentaire réel, pas de repas gratuit. Repos réserve couchette ou emplacement admissible, confort et capacité distincts ; activité et sommeil incompatibles. Fatigue générale et dette de sommeil initiales ; distinction physique/mentale cible. Effets bornés sur capacité opérationnelle, maîtrise intacte ; éviter cumul avec ancien malus faim en définissant une seule composition. Surmenage autorisé seulement si faisable, refus et récupération possibles. Moral = fond + facteurs datés bornés, émotions transitoires, stress aigu/prolongé ; pas de crise aléatoire ni prise de contrôle du joueur actif.

Blessure simple : zone (tête/torse/bras/jambes), gravité, cause, état, capacités affectées, traitement et récupération. Introduction par événements contrôlés et accidents justifiés, pas de refonte combat. Soins élémentaires mobilisent temps et moyens existants (service payé ou repos/assistance), aucune nouvelle marchandise obligatoire ; ne pas inventer de médicaments dans le catalogue v0.14. Convalescence si blessure stabilisée, adaptation des tâches, incapacité temporaire et succession opérationnelle. Politique de repos/soins/ravitaillement dans mandat, alertes significatives. Hivernage complet, eau séparée, nutrition, hygiène, anatomie/soins avancés, contagion, mortalité et succession reportés ; absence simulée seulement, sans garantie de sécurité ni perte irréversible liée à la seule déconnexion.


## Limites
Aucun test exécuté ; les paramètres proposés restent à calibrer. La présentation de chat intégrale n'a pas été retrouvée. Les règles et arbitrages du référentiel/spec priment.
