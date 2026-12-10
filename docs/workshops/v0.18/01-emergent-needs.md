# v0.18 — Atelier 01 : Besoins, opportunités et missions émergentes

**Statut : reprise détaillée de la présentation visible dans le chat, adaptée à Markdown ; pas une transcription intégrale**. Les exemples et laboratoires sont pédagogiques, non exécutés. Les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/EMERGENT_NEEDS.md) · [Spécification](../../specs/V0.18.md).

## I. Vision et réutilisation
Les missions ne créent pas une raison d'agir : elles rendent accessible une raison d'agir qui existe déjà dans le monde. Le chantier de Boisvert manque de bois pour une production effective ; un PNJ peut répondre avant le joueur. La prospérité peut aussi générer une expédition financée par curiosité. Aucun quota, classe, moteur de quêtes parallèle ni priorité universelle du joueur.

| Concept | Exemple |
| --- | --- |
| Besoin réel | Stock insuffisant |
| Besoin perçu | Responsable anticipe une pénurie |
| Aspiration | Devenir explorateur |
| Objectif | Construire un navire |
| Opportunité | Forêt découverte |
| Offre | Recherche d'un fournisseur |
| Mission | Livrer 40 bois |
| Contrat | Livraison contre 420 PO |
| Activité | Transport effectif |

v0.14 fournit économie et financement ; v0.15 objectifs et décisions ; v0.16 exploration et assistance ; v0.17 commissions et preuves. Génération : état réel -> perception -> objectif -> alternatives -> résolution autonome, publication, report ou abandon.

## II. Origines et alternatives
Besoins économiques (stocks, débouchés, transport, réparation, personnel, prospection), humains (formation, soins, emploi, retour, coopération, recherche), institutionnels (escorte, enquête, carte, médiation, courrier) et aspirations. Besoin ponctuel, récurrent ou préventif, individuel ou collectif, financé ou non. Réévaluer selon stocks utilisables, réservations, échéances et approvisionnements attendus ; une livraison attendue n'est pas reçue. Achat local, fournisseur, moyens propres, production, partenaire, commission, report, abandon sont des candidats ; pas de hiérarchie universelle.

## III. Laboratoires de la présentation (valeurs et calculs pédagogiques)
### L1. Besoin prévisionnel
Entrées : stock 30 (0–200, pas 5), consommation 10/j (1–30), livraisons attendues 20 (0–150, pas 5), horizon 7 j (1–30). Besoin=70 ; couverture attendue=50 ; manque=20 ; autonomie du stock actuel=3 j. Calcul max(0,horizon×consommation−stock−attendu). Barre stock/attendu/manque. Hypothèse flux constants, livraison pendant l'horizon ; la spec exige projection par dates et réservations pour les ruptures intermédiaires.
### L2. Décision de publication
Entrées : budget 500 (0–2000, pas 25), prix unitaire 8 (1–30), transport 100 (0–500, pas 25), marché local non disponible, fournisseur extérieur identifié, pas de contrat supplémentaire, pas de moyens propres. Coût biens 160, externalisation 260. Si manque nul : aucune commande ; si contrat supplémentaire couvre déjà : suivi ; si marché accessible et fonds : achat ; si moyens propres, fournisseur et fonds : étudier autonome ; si fournisseur et fonds couvrent coût : commission ; sinon recherche fournisseur ou besoin non financé. Arbre illustratif et non priorité imposée ; si manque nul, coût total affiché zéro.
### L3. Priorisation
Urgence 65, impact 80, confiance 90, importance 60, chacune 0–100 par pas 5. U=.35×urgence+.35×impact+.15×confiance+.15×importance=73,25. Varier chaque dimension, afficher U et préconditions séparément ; aucune mission automatique au seuil. Pondérations non validées.
### L4. Couverture et récurrence
Besoin 100 : 30 déjà commandés, 40 couverts par mission acceptée, reste 30. Redondance volontaire autorisée seulement explicitée et financée. Série fictive de stock vivres (J0..J18 par 2j) : 100,80,60,40,110,90,70,50,30,100 ; cible 60. Les commandes dépendent des prévisions, pas d'un renouvellement quotidien automatique.

## IV. Objectifs et contrats
Exemple MIS-0042 : livrer 40 bois au chantier de Boisvert avant J42, 420 PO réservés, contrat exclusif, livraison partielle selon clauses, origine sans restriction supplémentaire. Vérifier transfert réel vers stock admissible ; méthode libre. Types génériques : transfert, production, observation, exploration, assistance, protection, réparation, négociation, investigation, formation. Un rapport négatif peut satisfaire une obligation d'effort. Dépendances réelles : obtenir bois/fer, produire planches/ferrures, construire le navire ; plusieurs prestataires possibles, pas de suite imposée. Expiration offre n'efface pas besoin ni droits acquis, révision avec consentement.
Exploration libre : île/épave existantes, carte et découverte persistantes ; vente ultérieure sans acheteur garanti. Missions écrites compatibles, dont Le dernier fanal, mêmes invariants.

## V. Exemple chronologique (fictif)
J31 06h déficit planches ; 08h examen offres ; 10h publication financée ; J32 07h capitaine PNJ accepte ; J34 14h livraison, 16h paiement ; J38 09h construction effective ; J40 11h navire commence commerce. Arrivée du joueur J35 : mission résolue non acceptée, historique accessible seulement si communiqué.

## VI. Interfaces et modèle fonctionnel
Bureau des commissions : offres connues, besoins commerciaux, découvertes, mes demandes. Exemple : bois 40 avant J42/420 PO ; cartographie passage/180 PO ; recherche marin/250 PO. Joueur commanditaire peut financer transport, exploration ou spécialiste selon patrimoine et droits. Concepts Besoin, Évaluation, Objectif, Opportunité, Stratégie, Offre, Commission, Contrat, Contribution, Résolution ; réutiliser modèles communs.
Laboratoire : inspecteurs causes/stratégies/engagements/budget/doublons/dépendances ; 240 besoins fictifs sur 90 j (132 résolus sans commission, 78 avec, 30 non résolus) ; proportions non cibles. Série d'offres J15..90 : 8,12,21,18,12,10 ; résolutions par période 5,10,16,19,16,12. Aucun code ni test de moteur dans cette présentation.

## VII. Recette
Stock suffisant sans mission ; achat ordinaire envisageable ; contrat existant sans doublon ; absence de fonds sans prime créée ; anticipation et retard ; moyens propres ; joueur publie avec droits ; concurrence normale ; PNJ résout ; offre réévaluée avant acceptation ; droits acquis après engagement ; prospection négative admissible ; exploration sans contrat ; découverte invendue ; scénario écrit conforme ; monde prospère sans crise forcée ; simulation sans joueur ; reprise publication sans duplication ; replay ; fork original préservé.


## Référentiel consolidé reproduit intégralement

# Besoins et opportunités — v0.18

Validation individuelle atelier 1 ; onze arbitrages retenus : moteur commun, besoins réels, choix autonome, réévaluation événementielle/périodique, objectifs vérifiables, financement réel, concurrence PNJ/joueur, récurrence réelle, scénarios compatibles, initiative libre, déterminisme.
A1. Besoin réel, besoin perçu, aspiration, objectif, opportunité, offre, mission, contrat et activité distincts. Besoin individuel/collectif/institutionnel, essentiel/facultatif, ponctuel/récurrent/préventif/développement, même sans fonds. Cause et identité persistantes, connaissance datée et incertaine ; aucune connaissance régionale automatique.
A2. Déficit prévisionnel par horizon : stock utilisable après réservations, consommation prévue, engagements et livraisons attendues datées, incertitude et retards ; attendu ≠ reçu. Réévaluation sur événement et calendrier, expiration offre ≠ disparition besoin.
A3. Comparer achat ordinaire, fournisseur, moyens propres, production, coopération, délégation, commission, report/abandon selon coût/délai/risque/valeurs/capacité. Pas d'ordre universel ni de mission automatique. Publication par acteur habilité, public/restreint/privé, bénévolat explicite.
A4. Récompenses réelles monnaie/biens/services/droits détenus ou engagements autorisés, publiques intégralement réservées par défaut, non garanti explicite. Aucun gain gratuit de compétence/réputation. Objectifs quantitatifs/qualitatifs/conditionnels/informationnels, méthode libre sauf contraintes contractuelles, résultats partiels/négatifs admis selon contrat, aucune cible ou preuve créée à acceptation.
A5. Registre causal et couverture des besoins par engagements, concurrence et complémentarité, redondance volontaire explicitée et financée ; pas de doublon involontaire. Satisfaction réelle distincte de droits acquis, révision avec consentement, expiration et annulation selon clauses. Récurrence seulement si besoin renouvelé, chaînes par dépendances réelles, pas de quêtes obligatoires.
A6. Exploration libre et valorisation sans acheteur garanti, missions écrites utilisent mêmes invariants, initialisation déterministe distincte des offres dynamiques. PNJ résolvent sans joueur ni priorité spéciale ; offres connues datées et possiblement périmées, mandat et absence, protections Port-Libre, historique, déterminisme et laboratoire.

Statut : conception non implémentée. Les détails nouveaux sont des choix de conception délégués, à vérifier lors de la recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md). Invariants communs, déterminisme, persistance, joueur/PNJ et laboratoire applicables.


## Limites
Aucun test de moteur exécuté. Les laboratoires décrivent des calculs et contrôles à reproduire, non des résultats de simulation ni des interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
