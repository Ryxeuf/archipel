# v0.17 — Atelier 05 : Lois, infractions et responsabilités

**Statut : reconstitution enrichie à partir du référentiel et des validations accessibles**. Le référentiel Git est reproduit exactement ; il reste une synthèse. La liste de validation accessible sera conservée séparément dans le dossier validations (si présente, voir l'index). [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/LAWS_AND_RESPONSIBILITY.md) · [Spécification](../../specs/V0.17.md).

## Intention et situation
Une transaction de fer est autorisée dans une juridiction et interdite dans une autre ; une nouvelle loi entre en vigueur après l'acte.

## Mécanismes, discussion et arbitrages
Invariants > lois locales, code générique structuré versionné ; publication/vigueur/connaissance/opposabilité distinctes ; acte, qualification, détection, accusation, jugement et sanction séparés. Responsabilités selon actes, mandats, obligations, intentions et circonstances accessibles ; conflits persistants.

## Laboratoires
Loi A v1 autorise à J10 ; v2 interdit à J12 ; acte J11 évalué avec v1. Juridiction B exige licence à J11 : qualification concurrente possible. Varier lieu/date/autorisation/connaissance et capacité d'agir ; afficher règles applicables, qualification interne et dossier connu distincts. Amende 50 due, 20 payés : 30 impayés, 20 recettes.

## Scénarios de recette
Aucune rétroactivité ordinaire ; ignorance non immunité universelle ; omission sans obligation/capacité non responsable selon règle ; accusation non culpabilité ; pas de confiscation automatique ; conflits non résolus conservés.

## Référentiel validé conservé intégralement

# Lois et responsabilités — atelier 5
Validé : moteur générique structuré local ; lois initiales et modifications autorisées ; historique/non-rétroactivité ordinaire ; publicité/connaissance/opposabilité distinctes ; transgression matériellement possible ; responsabilité individuelle et organisationnelle ; conflits de juridiction explicites ; qualification et obligations simples.
- E1. Invariants moteur et protections de jouabilité supérieurs aux lois locales et contrats ; règles initiales puis décisions autorisées. Catalogue d'activités/événements, conditions, permission/interdiction/obligation/exemption, conséquences, auteur, compétence, périmètre, dates ; texte narratif distinct de définition exécutable. Publication, vigueur, suspension, abrogation, versions et dispositions transitoires.
- E2. Évaluation à date de l'acte ; connaissances acquises, opposabilité selon règle, ignorance non impunité universelle. Avertissements connus. Acte réel, qualification, détection, accusation, décision, sanction distincts ; qualification contextuelle concurrente ; transgression possible hors protection explicite ; rupture contractuelle, interne, institutionnelle distinctes.
- E3. Pas de détection omnisciente, dossier sur renseignements, accusation contestable sans culpabilité automatique. Auteur, commanditaire, représentant, participant, organisation ; attribution par acte, mandat et obligation, ordre interne valide non garantie de légalité ; responsabilité conjointe si conditions ; intention/erreur/accident/contrainte/omission, omission avec obligation et capacité ; aucune lecture des intentions privées. Justification, atténuation, aggravation, exemption distinctes ; pas de culpabilité collective ni transfert par succession.
- E4. Compétence revendiquée/reconnue/effective ; résolution des conflits par priorités explicites et accords, sinon conflit persistant ; autorisation locale n'annule pas procédure étrangère ; reconnaissance mutuelle limitée ; coopération future.
- E5. Responsabilité civile/patrimoniale, institutionnelle, organisationnelle ; préjudice, gravité et sanction distincts ; obligation avant paiement, confiscation uniquement opération valide, droits tiers conservés, régularisation, réparation distincte de résolution et réhabilitation. Risque réel/perçu ; décision autonome selon valeurs et connaissances ; trajectoire légale viable, tests de plusieurs lois sur même événement, laboratoire.

Statut : conception validée, non livrée. Synthèse normative thématique ; voir [référentiel v0.17](INSTITUTIONAL_WORLD.md) et [spécification](../specs/V0.17.md). Mêmes règles joueur/PNJ hors protections explicites, persistance, déterminisme, inspection et expériences isolées auditées.


## Limites
Aucun test exécuté. Les maquettes sont pédagogiques et les reconstitutions ne valent pas transcription originale ; la spec et les arbitrages validés priment.
