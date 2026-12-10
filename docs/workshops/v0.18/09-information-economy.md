# v0.18 — Atelier 09 : Économie de l'information

**Nouvelle présentation détaillée**, rédigée maintenant sur la base de la validation globale ; jamais présentée auparavant sous cette forme. Exemples et laboratoires pédagogiques, non exécutés ; les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/INFORMATION_ECONOMY.md) · [Spécification](../../specs/V0.18.md).

## I. Vendre une information n'est pas vendre la vérité
Un navigateur revient avec une carte. Un marchand cherche des prix fiables. Une administration souhaite un rapport. Une information peut être utile sans être unique, exacte sans être récente, et authentique sans contenir une affirmation vraie. La v0.18 doit permettre l'échange de contenus en réutilisant marchés et contrats v0.14, connaissances v0.15, preuves et droits v0.17.
| Objet échangé | Effet |
| --- | --- |
| Original physique | Transfert explicite du titre/garde |
| Copie | Nouvel exemplaire identifié lié aux mêmes sources |
| Renseignement oral | Transmission d'une assertion, sans création d'objet physique |
| Licence | Droits d'utilisation ou de partage selon engagement |
| Prestation de recherche | Activité et résultat selon contrat |
L'information est non rivale dans sa connaissance ; son support matériel peut être rival. Le vendeur ne perd pas automatiquement son souvenir après vente. Une licence exclusive n'empêche pas physiquement une découverte indépendante ; elle limite seulement les usages contractuels applicables.

## II. Valeur, offre et confidentialité
La valeur dépend du besoin réel de l'acheteur, de ses connaissances, des alternatives, de la fraîcheur, de la précision, de la confiance et des droits proposés. Aucun prix universel d'une carte ou rumeur, aucune garantie d'acheteur. Un acheteur peut posséder déjà le renseignement, ou préférer l'acquérir par sa propre exploration.
Une offre présente des métadonnées autorisées : type, zone approximative si divulgable, date, précision, origine déclarée et conditions. Un échantillon peut être fourni si permis. Ne pas révéler le contenu confidentiel complet avant transaction ; le moteur ne fournit pas à l'acheteur la vérité interne pour calculer son offre.
Les copies physiques prennent temps et supports selon règles reçues ; chaque copie a ID, référence originale, contenu/version et provenance. Une copie non autorisée peut constituer manquement, évalué selon droit applicable ; pas de suppression magique de documents ou souvenirs. Les droits de licence portent bénéficiaire, usage, partage/revente, durée, obligations et exceptions.

## III. Transaction, qualité et recours
Échange local garanti : vérifier fonds, accès et contenu, réaliser transfert atomique selon contrat ; échange distant : réservations, envoi réel, preuve de remise, attribution et règlement par étapes. Un contrat doit expliciter ce qui est garanti (exemplaire authentique, précision minimale, rapport effectivement réalisé, etc.). Une affirmation erronée n'est pas automatiquement frauduleuse ; distinguer erreur sincère, défaut de conformité, responsabilité et connaissance. Corrections/rétractations suivent réseau de courrier ; remboursement ou indemnisation par opérations réelles, pas d'effacement du passé.
Réutiliser offres publiques/privées, droits, mandats et financement communs. Ne pas créer de monnaie d'information ni d'expérience par achat/revente circulaire. La vente d'un même contenu à plusieurs acheteurs peut être légitime si non exclusive ; elle ne constitue pas plusieurs observations indépendantes. Les missions à résolution unique restent plafonnées.

## IV. Laboratoires
### L1 — Valeur contextuelle
Rapport proposé 80 PO, acheteur A possède budget 100 et besoin 90/100, B budget 50 et besoin 20/100. Modèle pédagogique de disposition à payer : plafond = min(budget, valeur estimée × confiance × fraîcheur × pertinence). Si valeur estimée 200, confiance .8, fraîcheur .75, pertinence .9, plafond brut 108, limité à 100 pour A. Varier budget, confiance, fraîcheur, alternatives, pertinence, droits ; aucun prix imposé, aucune fonction validée. B peut refuser malgré contenu exact. Afficher facteurs et préconditions.
### L2 — Original, copie, connaissance
Un document original D1, propriétaire A, une source racine R. A vend une copie D2 à B, conserve D1 et souvenir ; supports 2, racines 1, acteurs informés selon lecture. Varier original/copie/oral, droits, coût support et temps ; si vente original, titre et garde transférés, D1 unique. Afficher supports, titulaires, accès, racines et connaissance. Aucun bonus de découverte personnelle.
### L3 — Licence et revente
Licence à B jusqu'à J30 autorise usage personnel, interdit revente selon contrat. À J31 droit expiré, B conserve souvenir ; toute opération de revente doit être qualifiée selon version/clauses applicables. C découvre indépendamment le même fait : aucune violation automatique de licence B. Varier durée, permission, source indépendante ou copie ; afficher droit applicable et acte distincts, pas de verdict automatique.
### L4 — Vente distante et litige
Prix 100 PO réservés, courrier 10 PO payé selon accord, rapport remis à J5 ; paiement 60 puis 40 dû. Rapport contesté sur précision ; recours peut confirmer ou créer restitution/indemnité selon décision, sans annuler physiquement réception. Varier garantie, remise, conformité, paiement, recours ; vérifier total, réservations, garde et provenance, aucun second paiement après reprise.

## V. Interfaces et laboratoire
Marché : métadonnées, date, type de support, conditions de licence, prix et garantie connus. Fiche document : contenu autorisé, provenance accessible, copies et droits ; carnet sépare possession et connaissance. Vendeur : créer offre sans révéler secret, fixer conditions, visualiser fonds et engagements. Inspecteur LAB : graphe de contenus/sources/exemplaires, titres/gardes, licences, transactions, valeurs estimées, litiges et corrections. Tester revente, copie, échange oral, défaut de paiement, correction tardive et tentative de fuite par métadonnées.

## VI. Arbitrages proposés sous validation globale
- Marché commun, valeur contextuelle et aucune rémunération automatique.
- Original/copie/connaissance/licence séparés ; provenance conservée et droits contractuels explicites.
- Métadonnées autorisées sans divulgation prématurée ; confidentialité selon droits, aucun accès omniscient.
- Échange garanti local atomique, distant temporel ; garanties et recours réels, erreur non fraude automatique.
- Pas de récompense circulaire gratuite ni de corroboration par copies ; licences simples, renseignement spécialisé avancé reporté.

## VII. Recette
| Cas | Résultat |
| --- | --- |
| Carte sans acheteur | Revenu nul |
| Acheteur déjà informé | Refus possible |
| Vente original | Titre/garde réellement transférés |
| Copie | ID distinct, source commune |
| Échange oral | Aucun support créé |
| Licence expirée | Souvenir conservé |
| Découverte indépendante | Pas de violation automatique |
| Offre confidentielle | Métadonnées filtrées |
| Échange local interrompu | Aucun effet partiel non prévu |
| Échange distant impayé | Dette persistante |
| Correction après vente | Historique et recours |
| Reprise après paiement | Aucun versement double |


## Référentiel consolidé reproduit intégralement

# Économie de l'information — v0.18

Validation globale atelier 9 ; approfondissements proposés.
I1. Offre de vente de document, copie, renseignement, licence ou prestation de recherche distincte d'un fait réel. Valeur selon besoin, rareté perçue, fraîcheur, précision, confiance, droits et alternatives, pas prix universel ni acheteur automatique.
I2. Décrire contenu sans divulguer intégralement le secret avant transaction ; échantillon ou métadonnées autorisées, source éventuellement confidentielle selon règles. Acheteur décide sur connaissances accessibles, pas vérité interne.
I3. Vente d'original transfère titre/garde par opérations communes ; copie crée exemplaire identifié lié à provenance, coût et temps si support physique. Communication orale transmet assertion sans créer objet. Information non rivale distincte du support rival, pas de retrait magique des souvenirs du vendeur.
I4. Licence simple définit bénéficiaire, usage, partage/revente, durée et obligations ; exclusivité contractuelle n'interdit pas matériellement observation indépendante ni ne supprime copies antérieures. Violation examinée par règles v0.17, confidentialité non garantie par moteur omniscient.
I5. Paiement et livraison de contenu atomiques pour échange local garanti, étapes et preuve pour livraison distante ; réservation et impayés communs. Information erronée ne déclenche pas automatiquement fraude : garanties de contenu, responsabilité, contestation et remboursement explicite selon contrat.
I6. Prévenir achat/revente circulaire pour récompense fictive, dédupliquer source et objectif, pas d'XP gratuite ; marché public/privé commun, offres connues datées. Réseau spécialisé de renseignement et licences complexes ultérieurs.

Statut : conception non implémentée. Détails nouveaux délégués, à éprouver en recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md).


## Limites
Aucun test de moteur exécuté. Laboratoires à reproduire, non interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
