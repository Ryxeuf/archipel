# v0.18 — Atelier 02 : Cycle de vie des missions

**Statut : nouvelle présentation détaillée, rédigée maintenant sur la base de la validation globale ; jamais présentée auparavant sous cette forme**. Les exemples et laboratoires sont pédagogiques, non exécutés. Les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/MISSION_LIFECYCLE.md) · [Spécification](../../specs/V0.18.md).

## I. Pourquoi un cycle commun ?
Une affiche au port, un accord signé et une livraison ne sont pas trois états du même objet : une affiche peut rester disponible pendant plusieurs contrats, un contrat peut durer après retrait de l'affiche, et une livraison peut rester contestée longtemps après avoir eu lieu. Reprendre les commissions v0.17, les réservations v0.14, la planification v0.15 et les preuves v0.17.

| Objet | États ou informations distincts |
| --- | --- |
| Besoin | Actif, couvert prévisionnellement, satisfait, abandonné |
| Offre | Brouillon, publiée, suspendue, retirée, expirée, épuisée |
| Candidature | Reçue, examinée, retenue, refusée, retirée |
| Contrat | Proposé, accepté, en cours, soumis, en examen, contesté, résolu, rompu |
| Contribution | Opération réelle, quantité/effort, admissibilité, preuves |
| Attribution | Non examinée, reconnue partiellement ou totalement, refusée, contestée |
| Paiement | Non exigible, dû, partiellement versé, soldé, impayé |

Les états du besoin sont des projections et ne suppriment aucun contrat. Un contrat résolu peut rester impayé. Les libellés sont conceptuels : ne pas créer un second automate qui diverge de l'existant.

## II. Publier, candidater, négocier
Un commanditaire doit posséder compétence et moyens, désigner un objectif, une version, une audience, des conditions d'admissibilité, une échéance, une garantie, une règle d'attribution et des modalités de résolution. La publication ne transmet pas immédiatement l'offre à tous. Le joueur peut voir une offre périmée sans le savoir. À l'acceptation le moteur vérifie l'état réel et répond sans fuite de renseignement privé.
La candidature exprime un intérêt ; elle ne bloque pas implicitement un navire ni le budget. Une négociation produit une nouvelle version (quantité, délai, rémunération, partage). Une acceptation de la version 1 ne vaut pas pour la version 2. Un contrat existant n'est modifié qu'avec les consentements prévus. La résiliation est elle-même une opération historisée.

| Mode | Fonctionnement | Risque assumé |
| --- | --- | --- |
| Exclusif | Un prestataire ou collectif pour une tranche | Retard du titulaire |
| Ouvert | Plusieurs peuvent tenter, attribution selon conditions | Effort sans paiement si objectif déjà résolu |
| Collectif | Contributions définies par contrat et parts | Coordination et disponibilité |
| Direct | Sollicitation ciblée, négociation privée | Audience réduite |

Le mode ouvert ne doit pas signifier que le premier clic gagne nécessairement : les conditions peuvent récompenser la première remise vérifiée, une qualité définie ou plusieurs contributions admissibles. Les règles doivent être connues avant engagement.

## III. Réservations et progression
Au moment où un engagement devient contraignant, vérifier atomiquement droits, version, fonds, tranche et ressources réellement réservables. Deux commandes concurrentes ne peuvent pas obtenir la même tranche exclusive. Le moteur ordonne les événements par temps/phase/ID stable ; aucune faveur joueur. Une candidature ne réserve rien sauf disposition explicite distincte. Un échec atomique ne laisse pas de blocage fantôme. Réservations expirées ne libèrent que ce qui n'est pas dû.
La progression dérive des opérations : transfert accepté, temps de prestation constaté, rapport soumis, capacité restaurée. Un compteur visuel n'est jamais la preuve. Une activité terminée peut produire un résultat non admissible ; une preuve authentique peut contenir une affirmation inexacte. La vérification réutilise v0.17, avec possibilité de contestation.

## IV. Laboratoires reproductibles
### L1 — Concurrence et garantie
Objectif 40 bois, budget réservé 420 PO ; une tranche exclusive. A et B acceptent au même instant, ordre stable A puis B. Résultat : A engagé, B refusé, une seule réservation 420, aucun second contrat. Varier mode (exclusif/ouvert/collectif), tranches (1×40 ou 2×20), fonds libres (0–1000), version de chaque candidat, délais de réception. En mode ouvert, distinguer candidats multiples et plafond final. Afficher contrats, candidatures, fonds libres/réservés, quantité couverte et motif de refus. Tester inversion de l'ordre configuré, pas priorité fixe au joueur.
### L2 — Progression, annulation et droits
Contrat 40 bois, deux tranches de 20 à 210 PO. A livre 20, tranche reconnue ; avant seconde livraison le chantier annule le besoin. Entrées : livré 0–40, reconnu 0–livré, payé 0–droits acquis, clause annulation et frais. Exemple reconnu 20, payé 100 : droit 210, solde 110, réserve engagée restante au moins 110, libération de la tranche non engagée seulement si résiliation valide. Aucun remboursement automatique d'un coût de prestataire hors clause. Comparer retrait de l'offre (contrat continue), annulation amiable (obligations selon accord), manquement (dossier). Conserver garde des marchandises restantes.
### L3 — Frontière temporelle
Offre valide [J1,J5), contrat accepté J4, livraison prévue au plus tard J8 inclus si clause. À J5 nouvelle acceptation refusée, contrat actif. À J8 livraison admissible selon clause ; à J8+1h retard. Simuler sauvegarde avant/après chaque événement et vérifier même état à entrées identiques. Les règles de frontière sont des propositions de réalisation, pas des valeurs d'équilibrage.

## V. Interface et laboratoire
Bureau : annonce, date connue, échéance, financement, type, commanditaire, candidatures. Fiche contrat : version acceptée, obligations, progression réellement reconnue, preuves, réservations, paiement, litiges et actions autorisées. Éviter les notifications modales pour chaque étape.
Inspecteur : graphe besoin -> offre -> candidature -> contrat -> contribution -> preuve -> attribution -> obligation -> paiement ; comparer état réel et projection ; afficher réservations orphelines, transitions interdites, raisons de refus. Injection sur fork : acceptations concurrentes, retrait, expiration, interruption entre attribution et paiement, échec de preuve.

## VI. Principes et arbitrages proposés sous validation globale
- Un moteur de contrat unique ; cycles indépendants, offre connue non garantie disponible.
- Version acceptée immuable ; révision consentie ; candidatures distinctes des engagements.
- Attribution ouverte/exclusive/collective selon clauses, aucune priorité universelle ; réservation atomique et plafond.
- Progression issue d'activités et preuves, résultat partiel/négatif possible ; résolution et paiement distincts.
- Expiration n'annule pas automatiquement contrat ; annulation traite droits acquis, garde et obligations ; aucune réouverture de paiement soldé.
- Préserver historique, déterminisme et parité joueur/PNJ ; réseau, appels d'offres complexes et marchés avancés reportés.

## VII. Scénarios de recette
| Cas | Résultat attendu |
| --- | --- |
| Deux candidatures | Aucun fonds bloqué par candidature simple |
| Deux acceptations exclusives | Une seule attribution et aucun dépassement |
| Offre v2 après v1 | Contrat sur v1 non réécrit |
| Réponse distante tardive | Offre réelle revalidée |
| Livraison non admissible | Pas de crédit automatique |
| Tranche reconnue | Droit acquis, règlement distinct |
| Retrait de l'offre | Contrats actifs conservés |
| Besoin satisfait ailleurs | Annulation selon clause, garde et droits préservés |
| Paiement partiel puis reprise | Pas de duplication |
| Litige puis correction | Historique et nouvelle décision conservés |
| Rejeu sans joueur | Même état métier |


## Référentiel consolidé reproduit intégralement

# Cycle de vie — v0.18

Validation globale atelier 2 : approfondissements proposés ci-dessous.
B1. Offre brouillon/publiée/suspendue/expirée/retirée/épuisée distincte du contrat proposé/accepté/en cours/soumis/en examen/contesté/résolu/rompu. Une offre peut rester ouverte pour plusieurs contrats ; états de réalisation, attribution et règlement indépendants.
B2. Publication référence besoin, commanditaire, version, visibilité, objectif, conditions d'admissibilité, durée, budget, preuve, règles d'attribution et annulation. Date de connaissance séparée de date de publication ; acceptation vérifie version et disponibilité réelles, réponse ne divulgue pas données privées. Négociation et contre-proposition sans modifier version acceptée.
B3. Candidatures non engagements ; mode ouvert, exclusif ou collectif ; attribution selon critères déclarés, pas premier signalement universel. Réserver atomiquement fonds/quantités/capacités concernés lors de l'engagement, unicité par objectif/tranche. En cas de concurrence, ordre logique stable, résultat de refus motivé accessible, jamais double réservation.
B4. Objectif structuré par conditions métier (quantité, lieu, délai, qualité, preuve, activité ou résultat) ; progrès dérivé des opérations réelles, pas de compteur manuel. Résultat déjà obtenu peut être admissible uniquement si contrat le prévoit. Contributions référencées, pas de crédit multiple incompatible.
B5. Soumission puis vérification selon connaissances et preuve v0.17 ; partiel, négatif, contesté, échec et réexamen. Distinction résultat réel, reconnaissance et paiement. Clôture conserve historique et obligations, reprise idempotente.
B6. Expiration offre interdit nouveaux engagements, pas annulation automatique de contrat actif. Échéance contractuelle, résiliation amiable, impossibilité, manquement ou retrait par clause explicite ; libérer uniquement réservations non engagées, conserver droits acquis et garde des biens. Réouverture si besoin persiste sans réattribuer paiement soldé.

Statut : conception non implémentée. Les détails nouveaux sont des choix de conception délégués, à vérifier lors de la recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md). Invariants communs, déterminisme, persistance, joueur/PNJ et laboratoire applicables.


## Limites
Aucun test de moteur exécuté. Les laboratoires décrivent des calculs et contrôles à reproduire, non des résultats de simulation ni des interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
