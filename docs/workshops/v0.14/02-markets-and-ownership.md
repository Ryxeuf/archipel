# v0.14 — Atelier 02 : Marchés, propriété et logistique

**Statut de l'archive : reconstitution enrichie**, et non transcription intégrale du chat. Le référentiel Git ci-dessous est reproduit sans modification ; les exemples, laboratoires et recettes sont des reconstitutions pédagogiques, pas les données originales vérifiées. Source figée : [MARKETS_AND_OWNERSHIP.md](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/MARKETS_AND_OWNERSHIP.md). [Spécification](../../specs/V0.14.md).

## Intention et situation de jeu
Un atelier vend 40 planches à 18 PO ; deux acheteurs demandent 30 et 20. L'un réserve les fonds et un transporteur intervient.

## Discussion et arbitrage
Marché propriétaire ou intermédiaire ; retenir intermédiaire, offres des acteurs, transactions directes, stocks et trésoreries réservés. Distinguer propriétaire, gardien, lieu, gestionnaire et travailleur. Acquisition, location, cession et délégation restent possibles.

## Laboratoire reproductible (proposé)
Stock 40, demande 30 puis 20, prix 18. Appariement stable : 30 puis 10 si fonds/capacité suffisants. Recettes 720, reste demande 10. Varier quantités, prix, fonds et capacité. Afficher total/réservé/libre, solde, garde et titres. Annulation libère seulement le non exécuté.

## Scénarios de recette (à automatiser)
Deux ventes simultanées ne dépassent jamais 40. Transport ne transfère pas automatiquement propriété. Annuler une offre, réessayer après reprise, vérifier qu'aucune somme n'est débitée deux fois. Entreprise et propriétaire gardent leurs comptes distincts.

## Référentiel validé conservé intégralement

# Marchés et propriété
Atelier 2 — cible validée ; périmètre immédiat : [v0.14](../specs/V0.14.md).

## Décisions (13)
- M01 Le marché est un intermédiaire, pas un propriétaire de marchandises.
- M02 Prix déterminés par les acteurs économiques.
- M03 Achats et ventes immédiats ou différés.
- M04 Transactions directes entre acteurs.
- M05 Réservation obligatoire des stocks et fonds engagés.
- M06 Propriété distincte de la localisation physique.
- M07 Entrepôts publics et privés.
- M08 Transport des marchandises de tiers.
- M09 Propriétaire, responsable et travailleurs distincts.
- M10 Trésoreries personnelles et professionnelles séparées.
- M11 Gestion automatisable par délégation.
- M12 Acquisition, location, création et revente d'établissements.
- M13 Aucun plafond arbitraire du nombre d'établissements.

## Règles de réalisation proposées
Un ordre identifie acteur, lieu, produit, sens, quantité initiale/restante, prix limite, date, expiration et réservation. Achat : réserver fonds et capacité de réception ; vente : réserver le stock local disponible. Priorité prix puis ancienneté puis identifiant stable. Une transaction prend le prix de l'ordre déjà présent ; exécution partielle, libération du surplus de fonds, expiration/annulation restituent les réservations. Refuser quantité nulle, auto-transaction, fonds ou capacité insuffisants. Une transaction directe applique les mêmes contrôles sans carnet. Pas de quantité exécutée supérieure à celle confirmée ; en interface présenter coût total, prix moyen, quantité réellement disponible, frais et confirmation.

Un inventaire identifie propriétaire, lieu physique et éventuellement gardien ; un bien vendu peut rester en dépôt au même lieu. Le chargement/déchargement change le lieu, pas le propriétaire ; un contrat de transport transfère la garde, pas la propriété. Réserver les stocks en transit contre les ventes incompatibles. Pas de transfert physique entre ports sans trajet. Les entrepôts ont capacité et conditions d'accès ; coûts et loyers sont versés à un acteur. Un même propriétaire ne fusionne pas automatiquement les inventaires et comptes de ses entreprises.

Un responsable reçoit une politique (réserves, budget, prix, entretien, recrutement, autorisations), sans pouvoir outrepasser son mandat. Les compétences requises concernent l'exécutant, non le propriétaire. Investissements et retraits sont des transferts explicites, pas des revenus. L'acquisition ultérieure doit définir périmètre des actifs, engagements repris, droits sur terrain et bâtiment, prix, et consentement/autorité. Aucun plafond arbitraire mais contraintes réelles de gestion, capital, personnel et logistique.

En v0.14 : carnet local, achat/vente directs et différés, garde/localisation simples, stockage public de base, établissements PNJ et gestion par politiques fixes. Location privée avancée, acquisition par joueur, transport pour tiers avec responsabilité contractuelle, responsables intelligents et organisations sont reportés.


## Trace et limites
Aucun test exécuté. Les chiffres ci-dessus sont des exemples isolés ; les paramètres effectivement livrés et les arbitrages du référentiel/spec priment. Les présentations originales complètes, incluant la formulation initiale des laboratoires, n'ont pas été retrouvées par recherche des conversations.
