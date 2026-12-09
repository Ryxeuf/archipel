# Laboratoire et administration du monde

Extension du chantier LAB-00 à LAB-09 de [ROADMAP](../ROADMAP.md), pas de second moteur. Validé : chantier transversal dès premier lot, observation complète distincte des capacités joueur, expérimentations isolées par défaut. Les outils exposent seulement les règles réellement disponibles.

## Modes
Joueur : projection filtrée par connaissance, droits et mandats. Observateur : vue complète en lecture seule, aucun changement de monde par ouverture d'inspecteur. Laboratoire : fork isolé et exécution de scénarios. Administration : intervention explicite, confirmation destructive, audit. Les deux derniers peuvent partager l'interface. Sur serveur futur autorisation côté serveur, pas seulement UI.

## Fonctions et lots
| Référence existante | Extension v0.16 |
| --- | --- |
| LAB-00/01 | moteur sans rendu, horloge/pas, pause globale, avance durée ou prochain événement avec borne, annulation, snapshot/fork, import/export, replay |
| LAB-02 | carte omnisciente, filtres, trajectoires, vent/météo réelle vs connue, rencontres, navires et épaves |
| LAB-03 | provenance, garde/titre, stocks/réservations, charges et distributions, conservation comptable |
| LAB-04/06 | scénarios perturbés, avarie, indisponibilité, liaison rompue, pénurie, météo, accord, prise, secours ; interventions contrôlées |
| LAB-05 | candidats décisionnels, scores et contributions, connaissance utilisée, contraintes, plan, mandat, échecs et historique |
| LAB-07 | inspecteurs combat, équipement, équipage, abordage, accords, garde, blessures, soins, succession opérationnelle ; livrés avec domaine |
| LAB-08 | avancer dès v0.16 le sous-ensemble nécessaire : campagnes headless multi-graines, comparaison et invariants ; finalisation v0.20 |
| LAB-09 | serveur futur, hors v0.16 |

## Contrats de manipulation
Commandes normales passent par règles ; perturbation expérimentale respecte son schéma ; correction administrative exceptionnelle distingue avant/après, acteur, motif, temps logique, id, configuration. Tout apport/retrait de biens ou monnaie journalisé comme source/puits administratif ; jamais comme production naturelle. Fork conserve état initial, seed et version ; original inchangé. Pas de mutation pendant lecture. Export scénario et résultat avec empreinte, version, paramètres, graines, événements, mesures, erreurs et limites. Pas de changement silencieux de paramètres d'une partie existante : nouvelle config initiale, fork ou migration explicite.

## Observatoire
Économie : prix, stocks, flux, trésoreries, pénuries, marge par activité, concentration et reconversions. Maritime : trafic, durées, pertes, poursuites, abandons, accords, prises, épaves, disponibilité des installations. Humain : tâches bloquées, fatigue, blessures, temps de récupération, captivité, sauvetage et reprise. Technique : durée de pas (distribution, pas seulement moyenne), mémoire, taille sauvegarde, nombre d'événements, violations, hash/rejeu. Distinguer alerte d'équilibrage et invariant bloquant ; seuils fondés sur mesures réelles.
Inspecteurs affichent état, origine causale, dépendances, réservations, échéances et accès ; filtre et chronologie. Exposer données privées seulement au laboratoire. Toute nouvelle mécanique doit apporter inspection, scénario, invariants et critères de recette avant livraison.

## Recette
Observer sans mutation ; cloner, injecter événement et vérifier original ; arrêter au prochain événement avec limite ; comparer même graine/config/entrées à plusieurs cadences et sans rendu ; rejouer depuis snapshot ; identifier une violation artificiellement injectée dans une fixture isolée ; vérifier qu'une commande joueur ne peut invoquer une opération admin via interface normale. Aucune campagne n'est déclarée réussie avant exécution. Les outils du chat étaient des maquettes fictives.
