# v0.18 — Atelier 03 : Économie et financement des missions

**Statut : nouvelle présentation détaillée, rédigée maintenant sur la base de la validation globale ; jamais présentée auparavant sous cette forme**. Les exemples et laboratoires sont pédagogiques, non exécutés. Les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/MISSION_FINANCING.md) · [Spécification](../../specs/V0.18.md).

## I. Le financement est une contrainte, pas une récompense narrative
Le monde peut posséder davantage de besoins que de moyens. Une collectivité qui manque de vivres ne reçoit pas automatiquement une prime ; elle peut solliciter un don, négocier, reporter, réorienter un budget ou proposer un engagement non garanti explicitement annoncé. Réutiliser monnaie, stocks, patrimoine et obligations v0.14 ainsi que commissions v0.17.

| Notion | Signification |
| --- | --- |
| Trésorerie physique | Monnaie effectivement détenue |
| Fonds réservés | Sous-ensemble indisponible pour d'autres engagements |
| Fonds libres | Trésorerie moins réservations |
| Budget autorisé | Limite de mandat, pas création de fonds |
| Droit acquis | Récompense reconnue au prestataire |
| Obligation | Somme ou prestation due |
| Paiement | Transfert réellement réalisé |

Un budget attribué de 500 ne suffit pas si les fonds disponibles sont 200. Une récompense publique est intégralement réservée par défaut ; financement partiel ou non garanti identifié comme tel, avec risque visible au prestataire. Ne pas compter deux fois une réservation et une dépense. Les biens, prestations et droits en nature sont possibles seulement si leur transfert est réellement admissible. Le bénévolat est explicite et librement accepté.

## II. Formes de rémunération
| Forme | Exemple fictif |
| --- | --- |
| Forfait | 420 PO pour un résultat vérifié |
| Quantité | 10 PO par unité admissible, maximum 40 |
| Étape | 100 PO à prise en charge, 300 à livraison |
| Effort | 5 PO par heure de prestation constatée, plafond contractuel |
| Collectif | 500 PO répartis selon contributions ou parts convenues |
| Remboursement | Frais autorisés documentés, plafond distinct |
| Nature | 10 planches existantes ou service disponible |

Ne pas récompenser deux fois une même dépense sous deux libellés sauf clause explicite. L'avance est un transfert effectif prévu par contrat, pas un droit de dépenser gratuitement ; sa récupération éventuelle crée une obligation et non une reprise magique des fonds. L'attribution finale reste séparée de la reconnaissance des résultats, du paiement et des recours. Aucun XP, réputation ou droit politique indépendant de faits, activités et autorisations.

## III. Coût, rentabilité et autonomie
Le prestataire estime transport, salaires, vivres, matériaux, entretien, temps et risque de non-paiement. La marge attendue est distincte de la trésorerie nécessaire au départ et du résultat réel. L'acteur peut accepter une mission non rentable pour aider un proche, respecter une obligation ou acquérir une expérience réelle ; aucune rationalité purement monétaire imposée. Un commanditaire peut cofinancer avec d'autres organisations, chaque contribution et obligation restant séparée. Le défaut ne détruit pas monnaie ni identité.

## IV. Laboratoires
### L1 — Budget, garantie et concurrence
Trésorerie 600, réservations 200, fonds libres 400. Nouvelle prime publique 420 : impossible de la garantir intégralement ; budget de mandat 500 ne change pas résultat. Varier trésorerie 0–2000, réservations 0–trésorerie, prime 0–1000 et garantie. Si prime 300 : réserve nouvelle 300, libre 100, total physique toujours 600. Comparer non garanti autorisé (obligation éventuelle explicitée), réduire objectif, attendre ou cofinancer. Afficher fonds, droits, obligations et raison de refus.
### L2 — Marge et risque
Récompense 420, coût des biens 160, transport 100, autres coûts 40 : résultat prévu 120 PO ; trésorerie nécessaire avant versement 300 sauf avance. Varier prix, temps, coûts, avance, part garantie et résultat admissible. Avec 210 effectivement encaissés et coûts 300, résultat réalisé −90, droit impayé éventuel à présenter séparément. Probabilité illustrative de réussite p et paiement q : recette espérée simplifiée=420×p×q ; ce n'est pas une règle d'attribution ni une probabilité validée. Les motivations restent contextualisées.
### L3 — Partage, dette, reprise
Prime 500, parts égales à trois : base 166 chacune, reste 2 attribué par ordre stable des IDs ->167,167,166. A payé 100, solde A 67 ; B et C non payés. Cumul versé 100 + solde 400 =500. Sauvegarder puis reprendre, paiement restant ne doit pas reproduire 100. Varier parts, rémunération partielle et frais ; vérifier somme exacte et absence de dépassement. En cas d'annulation ou recours, correction par nouvelle opération explicite.
### L4 — Coûts réels d'une mission d'effort
Contrat 8 h max, 5 PO/h, dépenses 12 PO. 6 h constatées et admissibles ->30 dus, marge 18 si encaissés. Aucune ressource trouvée : résultat négatif peut être payé si objectif d'effort. Varier durée, plafond, conformité, fonds et interruption ; 10 h de travail ne crée pas 50 PO si plafond 40.

## V. Interfaces et observatoire
Commanditaire : fonds libres/réservés, coût prévisionnel, montant max engagé, garant/non garanti, clauses et répartition. Prestataire : rémunération maximale, garantie et calendrier connus, coût estimé non garanti, résultat et solde, recours. Afficher « dû » distinct de « reçu ».
Laboratoire : rapprochement comptable par opération, recherche de réservations orphelines, plafond par tranche, comparaison résultat attendu/réel, impayés, scénarios de faillite, cofinancement et partage. Aucun mécanisme ne crée un fonds d'urgence invisible.

## VI. Arbitrages proposés sous validation globale
- Financement réel, garantie intégrale publique par défaut, non garanti explicite et dette persistante.
- Forfait, unité, étape, effort, collectif, nature et bénévolat selon clauses ; plafond, frais séparés, avance explicite.
- Droit, obligation, réserve et paiement distincts ; arrondi conservatif ; pas de gain gratuit.
- Coûts et préférences autonomes ; coopération et cofinancement sans fusion de patrimoines.
- Recours v0.17, crédit/assurance et appels d'offres sophistiqués reportés.

## VII. Recette
| Cas | Résultat |
| --- | --- |
| Fonds libres insuffisants | Prime publique garantie refusée ou reconfigurée |
| Budget supérieur à fonds | Pas de création monétaire |
| Récompense en nature non disponible | Aucun objet créé |
| Avance | Transfert tracé, récupération par obligation |
| Partage entier | Somme égale plafond acquis |
| Paiement interrompu puis reprise | Pas de second versement |
| Défaut | Dette et historique persistent |
| Bénévolat | Consentement, pas de gain automatique |
| Mission déficitaire | Possible, coûts réels |
| Recours | Correction explicite, aucune suppression du passé |


## Référentiel consolidé reproduit intégralement

# Économie des missions — v0.18

Validation globale atelier 3 : approfondissements proposés.
C1. Besoin non solvable reste visible au commanditaire ; aucun fonds ajouté. Réutiliser comptabilité et contrats v0.14/v0.17. Budget libre = trésorerie moins réservations ; public intégralement réservé par défaut. Engagement partiellement garanti/non garanti indiqué avant acceptation ; dette si défaut.
C2. Récompense fixe, par unité acceptée, étape vérifiée, partage collectif ou combinaison explicite. Monnaie, biens, services ou droits réellement disponibles et transférables ; bénévolat consenti, aucun pouvoir institutionnel implicite. Séparer remboursement de frais et rémunération, éviter double compensation.
C3. Attribution crée droit/obligation, paiement réalise transfert. Plafond cumulatif par contrat et tranche, identité du bénéficiaire, arrondi entier conservatif, solde impayé, aucune nouvelle prime pour payer une dette. Réservation libérée après exécution ou annulation valide, jamais avant règlement d'un droit garanti.
C4. Prestataire compare coûts propres, vivres, salaires, risques, délai, opportunités et financement ; résultat net et trésorerie distincts, rentabilité non garantie. Avance uniquement si clause et fonds, récupération d'avance par obligation si applicable, pas de reprise magique.
C5. Contrats collectifs : contributions, responsabilités, quote-parts, gestionnaire habilité ; chacun conserve patrimoine et autonomie ; pas de partage improvisé après résultat sauf accord. Un besoin peut être fractionné en tranches indépendantes ou cofinancé, sans multiplier droits sur même résultat.
C6. Litiges, défaut, révision et recours réutilisent v0.17 ; financement et dettes inspectables, aucune récompense de réputation ou XP hors activités et observations réelles. Appels d'offres sophistiqués, assurance et crédit avancés reportés.

Statut : conception non implémentée. Les détails nouveaux sont des choix de conception délégués, à vérifier lors de la recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md). Invariants communs, déterminisme, persistance, joueur/PNJ et laboratoire applicables.


## Limites
Aucun test de moteur exécuté. Les laboratoires décrivent des calculs et contrôles à reproduire, non des résultats de simulation ni des interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
