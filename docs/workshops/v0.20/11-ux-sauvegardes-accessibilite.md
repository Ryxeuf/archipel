# v0.20 — Atelier 11 : Interfaces, sauvegardes et accessibilité

10 décembre 2026. Nouvelle présentation sous validation globale explicite de la poursuite et des recommandations ; détails délégués, non validés individuellement. Aucun test de moteur exécuté. [Programme](../../specs/V0.20_DESIGN_PLAN.md).

## Situation et intention
Un joueur mobile revient après une absence, consulte ses contrats et sa carte, puis restaure une sauvegarde après une interruption pendant un paiement.

## Mécanismes et principes identifiés
- V20-11-01 Préserver parcours joueur autonomes, carte pleine écran, escales, marchés/recrutement, navigation manuelle et retour sûr ; complexité avancée progressive, tâches routinières automatisables, alertes regroupées.
- V20-11-02 UI explique prérequis, droits et raisons sans divulguer secrets ; projection filtrée et aucune mutation par lecture.
- V20-11-03 Accessibilité : clavier, focus, cibles tactiles, contrastes et lisibilité, zoom, absence de dépendance exclusive couleur, navigation modale, alternatives textuelles aux états importants ; tester sur cible réelle ou émulation explicitée.
- V20-11-04 Sauvegarde versionnée, snapshot cohérent, horloge/RNG/événements et réservations persistés ; migration atomique et idempotente, original et export conservés, récupération après corruption.
- V20-11-05 Tester chaîne des formats effectivement supportés, interruption avant/après effets critiques.
- V20-11-06 Offline HTML autonome, assets incorporés et fallback animé.
- V20-11-07 Ne pas importer automatiquement une sauvegarde solo dans futur monde partagé ; politique distincte serveur.

## Laboratoires reproductibles à implémenter
A — contrat 20/40 livré, 210 dû, 100 payé : UI affiche trois états séparés.

B — sauvegarde interrompue entre attribution et paiement, reprise restitue exactement droit/solde et pas de paiement double.

C — scénario mobile 360×800 et bureau, clavier seul, zoom 200%, sans réseau ; mesures et captures réelles à produire.

D — fichier invalide : conserver original, restaurer dernière sauvegarde valide si disponible, exporter diagnostic sans secret.

Variables : modifier uniquement les entrées déclarées, conserver seed/config/version/snapshot, comparer état avant/après, événements et invariants. Les calculs sont pédagogiques, non résultats mesurés. Utiliser un fork, aucune mutation originale.

## Arbitrage et alternatives
Retenir UX à divulgation progressive, migration conservatrice et compatibilité offline ; rejeter effacement des acquis, UI omnisciente, sauvegarde silencieusement réparée et rendu obligatoire pour simuler.

## Recette
- Parcours historique et nouveau sans LAB
- clavier/tactile
- aucune fuite
- sauvegarde/reprise critique
- migration idempotente
- corruption récupérable selon moyens
- offline et fallback préservés.

## Limites et sources
[Spécification v0.20](../../specs/V0.20.md), [règles](../../GAME_RULES.md), [laboratoire](../../design/WORLD_LABORATORY.md). Les règles reçues v0.14–19 priment ; aucun chantier différé n'est implicitement livré.
