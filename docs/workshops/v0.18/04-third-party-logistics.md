# v0.18 — Atelier 04 : Transport et logistique pour tiers

**Statut : nouvelle présentation détaillée, rédigée maintenant sur la base de la validation globale ; jamais présentée auparavant sous cette forme**. Les exemples et laboratoires sont pédagogiques, non exécutés. Les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/THIRD_PARTY_LOGISTICS.md) · [Spécification](../../specs/V0.18.md).

## I. Un fret n'est pas la propriété du transporteur
Une compagnie de Rochefer souhaite transférer son fer vers un atelier de Boisvert. Elle peut acheter le service à un capitaine sans vendre le fer. Le navire devient un outil de travail ; le contrat répartit responsabilités, délais, destination, garde, remise et rémunération. Réutiliser patrimoine v0.14, capacités v0.15, navigation et prises v0.16, droit/contrats v0.17.

| Rôle | Exemple |
| --- | --- |
| Propriétaire | Compagnie de Rochefer |
| Expéditeur | Responsable d'entrepôt habilité |
| Transporteur | Capitaine indépendant |
| Gardien | Navire pendant trajet |
| Destinataire | Atelier ou représentant |
| Payeur | Compagnie ou tiers selon contrat |

Titre, garde, lieu, quantité, provenance et droits de tiers sont distincts. La prise en charge ne légalise pas un bien contesté. Un contrat de fourniture peut transférer le titre au moment défini par accord ; un transport simple ne le fait pas automatiquement.

## II. Préparation et capacité
Avant engagement : lot existant ou approvisionnement prévu explicitement, volume/masse selon capacités reçues, compatibilités, accès, équipage, moyens de manutention, segments, dates, réservations et délais. La réservation d'une capacité future n'est pas un chargement ; une modification de navire peut rendre l'engagement impossible, déclenchant réévaluation. Un transporteur ne peut pas promettre deux cargaisons incompatibles sur le même segment. La v0.19 affinera volumes, emplacements et stabilité sans invalider ce contrat.
Une route A -> B -> C peut réutiliser la capacité après déchargement à B. Réserver par segment et période, sans créer une cale indépendante du moteur. Ne jamais supposer que la date prévue est certaine ; au chargement, revalider capacité effective.

## III. Exécution
Contrat accepté -> rendez-vous -> prise en charge avec inventaire/récépissé -> transport réel -> remise au destinataire autorisé -> preuve -> réception -> attribution/paiement. Les étapes peuvent être fractionnées ; un lot de 40 devient deux sous-lots de 20 avec références de parenté. Aucun bien ajouté au port par simple arrivée du capitaine. Un dépôt intermédiaire mobilise capacité d'entrepôt et garde réelle. Sous-traitance et changement de destination seulement selon accord et mandat, chaque transfert historisé.
Retard, météo, avarie, perte, saisie, fermeture portuaire, refus de remise ou destinataire absent : état réel conservé, message transmis, plan adapté. Déposer, attendre, retourner ou renégocier selon clauses ; aucun retour magique. Responsabilité distincte du fait de perte, selon contrat et droit.

## IV. Laboratoires
### L1 — Capacité par segment
Navire capacité 50 unités simplifiées. A->B réservation 40, B->C réservation 0 ; proposition A->C 20 incompatible sur A->B (60>50). Proposition B->C 40 possible si A->B déchargé et autres préconditions. Varier capacité 10–100, quantités et segments, stock personnel/consommables occupant cale. Afficher utilisation par segment, capacité libre, motif et incertitude sur dates ; revalider départ après avarie.
### L2 — Garde et livraison partielle
Lot 40 au dépôt du propriétaire ; 40 chargés -> dépôt 0, garde navire 40, titre inchangé. Remise 20 au destinataire -> garde navire 20, destination 20. Si 5 sont perdus via événement métier autorisé : navire 15, destination 20, perte enregistrée 5, total historique 40. Varier livré 0–40, perdu 0–reste, destination accessible et consentement. Afficher quantité présente, réservée, livrée, perdue et provenance. Ne jamais créditer un résultat fictif.
### L3 — Rentabilité et relais
Fret rémunéré 180 PO, coûts directs 70, dépôt 20, sous-traitance 40 -> résultat 50 si paiement intégral. Varier frais, durée, risque, sous-traitance autorisée, paiement. Un relais accepté transfère garde mais pas titre ; comparer trajet direct et relais selon coût/délai/capacité. Si relais absent, conserver lot et obligation, pas livraison instantanée.
### L4 — Contrat récurrent
Transport hebdomadaire jusqu'à 30 unités selon stock réel. Semaine 1 : stock 25 ->25 admissibles ; semaine 2 : 0 -> aucun cargo créé ; semaine 3 : 40 ->30 max, reste 10. Vérifier que paiement dépend prestation/effort prévu et non calendrier seul.

## V. Interface et laboratoire
Fiche fret : propriétaire, gardien, lot, quantités, origine, destination, créneaux, capacité réservée, poids/volume si implémentés, conditions, incidents et récépissés. Carte montre uniquement routes et lieux connus. Commanditaire suit dernier statut reçu, non position omnisciente. Transporteur peut gérer plusieurs engagements compatibles. Inspecteur LAB : chronologie des transferts, garde unique, usage par segment, capacité réelle vs promise, retards, pertes, coûts et droits. Expériences sur fork : avarie, fermeture de port, absence destinataire, sous-traitance refusée, sauvegarde à la remise.

## VI. Arbitrages proposés sous validation globale
- Transport distinct de vente ; titre/garde/lieu/provenance séparés.
- Capacité réservée par segment, vérification réelle à chargement ; quantités prévues/embarquées/livrées distinctes.
- Remise réelle, partiels selon clause, dépôt et relais physiques ; responsabilités contextualisées.
- Retard/perte/refus persistants, retour ou réorientation autorisée ; pas de téléportation.
- Sous-traitance et contrats récurrents simples ; passagers avancés, assurance et optimisation de flotte reportés.

## VII. Recette
| Cas | Résultat |
| --- | --- |
| Chargement transport simple | Titre inchangé |
| Deux fret incompatibles | Réservation refusée sans effet partiel |
| Déchargement segment | Capacité libérée après effet réel |
| Remise partielle | Garde et quantités conservées |
| Lot fractionné | Provenance commune conservée |
| Relais absent | Lot reste sous garde autorisée |
| Destination inaccessible | Attente/dépôt/retour selon clause |
| Sous-traitance non autorisée | Refus explicable |
| Perte réelle | Événement et responsabilité distincts |
| Reprise pendant remise | Aucun transfert double |
| Contrat périodique sans stock | Aucun cargo gratuit |


## Référentiel consolidé reproduit intégralement

# Transport pour tiers — v0.18

Validation globale atelier 4 : approfondissements proposés.
D1. Contrat de transport distingue propriétaire, expéditeur, transporteur, destinataire, gardien, payeur, lot et droits ; aucun transfert de propriété par simple chargement. Origine et revendications conservées.
D2. Réserver capacité réelle à l'acceptation selon segment et période, sans dépasser capacité effective ; vérifier chargement, compatibilité, équipage, accès, temps et emplacement. Quantité réservée distincte de quantité embarquée et livrée ; transport multi-escales simple.
D3. Prise en charge par opération atomique, inventaire et garde, récépissé structuré ; navigation et escales communes, transfert réel au destinataire autorisé, preuve datée. Livraison partielle si clause, lots fractionnés sans duplication ni perte de provenance.
D4. Retard, avarie, perte, saisie, refus ou destination inaccessible : état réel conservé, notification et réévaluation selon mandat ; retour, dépôt autorisé ou nouvelle destination par accord, pas de téléportation ni restitution fictive. Responsabilités selon droit et contrat, pas de faute automatique du transporteur.
D5. Sous-traitance/relai uniquement si mandat et accord, transmission de garde et contrat distincts ; capacité cumulée et frais bornés. Dépôt intermédiaire utilise entrepôt existant, non stockage infini.
D6. Contrat régulier à échéances et besoins réels, pas de cargaison générée par calendrier ; joueur armateur ou prestataire, PNJ concurrents. Passagers avancés, optimisation flotte et assurance ultérieures.

Statut : conception non implémentée. Les détails nouveaux sont des choix de conception délégués, à vérifier lors de la recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md). Invariants communs, déterminisme, persistance, joueur/PNJ et laboratoire applicables.


## Limites
Aucun test de moteur exécuté. Les laboratoires décrivent des calculs et contrôles à reproduire, non des résultats de simulation ni des interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
