# v0.19 — Atelier 12 : Autonomie, comparaison et laboratoire

10 décembre 2026. Nouvelle présentation, rédigée sous validation globale de Rémy (« enchaine sur la suite et valide les propositions selon tes recommendations »). Les choix ci-dessous sont délégués, non validés individuellement ; exemples pédagogiques non exécutés. [Programme initial](../../specs/V0.19_DESIGN_PLAN.md).

## Situation et intention
Un armateur PNJ évalue une transformation, tandis qu'une campagne compare plusieurs configurations sur les mêmes routes et conditions.

## Mécanismes et conséquences
Moteur v0.15 compare plans connus selon objectifs, coûts, délais, équipage, charge, risques, contrats et budget ; pas d'optimisation omnisciente ni modèle dominant imposé. Mandats bornés, actes structurels irréversibles confirmés selon protections, absence et travaux persistants. LAB inspecte coque/modules/masse/volume/équilibre/chemins/stations/contrats/qualité/étapes/état, projection joueur séparée ; éditeur expérimental sur fork, validation de plan sans mutation, audit admin. Campagnes headless mêmes seeds, routes, charges et météo, comparer compromis et coûts, pas objectif de victoire. Réception avec v0.14–18, migration et performances.

## Laboratoires à reproduire
A — matrice 12 profils×3 graines×4 durées (1/30/90/365j)=144 exécutions, 17496 jours ; 1825 exploratoire.

B — comparer coque A/B à charge égale, puis selon capacité réelle ; enregistrer trajet, consommation, coût, fatigue, disponibilité, rentabilité.

C — sauvegarder pendant montage, replay continu/segmenté/reprise ; hash métier identique.

D — fork modifie module, original intact.

## Arbitrage et alternatives
Mêmes règles PNJ/joueur, décisions contextuelles, laboratoire transversal dès premier lot, paramètres versionnés. Pas de LLM obligatoire, serveur ni flottes avancées ; seuils fondés sur mesures.

## Principes retenus (V19-12)
- V19-12-01 Moteur v0.15 compare plans connus selon objectifs, coûts, délais, équipage, charge, risques, contrats et budget ; pas d'optimisation omnisciente ni modèle dominant imposé.
- V19-12-02 Mandats bornés, actes structurels irréversibles confirmés selon protections, absence et travaux persistants.
- V19-12-03 LAB inspecte coque/modules/masse/volume/équilibre/chemins/stations/contrats/qualité/étapes/état, projection joueur séparée ; éditeur expérimental sur fork, validation de plan sans mutation, audit admin.
- V19-12-04 Campagnes headless mêmes seeds, routes, charges et météo, comparer compromis et coûts, pas objectif de victoire.
- V19-12-05 Réception avec v0.14–18, migration et performances.

## Scénarios de recette
- Aucune mutation en lecture
- fork préservé
- replay
- conservation biens/occupants
- migration
- mobile/offline
- aucun modèle dominant évident dans scénarios représentatifs, sans imposer égalité artificielle.

## Limites
Aucun test de jeu exécuté ; les nombres sont des fixtures, non des barèmes définitifs. Préserver invariants, déterminisme, sauvegarde, parité joueur/PNJ, protections Port-Libre et absence de mortalité définitive. Voir [spécification](../../specs/V0.19.md).
