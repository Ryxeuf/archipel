# v0.16 — Atelier 01 : Rencontres maritimes et piraterie

**Archive reconstituée et enrichie**, pas transcription intégrale. Le référentiel Git est reproduit exactement ; il s'agit lui-même d'une synthèse thématique, non de la liste complète d'origine. Les laboratoires et situations sont reconstitués ou nouveaux. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/MARITIME_ENCOUNTERS.md) · [Spécification](../../specs/V0.16.md) · [Plan de recette](../../specs/V0.16_TEST_PLAN.md).

## Intention et situation
Deux navires convergent dans une zone où chacun dispose de renseignements incomplets. Le marchand poursuit son itinéraire, l'autre capitaine envisage un contact commercial ou hostile.

## Mécanismes, discussion et arbitrages
Détection, observation, communication, portée d'interaction et portée d'équipement séparées. Piraterie comme activité contextuelle, pas classe. Rencontre persistante, intentions et actions distinctes, poursuite réelle et risque émergent. Protection minimale explicite dans certains lieux, sécurité dynamique ailleurs.

## Laboratoire à reproduire
Deux observateurs A et B ; distance 180, portées de détection illustratives 220 et 140. A détecte B, B ne détecte pas A ; identification exige observations supplémentaires. Varier distance, visibilité, fatigue et compétences, afficher perception asymétrique et temps de rapprochement à vitesse relative. Aucun seuil de portée n'est fixé par cet exemple.

## Scénarios de recette
Rencontre paisible possible ; cible non créée à la demande ; poursuite interrompue sans disparition ; témoin ne rejoint pas automatiquement ; protection Port-Libre ; sauvegarde au contact et tiers observateur.

## Référentiel validé conservé intégralement

# Rencontres maritimes et piraterie — atelier v0.16 n°1

Statut : conception validée le 9 décembre 2026 ; non implémentée. 44 principes recensés dans l'atelier. Synthèse normative regroupée par thème (pas transcription mot à mot). Les arbitrages de périmètre priment sur les propositions antérieures. Voir [spécification](../specs/V0.16.md) et [recette](../specs/V0.16_TEST_PLAN.md).

## 1. Règles et conséquences

Piraterie comme activité libre, compatible avec commerce, exploration, course, défense et activités militaires ; qualification contextuelle par autorités, mandat opérationnel distinct de la légalité. Rencontres issues des acteurs réels, pacifiques, commerciales, sociales ou hostiles ; aucun spawn de cible ou cargaison de récompense.

## 2. Règles et conséquences

Détection, observation, communication et interaction rapprochée distinctes, portées dépendant de vigie, équipement, taille, météo et fatigue ; asymétrie, identification progressive incertaine ; identité stable distincte du nom, pavillon et appartenance déclarée. Informations privées inaccessibles sans acquisition ; dissimulation future.

## 3. Règles et conséquences

Intentions distinctes des actions ; interception par navigation commune, pas attaque automatique. Poursuite persistante, réévaluation et abandon ; cible autonome. Risque perçu, objectifs, personnalité, engagements, mandats et faisabilité déterminent l'engagement.

## 4. Règles et conséquences

Rencontre avec id, participants, phases et états ; messages structurés sans LLM, négociation et désamorçage ; hostilité locale distincte des relations durables. Tiers autonomes ; convois gardent identités et patrimoines, coordination avancée reportée.

## 5. Règles et conséquences

Risque géographique émergent sans niveaux de zone ; coûts/bénéfices réels, aucun gain de victoire créé ; effets sur stocks, prix et routes ; adversaires et histoire conservés, témoins et diffusion réelle. Politiques configurables/délégables ; absence sans immunité, sauvegarde et anti-répétition abusive. Règles communes joueur/PNJ, sauvegarde/rejeu et laboratoire.

## 6. Arbitrages

Arbitrage : protection minimale explicite dans certains lieux (Port-Libre notamment), sécurité dynamique ailleurs. Pas de sécurité absolue universelle. En v0.16 deux navires en combat, modèle de rencontre multi-participants extensible ; droit de course, faux pavillon, convois avancés ultérieurs.

## 7. Contrats et réalisation

Contrat : Rencontre(id, participants, observations par acteur, intentions, état, dates, accords, événements). Une paire déjà engagée ne crée pas une seconde rencontre concurrente ; tiers peuvent observer sans rejoindre le combat. Perte de contact ne détruit aucune entité. Tests : détection asymétrique, cible changeant de cap, abandon, mandat refusé, témoin, sauvegarde, rencontre paisible et PNJ autonome.


## Limites
Les présentations et checklists intégrales originales n'ont pas été retrouvées. Aucun test exécuté ; les valeurs d'exemple ne sont pas des barèmes validés. Les arbitrages existants priment.
