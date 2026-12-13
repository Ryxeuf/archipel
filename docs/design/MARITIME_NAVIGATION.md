# Navigation et environnement — atelier v0.16 n°4

Statut : conception validée le 9 décembre 2026 ; non implémentée. 53 principes recensés dans l'atelier. Synthèse normative regroupée par thème (pas transcription mot à mot). Les arbitrages de périmètre priment sur les propositions antérieures. Voir [spécification](../specs/V0.16.md) et [recette](../specs/V0.16_TEST_PLAN.md).

## 1. Règles et conséquences

Simulation hybride, environnement dynamique, physique simplifiée, manœuvres automatisables ; moteur unique commerce/exploration/pêche/combat. Orientation, cap demandé, vitesse relative eau et trajectoire distincts. Vent permanent régional déterministe par lieu/temps, direction/intensité/stabilité/variation ; performance selon orientation relative et profil coque/voilure, aucun modèle universel supérieur. Routes intermédiaires et manœuvres automatiques.

## 2. Règles et conséquences

Courants distincts du vent/propulsion, déplacement combiné et dérive en cible ; marées ultérieures. Météo régionale persistante, phénomènes évolutifs et mobiles, conditions communes, aucun événement punitive ciblé ; réalité/observation/prévision distinctes, incertitude/compétence, climat distinct, saisons progressives.

## 3. Règles et conséquences

Voilure installation configurable, manœuvre temporelle ; charge, coque, équipements, avaries influencent maniabilité. Navigation/dérive/mouillage/amarrage/échouement distincts ; ancrage soumis au lieu/matériel ; distance continue et catégories UI ; obstacles persistants, profondeur/tirant d'eau progressifs.

## 4. Règles et conséquences

Modes direct/auto/planifié/délégué combinables sans reset ; objectifs rapidité/coût/sécurité/exploration, réévaluation avec inertie, estimation durée/consommation/risque/incertitude ; cartographie individuelle datée, faits stables vs observations obsolètes. Réutiliser compétences ; continuité mer/combat ; météo affecte fatigue/risques, avaries causales ; politiques déléguées, solo et débutants, détails facultatifs. Retards économiques émergents, simulation indépendante du rendu, distant optimisé, sauvegarde, laboratoire.

## 5. Arbitrages

Arbitrage de périmètre : vent et météo uniquement en v0.16 ; courants, marées, profondeur avancée reportés. Dérive liée aux mécanismes effectivement implémentés, pas de courant implicite. Ne pas additionner ancien multiplicateur météo et nouvelle courbe vent pour le même effet.

## 6. Contrats et réalisation

Contrats : état maritime (position, orientation, cap, vitesse, mode, manœuvre, ancrage) ; région météo(seed, période, champ, historique), observation datée ; route et politique. Les unités de vitesse historiques doivent être converties en temps logique, test de voyage de référence avant changement de cadence.

## Application au prototype v0.13.2

La carte centrée permet de corriger un cap manuel et de lire le relèvement du port de départ. Le contrat local communique la position du port de livraison. Seule la visite ajoute le relevé personnel. [Première traversée](../specs/FIRST_PASSAGE.md)
