# v0.14 — Atelier 05 : Monnaie, finance et fiscalité

**Statut de l'archive : reconstitution enrichie**, et non transcription intégrale du chat. Le référentiel Git ci-dessous est reproduit sans modification ; les exemples, laboratoires et recettes sont des reconstitutions pédagogiques, pas les données originales vérifiées. Source figée : [MONETARY_SYSTEM.md](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/MONETARY_SYSTEM.md). [Spécification](../../specs/V0.14.md).

## Intention et situation de jeu
Un marchand possède 500 PO, dépose 200 en garde, emprunte 100 à un prêteur qui possède 300, puis verse 10 de taxe.

## Discussion et arbitrage
Monnaie hybride physique/comptes, unité commune au prototype, émission et puits explicites, garde vs placement à risque, financement réel, fiscalité locale, banques et crédit avancés différés. Créance distincte d'espèces.

## Laboratoire reproductible (proposé)
Total physique marchand+prêteur=800 avant opérations. Dépôt conserve 200 en garde ; prêt transfère 100, crée créance/dette de 100 sans créer monnaie ; taxe 10 vers administration. Afficher actifs physiques 800 toutes parties, créances séparées, budget libre, fonds en garde. Varier prêt/dépôt/taxe et défaut.

## Scénarios de recette (à automatiser)
Prêt non financé impossible ; défaut ne détruit pas monnaie. Trésor préexistant transféré sans émission. Impôt dû non encaissé n'est pas recette. Rejeu sans double prélèvement.

## Référentiel validé conservé intégralement

# Monnaie, fiscalité et banques
Atelier 5 — cible validée ; périmètre immédiat : [v0.14](../specs/V0.14.md).

## Décisions (23)
- F01 Monnaie hybride, physique et bancaire.
- F02 Monnaie commune dans le prototype.
- F03 Monnaies régionales possibles à terme.
- F04 Propriété et localisation des liquidités.
- F05 Circulation réelle de l'argent entre acteurs.
- F06 Sources et puits monétaires identifiés.
- F07 Création contrôlée et traçable.
- F08 Frappe possible à partir de métaux précieux.
- F09 Missions et récompenses financées par fonds existants.
- F10 Trésors préexistants accessibles joueurs et PNJ.
- F11 Banques = établissements économiques.
- F12 Banques possédables par joueurs et PNJ.
- F13 Transferts interinsulaires non systématiquement instantanés.
- F14 Crédits financés par fonds disponibles initialement.
- F15 Investissement dans entreprises et expéditions de tiers.
- F16 Dépôts de garde distincts des placements risqués.
- F17 Faillite bancaire possible.
- F18 Fiscalité variable selon collectivités et factions.
- F19 Taxes alimentant des trésoreries publiques.
- F20 Dépenses publiques finançant des activités réelles.
- F21 Contrebande et commerce clandestin possibles.
- F22 Aucun plafond arbitraire de richesse.
- F23 Surveillance de l'inflation et de la concentration des richesses.

## Règles de réalisation proposées
PO configurable comme unité commune. Un compte identifie détenteur et lieu ; fonds disponibles/réservés. Une transaction débite et crédite simultanément ; taxe incluse dans le règlement et versée à une collectivité. Masse physique = somme des espèces détenues y compris réservées et trésors non découverts ; ne pas additionner créances bancaires aux espèces qui les garantissent. Journal séparé pour émission, destruction, import/export hors périmètre ; réconciliation initial + entrées − sorties = final. L'initialisation d'une région est unique et indépendante de la découverte. Les récompenses historiques doivent être provisionnées par un commanditaire ou un coffre préexistant ; ne pas recréditer les récompenses déjà reçues. Pas de création par vente, salaires, prêt financé ni taxe. Un coût n'est un puits que si l'argent sort explicitement du système.

La cible distingue bourse, coffre de navire, coffre à terre, compte bancaire. Un transfert physique traverse la mer ; un ordre financier peut être transmis puis compensé avec liquidités suffisantes, sans double disponibilité. Le dépôt de garde reste séparé des fonds propres et indisponible au crédit ; le placement à risque obéit à son contrat. Les prêts transfèrent de la monnaie déjà disponible ; capital, intérêt, échéances et garanties sont explicités. Investissement et crédit distincts. En cas de défaut, constater la perte de créance sans détruire une seconde fois les espèces. Faillite bancaire et pillage sont possibles mais règles de protection et d'information à détailler.

Les autorités peuvent prélever des taxes et financer gardes, infrastructures, réserves et contrats selon budget. Réglementation et contrebande à approfondir avec factions. La frappe exige ressource, processus et autorisation ; pas de création libre. Suivre panier fixe de biens, prix réalisés, couverture du panier, flux, concentration (parts des patrimoines et liquidités), impayés. Une pénurie locale n'est pas forcément inflation générale. Pas de prix administrés par une formule globale de masse monétaire.

v0.14 : comptes localisés simplifiés, registre, taxation commerciale configurable, trésoreries publiques, financement des récompenses historiques, indicateurs. Banques, crédit, change, frappe, transport de coffres et fiscalité complexe reportés ; les PNJ ne chassent pas encore activement les trésors scénarisés avant v0.15/v0.18, mais leurs réserves existent et le modèle autorise un bénéficiaire quelconque.


## Trace et limites
Aucun test exécuté. Les chiffres ci-dessus sont des exemples isolés ; les paramètres effectivement livrés et les arbitrages du référentiel/spec priment. Les présentations originales complètes, incluant la formulation initiale des laboratoires, n'ont pas été retrouvées par recherche des conversations.
