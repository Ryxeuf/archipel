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

## Application au marché partagé de Boisvert

Dans le prototype v0.13.5-m1, la livraison transfère les vivres au stock de Boisvert. Tout capitaine à quai peut acheter un lot disponible. Le prix et la capacité de cale sont contrôlés au transfert. La vente enregistre la recette du port et un reçu personnel. [Spécification de la traversée](../specs/SHARED_CROSSING.md)

## Revente v0.13.6-m1

À Port-Libre, revendre les lots achetés à Boisvert dans l’ordre d’achat. La première offre est de 45 PO pour cinq vivres. Elle baisse de 5 PO tous les dix vivres reçus jusqu’à 10 PO. Le budget partagé initial est de 400 PO, sans recharge automatique. La marge réalisée utilise le coût historique du lot.
