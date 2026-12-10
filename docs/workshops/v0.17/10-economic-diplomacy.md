# v0.17 — Atelier 10 : Relations commerciales, douanes et embargos

**Statut : reprise détaillée des présentations visibles, sans transcription mot à mot**. Le référentiel Git est reproduit exactement ; il reste une synthèse. La liste de validation accessible sera conservée séparément dans le dossier validations (si présente, voir l'index). [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/ECONOMIC_DIPLOMACY.md) · [Spécification](../../specs/V0.17.md).

## Intention et situation
Boisvert et Rochefer sont interdépendants ; Rochefer limite ses exportations métalliques, les acteurs peuvent chercher des fournisseurs alternatifs. Port-Libre reste protégé.

## Mécanismes, discussion et arbitrages
Économie unique, patrimoine public/privé distinct, traités commerciaux réels, droits par origine et assiette, transit, quotas/licences, embargo juridique distinct de blocage. Réserves physiques, contrebande contextualisée, marché parallèle même inventaire, recel et droits tiers, aucune variation imposée des prix.

## Laboratoires
Laboratoires du chat (reprise des paramètres initiaux, maquettes pédagogiques) :
- Douane : achat 800 PO, transport 120, taux ordinaire 15 %, préférentiel 5 %, revente 1100. Droits 120/40, résultats 60/140. Varier valeurs, origine admissible et validité accord.
- Embargo : demande 100/j, production 30, imports 70 réduits de 80 %, alternatif 15, réserve 200. Flux 59, déficit 41, autonomie 4,88 j. Tracer max(0,200−41×j), horizon 30 j. Réduction est hypothèse, non conséquence automatique.
- Fiscalité : volume 15000, taux 5 % ->750 ; nouveau taux 15 %, trafic −50 % ->7500×.15=1125. Varier réaction, pas d'élasticité validée.
- Marché parallèle : demande solvable 120, offre légale 40, parallèle 25 ->25 échanges possibles, 55 non satisfaits, sous hypothèse priorité légale. Pas de stocks gratuits.
- Transaction : propriété contestée, autorisation requise absente, acheteur informé ; afficher qualification commerciale, situation patrimoniale et connaissance séparées, aucun verdict automatique.

## Scénarios de recette
Traité ne crée pas stock ; préférence non applicable si origine inadmissible ; droit impayé pas recette ; double contrôle sans double taxe ; embargo sans flux aucun effet matériel ; stock épuisé pas création ; offre privée non illégale ; revente conserve revendication ; levée sans reset ; joueur indépendant et replay.

## Référentiel validé conservé intégralement

# Commerce institutionnel et contrebande — atelier 10
Validé : économie unique, clauses réelles, droits selon biens/origine/accords, origine simple persistante, embargos juridiques contextualisés, stocks stratégiques physiques, réseaux parallèles communs, droits contestés persistants, crises et adaptations émergentes, périmètre douanier simple.
- J1. Patrimoine public distinct de l'économie territoriale et stocks privés ; spécialisation géographique, dépendances réelles, coopération malgré rivalités ; puissance multidimensionnelle. Accords bilatéraux/multilatéraux avec clauses préférentielles, exemptions, accès et engagements réels ; permission distincte d'obligation ; pas de fusion, marchandises créées ni contrainte privée implicite. Versions, rupture et engagements antérieurs.
- J2. Valeur déclarée/estimée/contractuelle/payée distinctes ; assiette, taux, bénéficiaire, périmètre, fait générateur unique. Origine productive/provenance immédiate/propriétaire/lieu distincts ; lots persistants, transformation avancée reportée. Import/export/transit/circulation intérieure, exemptions simples, déclaration/contrôle/liquidation/paiement distincts ; pas de double taxe ni recette avant encaissement. Contrôles réels, coûts/délais et connaissance limitée.
- J3. Licences, quotas, restrictions, embargos ciblés unilatéraux ou coordonnés, exceptions et transitions ; ni guerre ni fermeture physique automatique, portée locale, règles historiques, connaissance différée ; contrats en cours traités. Effets sur stocks/flux/demande/prix/production/emploi, jamais variation imposée ; substitution, diversification, crises et effets sur émetteur ; levée sans reset.
- J4. Réserves stratégiques réelles, acquisition, stockage, rotation, coûts, distribution et droits ; pas de création en crise. Dépendances par ressource, alternatives réelles.
- J5. Contrebande qualification contextuelle d'une activité, nature du bien distincte ; marchés public/professionnel/privé/informel/clandestin avec même inventaire, connaissance et accès ; confidentialité non illégalité ; émergence/disparition sans quotas ni multiplicateur de profit. Recel distinct, droits tiers et provenance conservés, acheteur possiblement mal informé, responsabilité selon actes et connaissances ; régularisation, saisie et recours communs.
- J6. Arbitrages économiques selon coûts, risques, valeurs, capacités et engagements ; diplomatie par événements connus, négociation et levée progressive ; joueur indépendant ou responsable, politiques de conformité délégables ; Port-Libre et invariants maintenus. Laboratoire flux, dépendances, provenance, fiscalité, restrictions et comparaisons multi-graines ; assurance/finance/logistique avancées futures.

Statut : conception validée, non livrée. Synthèse normative thématique ; voir [référentiel v0.17](INSTITUTIONAL_WORLD.md) et [spécification](../specs/V0.17.md). Mêmes règles joueur/PNJ hors protections explicites, persistance, déterminisme, inspection et expériences isolées auditées.


## Limites
Aucun test exécuté. Les maquettes sont pédagogiques et les reconstitutions ne valent pas transcription originale ; la spec et les arbitrages validés priment.
