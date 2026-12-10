# v0.17 — Atelier 03 : Diplomatie, alliances et conflits

**Statut : reconstitution enrichie à partir du référentiel et des validations accessibles**. Le référentiel Git est reproduit exactement ; il reste une synthèse. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/DIPLOMACY_AND_CONFLICTS.md) · [Spécification](../../specs/V0.17.md).

## Intention et situation
Deux administrations rivales concluent un accord commercial et envisagent une assistance maritime limitée.

## Mécanismes, discussion et arbitrages
Relations asymétriques et engagements distincts ; objectifs et intérêts réels ; traités à clauses versionnées, messages différés, représentants habilités, assistance conditionnelle. Guerre déclarée simple et paix par objectifs, aucun seuil automatique ni camps obligatoires.

## Laboratoires
Traité v1 : A promet 100 bois, B finance 400 PO, acceptations A/B. Contre-proposition v2 : 80 bois ; ancienne acceptation ne vaut pas pour v2. Varier fonds, ressources, autorisation et délais message ; afficher proposition, accord valide, obligations et exécution. Assistance n'est pas automatique si aucun navire disponible.

## Scénarios de recette
Rivalité compatible commerce ; version ancienne non signée ; absence de fonds ne crée pas marchandises ; alliance ne déclenche pas guerre universelle ; cessez-le-feu conserve pertes ; message distant non instantané.

## Référentiel validé conservé intégralement

# Diplomatie et conflits — atelier 3
Validé : relations multidimensionnelles asymétriques distinctes des accords ; messages structurés et délais ; traités à clauses bilatéraux/multilatéraux simples ; assistance conditionnelle ; conflits émergents et décisions explicites ; guerre déclarée simple et combat maritime existant ; résolution par objectifs et accords.
- C1. Appréciations, intérêts, engagements, statuts distincts ; objectifs collectifs multiples, temporaires/permanents, publics/privés ; interdépendances, valeurs et objectifs concrets distincts, pas de camps figés. Coopération malgré rivalité.
- C2. Représentants habilités ; négocier, transmettre, décider et conclure distincts ; mandats objet/durée/budget/droits ; message émis/transmis/reçu/examiné, relais locaux ; aucun partage universel instantané. Confidentialité.
- C3. Traité générique versionné : clauses vérifiables, proposition, contre-proposition distincte, acceptations, entrée en vigueur, exécution, suspension, révision, expiration, renouvellement, rupture ; pas de modification unilatérale après acceptation. Contreparties réelles, réservations, obligations impayées ; autonomie des parties et patrimoines distincts. Aucun prix universel d'un accord.
- C4. Alliances commerciales/logistiques/défensives/offensives/institutionnelles, neutralité contextuelle, coalitions temporaires. Assistance selon clause, événement, capacité réelle ; aucune propagation automatique des hostilités ou opinions.
- C5. Griefs persistants, attribution selon actes et mandats, accusation distincte de réalité ; incident individuel non synonyme de guerre. Escalade/désescalade choisies, excuses, restitutions, compensation, médiation ; rivalité, différend, incident, hostilités limitées, guerre distincts.
- C6. Conflit persistant à objectifs par partie, mobilisations réelles, combat v0.16 ; adhésion non participation automatique, aucun fonds généré ; pertes humaines/matérielles/économiques réelles, fatigue de guerre dérivée sans malus indépendant. Paix/cessez-le-feu sans vainqueur obligatoire, obligations et pertes conservées. Pas de quotas ; joueur représentant ou indépendant ; mandats hors absence, missions financées, historique et laboratoire.

Statut : conception validée, non livrée. Synthèse normative thématique ; voir [référentiel v0.17](INSTITUTIONAL_WORLD.md) et [spécification](../specs/V0.17.md). Mêmes règles joueur/PNJ hors protections explicites, persistance, déterminisme, inspection et expériences isolées auditées.


## Limites
Aucun test exécuté. Les maquettes sont pédagogiques et les reconstitutions ne valent pas transcription originale ; la spec et les arbitrages validés priment.
