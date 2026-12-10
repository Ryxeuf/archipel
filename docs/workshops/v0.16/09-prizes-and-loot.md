# v0.16 — Atelier 09 : Prises, butin et partage

**Archive reconstituée et enrichie**, pas transcription intégrale. Le référentiel Git est reproduit exactement ; il s'agit lui-même d'une synthèse thématique, non de la liste complète d'origine. Les laboratoires et situations sont reconstitués ou nouveaux. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/PRIZES_AND_LOOT.md) · [Spécification](../../specs/V0.16.md) · [Plan de recette](../../specs/V0.16_TEST_PLAN.md).

## Intention et situation
Après une confrontation, un navire contient des marchandises de plusieurs propriétaires et une partie fait l'objet d'une revendication.

## Mécanismes, discussion et arbitrages
Prise matérielle, garde, contrôle, titre et droits distincts ; transfert réel, équipage de prise, navires persistants, contrats salaires/parts/bonus, net distribuable par défaut. Pas de limite arbitraire de propriété ni de flotte avancée automatique.

## Laboratoire à reproduire
Recettes encaissées 600 PO, coûts contractuellement déductibles 150, net 450. Partage de fixture 50/30/20 % ->225/135/90. Varier recettes, coûts, parts et biens contestés ; afficher estimation distincte de recettes et paiements effectifs. Les droits tiers restent hors partage sans décision applicable.

## Scénarios de recette
Cargaison tiers non automatiquement appropriée ; capture ne réinitialise navire ; partage exact ; paiement après sauvegarde non doublé ; revendication survit revente ; détenu conserve droit acquis.

## Référentiel validé conservé intégralement

# Butin, prises et rémunération — atelier v0.16 n°9

Statut : conception validée le 9 décembre 2026 ; non implémentée. 70 principes recensés dans l'atelier. Synthèse normative regroupée par thème (pas transcription mot à mot). Les arbitrages de périmètre priment sur les propositions antérieures. Voir [spécification](../specs/V0.16.md) et [recette](../specs/V0.16_TEST_PLAN.md).

## 1. Règles et conséquences

Butin préexistant, aucun gain de victoire créé. Acquisition commune commerce/accord/prise/saisie/récupération/restitution. Propriété/possession/garde/localisation/revendication/contrôle distincts ; prise ne confère pas titre automatiquement, droits contestés persistants, juridictions extensibles. Provenance par lots et durable individualisé, fusion/fractionnement sans effacement, réalité distincte de connaissance.

## 2. Règles et conséquences

Récupération physique temporelle via liaisons, réservations de biens/personnel/capacité ; interruption conserve état, transport limité. Sélection, usage, installation, stockage, vente, distribution, restitution ; valeur estimée/usage/comptable/prix réalisé distincts, patrimoine non liquidité. Marchés v0.14 et acheteur réel, aucun débouché garanti ; receleurs progressifs.

## 3. Règles et conséquences

Capture navire conserve id/état/équipements/cargaison/histoire, contrôle distinct de propriété ; occupants et loyauté non transférés, recrutement volontaire. Équipage de prise réellement transféré, capacité origine réévaluée, exploitation selon navigabilité et personnel. Conserver/remorquer/vendre/restituer/abandonner/démanteler, démantèlement réel. Possession multiple sans plafond arbitraire, exploitation distincte, flottes progressives. Épaves même moteur, contenu non renouvelé, droits conservés ; documents et connaissance distincts.

## 4. Règles et conséquences

Rémunération contractuelle non par classe, salaire/primes/parts/indemnités/nature combinables, droit expédition distinct capital ; conditions avant résultat, consentement, parts négociées. Butin brut/recettes/net distincts, déductions contractuelles, exploitation vs investissement, réserve collective, armateur/capitaine/équipage/investisseurs distincts. Nature avec valeur convenue et transfert réel ; contributions non offensives reconnues, pas dernier coup. Droits acquis blessés/absents/captifs conservés, impayés persistants, modifications non rétroactives, litiges relationnels.

## 5. Règles et conséquences

Registre expédition et paiements effectifs ; rentabilité variable, évaluation multi-expéditions/reconversion, effets régionaux réels, récompenses financées, anti-duplication, politiques déléguées, mêmes règles PNJ, UI et sauvegarde, labo/audit, extensions progressives.

## 6. Arbitrages

Arbitrages : possession/propriété contestée distinctes ; contrat hybride ; résultat net distribuable par défaut avec alternatives ; possession multiple, équipage de prise et retour au port, flotte complète reportée.

## 7. Contrats et réalisation

Contrats : Lot(provenance, quantité, lieu, titre, garde), Revendication, RegistreExpédition, ContratParticipation(version, bénéficiaires, poids, base, charges, réserve), DroitDistribution et Paiement(id unique). Net = recettes encaissées moins charges contractuelles (sans double déduction), réserve sur positif, distribution bornée par fonds libres ; reliquat dû persistant. Arrondis entiers déterministes, aucun actif évalué converti en PO fictifs. Démantèlement simple via recette, titres contestés non automatiquement blanchis.


## Limites
Les présentations et checklists intégrales originales n'ont pas été retrouvées. Aucun test exécuté ; les valeurs d'exemple ne sont pas des barèmes validés. Les arbitrages existants priment.
