# v0.20 — Atelier 02 : Temporalité, cadence et absences

10 décembre 2026. Nouvelle présentation sous validation globale explicite de la poursuite et des recommandations ; détails délégués, non validés individuellement. Aucun test de moteur exécuté. [Programme](../../specs/V0.20_DESIGN_PLAN.md).

## Situation et intention
Un capitaine planifie deux jours de voyage, quitte la partie puis revient. Un marchand et un chantier poursuivent leurs activités sur la même horloge dans la simulation contrôlée.

## Mécanismes et principes identifiés
- V20-02-01 Horloge logique commune, unité et précision documentées, ordonnanceur stable par temps/phase/ID.
- V20-02-02 Séparer temps mural, temps logique, rendu et fréquence des décisions.
- V20-02-03 Conserver phases validées et tester les frontières d'échéance ; éviter les effets rétroactifs.
- V20-02-04 Cadence historique 96 s/j pour régression ; 4 h/j expérimentale, comparer également 1 h/j et 24 h/j comme hypothèses, sans imposer cadence finale.
- V20-02-05 Une modification de cadence change uniquement conversion du temps, jamais vitesses logiques, coûts ou durées métier.
- V20-02-06 HTML fermé ne tourne pas ; avance explicite, bornée, annulable à frontière sûre ; reprise avec snapshot, aucun rattrapage caché.
- V20-02-07 Ordres persistants, délégation, budget, prudence, retour sûr, hivernage si disponible ; absence ne donne ni invulnérabilité ni profit gratuit.
- V20-02-08 Définir distinction absence courte, prolongée et indisponibilité ; protections anti-blocage compatibles horloge commune et règles de tous acteurs.
- V20-02-09 Serveur futur avance autoritaire ; pas de pause ou accélération individuelle.

## Laboratoires reproductibles à implémenter
A — 2 jours =192 s historique, 8 h à 4h/j, 48 h à 24h/j ; comparer hash pour 48h logiques mêmes entrées.

B — offre [J1,J5), livraison J8 inclusive selon clause ; tester J5−1 unité/J5 et J8/J8+1.

C — ordre avec budget 200, 150 engagé, nouvel achat 80 refusé ; après livraison, revalider.

D — absence simulée 1/7/30 jours, observer nourriture, engagements, alertes et possibilité de reprise ; aucun bénéfice extrapolé.

Variables : modifier uniquement les entrées déclarées, conserver seed/config/version/snapshot, comparer état avant/après, événements et invariants. Les calculs sont pédagogiques, non résultats mesurés. Utiliser un fork, aucune mutation originale.

## Arbitrage et alternatives
Retenir horloge commune et avance explicite en solo/LAB ; rejeter temps par joueur, économie gelée à la déconnexion et accélération locale de détention. Cadence finale et bornes anti-blocage à choisir sur essais avant réception.

## Recette
- Rejeu continu/segmenté identique
- échéances cohérentes
- cadence sans effet métier
- absence sans mandat ne crée pas d'acte
- annulation avance sûre
- pas d'immunité cachée.

## Limites et sources
[Spécification v0.20](../../specs/V0.20.md), [règles](../../GAME_RULES.md), [laboratoire](../../design/WORLD_LABORATORY.md). Les règles reçues v0.14–19 priment ; aucun chantier différé n'est implicitement livré.
