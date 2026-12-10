# v0.18 — Atelier 10 : Autonomie des commanditaires et prestataires

**Nouvelle présentation détaillée**, rédigée maintenant sur la base de la validation globale ; jamais présentée auparavant sous cette forme. Exemples et laboratoires pédagogiques, non exécutés ; les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/MISSION_AUTONOMY.md) · [Spécification](../../specs/V0.18.md).

## I. Le monde doit pouvoir travailler sans joueur
Un chantier identifie un besoin, choisit une stratégie, finance une offre et examine les candidatures. Un capitaine PNJ compare commerce, travail, exploration, repos et missions. Tous deux utilisent le moteur Utility AI/planification/états de la v0.15, les mêmes commandes que le joueur et les mêmes règles économiques. La v0.18 ne doit pas introduire un agent spécial capable de résoudre une mission par raccourci.
Les objectifs individuels et collectifs peuvent diverger : un employé souhaite se former alors que son organisation préfère expédier une cargaison. L'autorité et les mandats bornent les décisions, sans supprimer autonomie personnelle. Un joueur actif peut choisir librement ; ses préférences ne sont pas un ordre automatique.

## II. Recherche, choix et exécution
| Étape | Commanditaire | Prestataire |
| --- | --- | --- |
| Perception | Besoin et moyens connus | Offres effectivement reçues |
| Candidats | Achat, production, délégation, commission, report | Commerce, emploi, mission, repos, initiative |
| Contraintes | Budget, droits, capacités, engagements | Temps, compétence, ressources, autorisation |
| Utilité | Coût, délai, risque, intérêt et objectifs | Résultat attendu, valeurs, risque, relation |
| Plan | Publication ou résolution interne | Candidature, préparation, trajet, activité |
| Réservation | Fonds, quantités, tranche | Temps, capacité, ressources |
| Exécution | Examen, réception, attribution | Tâches réelles, preuve, soumission |
| Réévaluation | Besoin couvert, retard, défaut | Fatigue, incident, changement d'offre |

La faisabilité est une condition dure et non un score de préférence. Reprendre inertie, coût de changement, bornes de planification et retries de v0.15. Réévaluer lors d'événements significatifs et à intervalles configurables ; éviter boucle infinie de candidatures. Une nouvelle information peut rendre un plan inadéquat ; replanifier le reste, conserver les opérations passées. Une mission peut disparaître avant découverte du joueur, sans compensation artificielle.

## III. Délégation et absences
Le joueur peut configurer des politiques de recherche, acceptation, création et exécution : types d'activité, juridictions, budget cumulé, risque acceptable, échéance, garantie minimale, sous-traitance, priorité, validation des actes sensibles. Ces préférences alimentent un mandat explicite, borné et révocable. Le délégué ne peut étendre sa propre compétence, ni utiliser fonds/biens privés sans droit.
Affectations et postes réels, temps, repos, fatigue, compétences, capacités et réservations. Un navire ne peut accomplir plusieurs trajets incompatibles, un marin plusieurs tâches incompatibles. Révocation bloque nouveaux actes et libère seulement réservations annulables ; les droits et opérations exécutées persistent. Les décisions structurelles irréversibles restent soumises aux protections précédemment validées.
Absence joueur : ordre persistant et conditionnel, budget et garde-fous, alertes et retour sûr, sans invulnérabilité ni contrôle omniscient à distance. Le prototype HTML fermé ne simule rien spontanément ; tester rattrapage explicite selon horloge commune. Simulation distante à détail réduit préserve effets, transactions, garde, droits et causalité ; pas d'avantage de proximité.

## IV. Laboratoires
### L1 — Comparaison de stratégies
Besoin 20 bois. Achat local coût 180, commission 260, production propre coût 100 mais délai 5j, besoin avant J3. Varier coût, délai, budget et moyens connus ; si production ne satisfait pas échéance, plan non admissible à l'objectif actuel mais peut être candidat à un objectif révisé. Afficher candidats, contraintes, utilité et raison ; aucune priorité universelle du moins cher. Un marchand peut choisir commission pour conserver son navire disponible.
### L2 — Mandat et budget
Mandat 500 PO, 120 dépensés, 250 engagés : capacité restante 130. Nouvelle offre 180 refusée même si trésorerie physique élevée. Varier mandat, dépenses, engagements, garantie, date et juridiction ; afficher budget cumulatif, fonds libres et motif. Révocation : pas de nouvelle offre, contrats existants selon clauses. Ne jamais compter un remboursement attendu comme fonds reçus.
### L3 — Affectation
Deux marins, un poste de navigation, une station de réparation ; une mission requiert navigation 4h et entretien 2h, autre prestation 4h simultanées. Varier disponibilité, fatigue, compétence et stations ; produire planning admissible ou raison de blocage. Aucun marin fictif. Réévaluation après incapacité conserve tâche passée et intrants consommés.
### L4 — Absence et retries
Ordre « accepter transport si garanti, coût ≤200, destination connue, vivres suffisants ». Trois offres : garantie absente, coût 240, coût 180 mais vivres insuffisants. Aucune acceptation automatique ; objectif ravitaillement possible. Varier paramètres, arrivée de vivres et délai de message. Utiliser retries bornés hérités de v0.15, comparer exécution continue/segmentée/reprise, aucun profit créé par absence.

## V. Interfaces et laboratoire
Politique de délégation : mandat, domaines, budget cumulé, risques, délais, alertes, actions nécessitant confirmation. Journal d'absence : offres reçues, décisions, tâches, refus, coûts, incidents, droits et état connu. Inspecteur LAB : candidats, scores, prérequis, connaissance accessible, plans, réservations, retries, raison de changement et projection joueur. Tester révocation, fatigue, insolvabilité, interruption, deux prestataires concurrents, simulation sans joueur.
  
## VI. Arbitrages proposés sous validation globale
- Même moteur de décision pour commanditaires, prestataires, joueurs délégués et PNJ.
- Connaissance limitée, faisabilité distincte d'utilité, réévaluation bornée et conservation du passé.
- Affectations et capacités réelles, aucun double engagement.
- Politiques configurables via mandats bornés, actes sensibles explicitement autorisés ; révocation traçable.
- Absence contrôlée, LOD conservatif, pas de quota ou priorité joueur ; flottes avancées reportées.

## VII. Recette
| Cas | Résultat |
| --- | --- |
| Besoin résolu sans commission | Stratégie légitime |
| Offre non connue | Pas de candidature omnisciente |
| PNJ accepte avant joueur | Offre revalidée |
| Budget cumulé dépassé | Refus sans mutation |
| Révocation | Nouveaux actes bloqués, passé conservé |
| Fatigue/absence station | Tâche incompatible bloquée |
| Incident | Replanifier reste |
| Réessais répétés | Bornes respectées |
| HTML fermé | Aucun progrès spontané |
| Rejeu absence | Effets identiques à mêmes entrées |


## Référentiel consolidé reproduit intégralement

# Autonomie et délégation — v0.18

Validation globale atelier 10 ; approfondissements proposés.
J1. Commanditaires et prestataires utilisent Utility AI/planification/états v0.15, mêmes opérations que joueur. Évaluation locale à partir des besoins perçus, offres connues et moyens réels ; comparer activité propre, mission, emploi, commerce ou repos.
J2. Recherche d'offre par consultation, contact ou transmission réelle ; admissibilité, coût, durée, risque, intérêt, engagements et capacité. Faisabilité séparée de préférence ; réévaluation événementielle et périodique, inertie et retries bornés, pas de boucle de candidatures.
J3. Affectation individuelle ou collective, compétences et stations, tâches incompatibles exclues, fatigue/soins/repos, rôle et mandat distincts. Réservation cohérente des ressources, fonds, capacité et temps ; pas de cumul fictif des compétences.
J4. Politiques joueur : domaines acceptables, seuils budget/risque/délai, juridictions, priorité, financement, sous-traitance, validation explicite des engagements sensibles ; mandat borné, révocable, non extensible. Révocation arrête nouveaux actes, conserve droits et tâches non annulables.
J5. Ordres persistants conditionnels et répétition sur besoins renouvelés, communication retardée, continuité hors connexion selon moyens ; pas d'omniscience ni simulation spontanée HTML fermé. En cas d'échec, replanifier reste du plan sans annuler opérations réalisées, retour sûr et alerte selon politique.
J6. PNJ peuvent résoudre offre avant joueur ; aucune priorité universelle, aucun quota de missions. Agrégation distante conserve transactions, garde, droits, temps et causes ; laboratoire explique choix, rejet, blocage et alternatives. Flottes coordonnées avancées reportées.

Statut : conception non implémentée. Détails nouveaux délégués, à éprouver en recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md).


## Limites
Aucun test de moteur exécuté. Laboratoires à reproduire, non interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
