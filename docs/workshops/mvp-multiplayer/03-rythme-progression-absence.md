# MVP multijoueur — Atelier 03 : Progression, rythme et absences

10 décembre 2026. Proposition à valider, non implémentée. Demande : cinq ateliers de recentrage, simplicité, plaisir, profondeur progressive, réutilisation de l'existant. [Cadrage](../../specs/MULTIPLAYER_MVP.md) · [Règles historiques](../../GAME_RULES.md).

## Principes et mécanismes
- MVP-W03-01 Cadence historique 96 s/j, vitesse 24 unités/s réelle, soit 96 unités/h logique ; passage à une cadence lente sans découplage rendrait les traversées impraticables.
- MVP-W03-02 Proposer dissociation explicite du temps économique et de la vitesse de déplacement pour MVP, mais conserver une horloge serveur commune et toutes durées métier exprimées en unités documentées.
- MVP-W03-03 Tester profils de cadence et vitesse ensemble ; ne pas reprendre 4h/j comme défaut automatique.
- MVP-W03-04 Candidat de test : 1 jour logique=30 min réelles, traversée de référence 3000–3550 unités en 3–5 min, vitesse candidate 12–18 unités/s (écart exact selon distance).
- MVP-W03-05 Cette modification de rapport distance/temps est un nouvel arbitrage, non simple changement de rendu ; recalibrer pêche/pratique/salaires/rations/marchés/missions et comparer aux historiques.
- MVP-W03-06 Navigation manuelle et automatique : conserver seuils historiques 20/40/60, tutoriel et accès au navigateur dès départ, tester simplification de l'auto-cap de base si irritant.
- MVP-W03-07 Progression par pratique, coques et améliorations utiles, aucun niveau global ni classes ; pas de grinding forcé.
- MVP-W03-08 Équipage initial restreint, coûts visibles et autonomie estimée.
- MVP-W03-09 Absence : au port sûr, dépenses navire suspendues comme historique à terre ; en mer continuer ordre valide jusqu'à escale sûre ou arrêt sûr défini selon conditions, pas de téléportation, pas de PvP hostile.
- MVP-W03-10 Activités hors connexion limitées (trajet déjà engagé, chantier au quai), aucun commerce répétitif automatique initial.
- MVP-W03-11 Règle de récupération explicite si panne/faim/avarie ; pas de perte irréversible.
- MVP-W03-12 Monde et marchés continuent, horloge commune.

## Laboratoires reproductibles
L1 — historique 3000/24=125s, 31.25h logiques ; à 30min/j et 15 unités/s, trajet 200s, 2.67h logiques, soit 0.111j ; avec 3 personnes, consommation attendue 0.333 ration avant arrondis/compteurs. Comparer profils 96s/j 24u/s, 10min/j 15u/s, 30min/j 15u/s ; afficher temps mural et logique, vivres et solde, vérifier compteurs.

L2 — trois coques historiques : standard 65/1, transport 80/.92, fine 60/1.12 ; comparer capacité et temps, pas de rang supérieur.

L3 — déconnexion à quai, en route, au milieu achat ; vérifier état persistant, ordres et dépenses.

L4 — joueur sans fonds et vivres : activité de reprise non financière explicite (récolte accessible, aide ou service réel), tester sans reset.

Les chiffres sont des hypothèses ou calculs pédagogiques, non mesures du jeu. Comparer sur copies isolées, mêmes graines et entrées, documenter état, commandes et résultats. Aucun test exécuté.

## Arbitrages recommandés
A : cadence historique inchangée vs B : profils à tester, ralentir économie et conserver voyages courts (B) ; A : offline productif illimité vs B : ordres bornés et escale sûre (B) ; A : progression par niveau global vs B : compétences et équipements (B).

## Recette
- Aucun effet double à la reconnexion
- économie continue
- trajet et coût prévisibles
- aucune téléportation
- voie de reprise non financière
- progression sensible sans grind
- paramètres finaux validés après essais.

## Statut et limites
Aucune validation individuelle, aucun changement de code, version ou sauvegarde. Les conceptions v0.14–20 sont conservées. Les paramètres nouveaux et choix de périmètre restent à confirmer.
