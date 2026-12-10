# Interfaces, sauvegardes et accessibilité — v0.20

Conception déléguée, non livrée.

Préserver parcours joueur autonomes, carte pleine écran, escales, marchés/recrutement, navigation manuelle et retour sûr ; complexité avancée progressive, tâches routinières automatisables, alertes regroupées. UI explique prérequis, droits et raisons sans divulguer secrets ; projection filtrée et aucune mutation par lecture. Accessibilité : clavier, focus, cibles tactiles, contrastes et lisibilité, zoom, absence de dépendance exclusive couleur, navigation modale, alternatives textuelles aux états importants ; tester sur cible réelle ou émulation explicitée. Sauvegarde versionnée, snapshot cohérent, horloge/RNG/événements et réservations persistés ; migration atomique et idempotente, original et export conservés, récupération après corruption. Tester chaîne des formats effectivement supportés, interruption avant/après effets critiques. Offline HTML autonome, assets incorporés et fallback animé. Ne pas importer automatiquement une sauvegarde solo dans futur monde partagé ; politique distincte serveur.

## Arbitrage
Retenir UX à divulgation progressive, migration conservatrice et compatibilité offline ; rejeter effacement des acquis, UI omnisciente, sauvegarde silencieusement réparée et rendu obligatoire pour simuler.

## Recette
Parcours historique et nouveau sans LAB; clavier/tactile; aucune fuite; sauvegarde/reprise critique; migration idempotente; corruption récupérable selon moyens; offline et fallback préservés.

[Atelier détaillé](../workshops/v0.20/11-ux-sauvegardes-accessibilite.md) · [Spécification](../specs/V0.20.md).
