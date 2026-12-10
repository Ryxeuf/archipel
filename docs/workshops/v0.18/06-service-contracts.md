# v0.18 — Atelier 06 : Protection, réparation et prestations

**Nouvelle présentation détaillée**, rédigée maintenant sur la base de la validation globale ; jamais présentée auparavant sous cette forme. Exemples et laboratoires pédagogiques, non exécutés ; les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/SERVICE_CONTRACTS.md) · [Spécification](../../specs/V0.18.md).

## I. Une prestation existe même sans événement spectaculaire
Un navire escorté peut arriver sans rencontrer aucun adversaire. Une réparation peut réussir sans que le client participe. Une formation peut prendre du temps sans garantir un niveau précis. Le moteur doit rémunérer le service réellement convenu, non forcer la création d'un incident pour déclencher un succès. Réutiliser tâches, stations, compétences et besoins v0.15, navigation/combat v0.16, mandats et justice v0.17, contrats et financement des ateliers précédents.
| Service | Conditions de moyens | Résultat possible |
| --- | --- | --- |
| Escorte | Présence, disponibilité, trajet ou période | Service accompli ou arrivée selon clause |
| Protection | Personnel, équipements, mandat | Assistance dans périmètre convenu |
| Réparation | Diagnostic, pièces, station, compétence | Fonction restaurée |
| Entretien | Temps et intrants réels | Usure traitée selon règle |
| Formation | Formateur et élève disponibles | Pratique et apprentissage réels |
| Médiation | Représentant habilité, échanges | Proposition ou accord effectif |
La distinction effort/résultat appartient au contrat. Le paiement n'achète ni garantie de sécurité absolue ni autorité politique. Un prestataire privé ne reçoit aucun pouvoir institutionnel implicite.

## II. Escorte et protection
Définir navires ou groupes réels, point de rendez-vous, destination, créneau, présence exigée, conditions de désengagement et responsabilité. Le navire escorté garde son autonomie. Les deux navires naviguent dans le monde, avec vitesse et météo propres ; séparation, retard ou avarie sont des événements, pas des changements fictifs de statut. Une escorte conforme sans confrontation peut être rémunérée. En cas d'incident, négociation, retrait, assistance et combat utilisent les règles existantes. Aucune invulnérabilité attachée à un contrat.
Un service régulier doit préciser période, plafond, renouvellement, affectations et compte rendu. L'organisation doit vérifier disponibilité et fatigue, ne pas promettre deux prestations incompatibles au même personnel ou navire.

## III. Réparation, entretien et formation
Diagnostic fondé sur observations et accès autorisés, puis estimation de travaux. Réserver pièces, station, personnes et temps ; consommer intrants selon recette au démarrage ou à l'étape prévue, tracer effets. Interruption conserve progrès et intrants consommés ; seules réservations annulables sont libérées. Le propriétaire reçoit un résultat fonctionnel réel, pas une remise à neuf générale. Un changement de module ou de structure dépassant les réparations ordinaires relève de v0.19.
Formation : réutiliser apprentissage par pratique et transmission, pas d'expérience gratuite à paiement. Médiation : engagement à réaliser échanges, pas garantie de signature. Toute prestation peut faire l'objet d'une réception, réserve, contestation ou correction selon règles v0.17.

## IV. Laboratoires
### L1 — Escorte sans attaque
Contrat d'effort : 6h de présence conforme, prix 120 PO, plafond 6h. Navires réels, aucune rencontre hostile. Si 6h conformes : 120 dus ; si 4h et clause proportionnelle : 80 dus. Varier durée, présence réelle, séparation, clause effort/résultat et arrivée. Une attaque n'est ni nécessaire ni garante de paiement. Afficher service réalisé, résultat, admissibilité et solde.
### L2 — Réparation et interruption
Fixture : quatre étapes de réparation, chaque étape consomme 2 bois, 1h de travail, effet selon recette reçue. Stock 8, étape 1 et 2 terminées ->4 bois consommés, 4 restants ; interrompre. Réservation éventuelle des 4 restants libérable selon contrat, progression 2/4 conservée. Varier stock, disponibilité, temps, station et qualification. Aucune restauration par simple paiement ; ces chiffres ne modifient pas recette existante.
### L3 — Planning des ressources
Deux prestataires disponibles 8h chacun, une station d'entretien capacité 1, trois missions de 4h dont deux nécessitent cette station. Temps humain total 12h ≤16, temps station 8h sur 8 : possible si ordonnancement réel ; si trois missions exigent station, 12>8 : conflit. Varier postes, fatigue et durée, afficher disponibilité par période, engagements, prérequis et raisons de rejet. Ne pas additionner des compétences incompatibles.
### L4 — Contrat récurrent
Protection hebdomadaire, 100 PO max/période, prestation de présence vérifiée ; semaine 1 accomplie, semaine 2 prestataire indisponible, semaine 3 remplacement autorisé. Paiements selon chaque clause et période, aucun versement automatique pour semaine 2 sauf engagement de disponibilité prévu. Varier remplacement et disponibilité, vérifier absence de double crédit.

## V. Interfaces et laboratoire
Fiche service : type effort/résultat, créneau, moyens, station, affectation, progrès, qualité, preuves et réception. Planning de l'équipage : tâches réservées, repos et indisponibilités. Inspecteur : temps réel par tâche, intrants consommés, capacité restaurée, présence d'escorte, interruptions, coût, droit et paiement. Expériences : météo, absence du prestataire, avarie, réparation interrompue, sous-traitance, conflit de calendrier. Les outils n'exécutent que des règles effectivement implémentées.

## VI. Arbitrages proposés sous validation globale
- Services temporels communs, effort/résultat explicite et qualité vérifiable.
- Escorte sans affrontement rémunérable si conforme ; protection non magique, mandat distinct.
- Réparation avec diagnostic, moyens, temps et progression persistante ; aucune remise à neuf gratuite.
- Formation et médiation par activités réelles ; aucun gain ou résultat imposé.
- Récurrence, remplacement et sous-traitance autorisés selon clause ; réception et recours communs.

## VII. Recette
| Cas | Résultat attendu |
| --- | --- |
| Escorte conforme sans attaque | Attribution admissible |
| Séparation des navires | Événement réel, clause examinée |
| Protection privée | Aucun pouvoir public implicite |
| Réparation sans pièce | Bloquée |
| Interruption | Progrès et intrants conservés |
| Station occupée | Deuxième tâche incompatible refusée |
| Formation payée sans pratique | Pas d'XP |
| Médiation sans accord | Effort admissible si clause |
| Remplacement autorisé | Nouveau prestataire réel |
| Reprise pendant réception | Pas de double paiement |


## Référentiel consolidé reproduit intégralement

# Protection, réparation et services — v0.18

Validation globale atelier 6 : approfondissements proposés.
F1. Prestation d'effort (temps/activité) distincte de résultat (capacité restaurée, arrivée, etc.) ; obligations de moyens ou résultat explicitement choisies, jamais garantie universelle de succès.
F2. Escorte : groupe de navires réel, destination, créneau, présence et conditions de service ; suivi des séparations et incidents, aucune protection magique ni besoin d'attaque pour rémunérer une escorte correctement accomplie. Combat et sécurité selon v0.16–17.
F3. Réparation/entretien : diagnostic autorisé, pièces, outils, stations, compétences, durée et capacité restaurée ; coûts et consommations réels, pas de remise à neuf gratuite. Interruption conserve progrès et intrants consommés ; réception vérifie état observé.
F4. Formation, médiation, assistance, investigation et autres services réutilisent tâches et capacités ; absence de résultat positif possible selon clause. Aucun gain d'expérience hors pratique, accord diplomatique non garanti par paiement.
F5. Contrat récurrent de service avec calendrier, plafond, conditions de renouvellement, vérification à chaque période ; indisponibilité, fatigue, conflits de tâches et mandats évalués, remplacement autorisé. Pas de double rémunération d'une même prestation incompatible.
F6. Sous-traitance explicite, responsabilité et coûts distincts, recours commun ; qualité et réception par critères observables, contestation et correction. Services avancés spécialisés reportés.

Statut : conception non implémentée. Les détails nouveaux sont des choix de conception délégués, à vérifier lors de la recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md). Invariants communs, déterminisme, persistance, joueur/PNJ et laboratoire applicables.


## Limites
Aucun test de moteur exécuté. Laboratoires à reproduire, non interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
