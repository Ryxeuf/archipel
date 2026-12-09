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
