# Temps, simulation et déconnexion
Atelier 6 — cible validée ; périmètre immédiat : [v0.14](../specs/V0.14.md).

## Décisions (27)
- T01 Monde permanent indépendant des connexions.
- T02 Horloge commune.
- T03 Aucun point d'action.
- T04 Durée selon temps et ressources.
- T05 Interactions immédiates distinctes des activités longues.
- T06 Jeu actif et passif complémentaires.
- T07 Ordres persistants, conditionnels, modifiables.
- T08 Automatisation selon compétences et délégation.
- T09 Répétition conditionnelle des routes/activités.
- T10 Personnages et actifs maintenus dans le monde après déconnexion.
- T11 Autonomie encadrée des absents.
- T12 Consignes de sécurité et dépenses configurables.
- T13 Pas de disparition ou immunité instantanée à la déconnexion.
- T14 Attaques hors connexion possibles selon contexte.
- T15 Protection contextuelle des ports et lieux sûrs.
- T16 Garde-fous contre attaques répétitives et harcèlement.
- T17 Comportement de sauvegarde automatique en cas de danger.
- T18 Hivernage pour absences prolongées.
- T19 Besoins courants automatisables.
- T20 Simulation à plusieurs niveaux de détail.
- T21 Activation selon activité réelle, pas seulement présence de joueurs.
- T22 Matérialisation déterministe et unique des régions lointaines.
- T23 Traitement chronologique et unique des événements.
- T24 Rattrapage temporel simulé en HTML.
- T25 Revenus passifs uniquement issus d'activités réelles.
- T26 Journal des événements pendant l'absence.
- T27 Notifications importantes facultatives.

Hypothèse explicitement validée comme expérimentale : 4 heures réelles = 1 journée de jeu (×6), non figée. L'actuel mode rapide (96 secondes/jour) reste utile aux tests et ne constitue pas la cadence serveur.

## Règles de réalisation proposées
Temps logique monotone en heures/minutes de jeu, indépendamment du rendu. Chaque activité possède début, durée, progression, échéance, conditions, ressources réservées et état. Ordre : exécutant, objectif, limites de prix/dépenses/risques, priorité, conditions de départ et d'arrêt, comportement de secours. Exécution seulement si capacité et disponibilité ; modification ne réécrit pas le passé. Répétition conditionnelle, éventuellement limite de cycles choisie. Aucun bonus pour simple durée d'absence.

Événements ordonnés par date, phase et identifiant déterministe ; chaque événement appliqué une fois, état et marqueur de traitement sauvegardés ensemble. Tirages reproductibles, indépendants du nombre de frames. L'avance contrôlée et l'exécution continue doivent être équivalentes à commandes identiques. Le HTML fermé n'exécute rien : la reprise simulée utilise un intervalle choisi et documenté ; pas d'horloge client fiable pour le futur réseau. La v0.14 ne change pas par défaut les déplacements temps réel ni la cadence des activités existantes ; mesurer et recalibrer avant le passage au rythme cible.

Niveaux : scène détaillée, secteurs actifs (navires), région économique (stocks/flux), monde lointain agrégé. Une entreprise, un ordre, une route ou un événement actif maintient le niveau nécessaire sans joueur. Géographie déterminable avant matérialisation ; état réel distinct de connaissance ; initialisation et historique agrégé uniques et enregistrés. Aucun changement de niveau ne doit dupliquer fonds, marchandises ou personnages.

Hors connexion cible : poursuite des ordres et besoins, délégation autorisée, arrêt sûr si possible, décisions irréversibles interdites sans mandat. Risques contextuels liés au lieu et activité, pas au statut connecté public. Combat engagé ne disparaît pas ; fuite et défense selon consignes, garde-fous PvP à spécifier avant réseau. Hivernage = remisage, hébergement, gestion ou suspension des établissements, contrats et dettes maintenus, frais raisonnables et risque résiduel. Journal synthétique, notifications facultatives.

v0.14 : horloge configurable, cycles, rattrapage explicite en laboratoire, ordres simples persistants, événements et journal, région bornée. Délégation avancée et absence autonome v0.15+, combat v0.16, hivernage et simulation multi-échelle complète ultérieurs, autorité temporelle et monde permanent réels côté serveur.
