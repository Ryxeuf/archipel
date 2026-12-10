# v0.15 — Atelier 04 : Mémoire, perception et connaissances

**Archive reconstituée et enrichie**, pas transcription intégrale du chat. La liste numérotée du référentiel validé est reproduite telle qu'elle figure dans Git, sans reformulation. Les situations et laboratoires sont des reconstitutions ou exemples nouveaux, jamais présentés comme originaux vérifiés. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/MEMORY_AND_KNOWLEDGE.md) · [Spécification](../../specs/V0.15.md).

## Intention et situation de jeu
Un marchand a relevé le fer à 10 PO il y a quatre jours, reçoit une rumeur à 18 PO et observe une nouvelle offre à 14.

## Discussion, choix et conséquences
Vérité/observation/croyance distinctes, provenance, source, précision, confiance, date ; mémoire individuelle et collective explicitement partagée, cartes et documents, rumeurs, mensonge et oubli sans suppression de l'histoire. Une copie n'est pas une nouvelle source indépendante.

## Laboratoire à reproduire
Avec demi-vie prix 4j proposée, poids fraîcheur 2^(−âge/4) : prix observé il y a 4j, poids .5 ; une observation récente .1j ~.983. Comparer confiance×fraîcheur×précision, sans effacer contradictions. Varier âge, confiance, précision, origine commune. Afficher observation, rumeur, réalité laboratoire et vue joueur. Géographie stable non périmée par défaut.

## Scénarios de recette
Deux copies même racine ne corroborent pas ; correction doit parvenir ; perte de document ne supprime pas souvenir ; partage ne révèle pas toute mémoire ; aucune carte inconnue visible ; rétention garde événements significatifs.

## Référentiel validé intégral

# Mémoire et connaissances — atelier 4 de la v0.15

Statut : principes validés par Rémy ; modalités ci-dessous proposées pour réalisation. Voir [référentiel](NPC_AUTONOMY.md) et [spécification v0.15](../specs/V0.15.md). Aucune fonctionnalité n'est déclarée livrée ici.

## Principes validés (34)

- N4-01 Séparation entre réalité du monde, perception et croyances individuelles
- N4-02 Connaissances propres à chaque personnage joueur ou PNJ
- N4-03 Distinction entre mémoires géographique, économique, sociale, épisodique, professionnelle et personnelle
- N4-04 Informations structurées avec provenance, précision et dates d'observation et d'acquisition
- N4-05 Acquisition des connaissances par observation, expérience, enseignement, documents et interactions
- N4-06 Cartographie individuelle avec niveaux de connaissance non strictement linéaires
- N4-07 Distinction entre documents physiques et connaissances mémorisées
- N4-08 Possibilité de copier et transmettre une information sans perdre l'original
- N4-09 Compétences influençant la qualité des observations et leur interprétation
- N4-10 Distinction entre exactitude réelle, précision, confiance, fiabilité et actualité
- N4-11 Obsolescence variable selon la nature des informations
- N4-12 Conservation possible des connaissances anciennes sans les considérer comme actuelles
- N4-13 Gestion des témoignages contradictoires
- N4-14 Absence de double comptage des confirmations provenant d'une même source
- N4-15 Circulation des informations selon des canaux et délais réels
- N4-16 Lieux et établissements servant de centres d'information
- N4-17 Rumeurs fondées sur des événements, interprétations ou déclarations de personnages
- N4-18 Possibilité de déformation progressive des informations transmises
- N4-19 Commerce de cartes et de renseignements
- N4-20 Valeur des informations dépendant de leur rareté, utilité, actualité et crédibilité
- N4-21 Confidentialité et partage sélectif des connaissances
- N4-22 Possibilité de mensonge et de désinformation avec conséquences sociales
- N4-23 Souvenirs personnels issus des événements réellement vécus
- N4-24 Importance subjective des souvenirs selon le personnage
- N4-25 Consolidation et oubli sélectifs des informations secondaires
- N4-26 Préservation des compétences, propriétés et engagements indépendamment de la mémoire personnelle
- N4-27 Recherche autonome des informations nécessaires à un objectif
- N4-28 Connaissances collectives issues d'un partage explicite
- N4-29 Conservation des connaissances privées après le départ d'un équipage
- N4-30 Carnet du joueur limité aux informations réellement acquises
- N4-31 Distinction entre chronologie réelle, archives publiques et récits personnels
- N4-32 Optimisation de la mémoire sans perte d'identité ni de connaissances essentielles
- N4-33 Fonctionnement complet sans dépendance obligatoire à un LLM
- N4-34 Accès des éventuels LLM limité aux connaissances autorisées du personnage

## Modalités fonctionnelles et vision

Observation immuable : id, sujet (référence connue ou indication approximative), type, contenu, précision, source initiale, origine de preuve, temps d'observation, visibilité. Croyance individuelle : référence, date d'acquisition, informateur, confiance, actualité estimée, contradiction. Ne pas exposer l'exactitude réelle hors laboratoire. Une copie conserve la provenance, la date d'observation et les limites ; plusieurs relais d'une même preuve ne comptent pas plusieurs fois. Contradictions conservées, arbitrage selon fiabilité, précision, ancienneté et indépendance ; possibilité de rechercher confirmation. Géographie : inconnu/soupçonné/signalé/observé/cartographié/prospecté sont attributs distincts, pas une échelle linéaire. Les prix sont datés, pas synchronisés automatiquement. Partage explicite local ou transporté par un acteur, réception seulement après arrivée/interaction ; accès public signifie consultable, pas acquis universellement. Documents et mémoire distincts ; copie immatérielle autorisée, copie physique ultérieure avec coûts. Connaissances collectives par partage, départ conserve les privés et ne retire pas les copies effectivement partagées.

Mémoire épisodique référence événements vécus et importance subjective ; agrégation des répétitions, conservation des événements essentiels et preuves d'engagement. Oubli ne modifie ni registre économique, compétence, identité ni propriété. Premier carnet : lieux, prix, personnes, souvenirs, sources/dates et confiance qualitative. LLM éventuel reçoit uniquement projection autorisée ; pas de création de faits. Cartes physiques, commerce de renseignements, rumeurs déformées à grande échelle, tromperie intentionnelle, archives publiques et réseaux avancés v0.17–0.18+.


## Limites
Aucun test exécuté ; les paramètres proposés restent à calibrer. La présentation de chat intégrale n'a pas été retrouvée. Les règles et arbitrages du référentiel/spec priment.
