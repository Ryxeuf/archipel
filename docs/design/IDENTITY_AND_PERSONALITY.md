# Identité et personnalité — atelier 1 de la v0.15

Statut : principes validés par Rémy ; modalités ci-dessous proposées pour réalisation. Voir [référentiel](NPC_AUTONOMY.md) et [spécification v0.15](../specs/V0.15.md). Aucune fonctionnalité n'est déclarée livrée ici.

## Principes validés (25)

- N1-01 Identité unique et persistante des personnages
- N1-02 Profession et statut social évolutifs, sans classes imposées
- N1-03 Génération déterministe et contextualisée des PNJ
- N1-04 Individualisation des habitants sans duplication de population ou de patrimoine
- N1-05 Identité conservée après le départ d'un équipage ou d'un établissement
- N1-06 Vieillissement configurable, potentiellement ralenti par rapport au calendrier économique
- N1-07 Personnalité composée de dimensions comportementales continues
- N1-08 Traits spécifiques complémentaires aux dimensions générales
- N1-09 Aucun cumul artificiel entre une dimension et son trait descriptif
- N1-10 Traits comportant des avantages ou des contreparties selon le contexte
- N1-11 Combinaisons de traits nuancées, sans alignement moral binaire
- N1-12 Valeurs personnelles distinctes de la personnalité
- N1-13 Compétences indépendantes du tempérament
- N1-14 Personnalité susceptible d'évoluer lentement selon les expériences vécues
- N1-15 Distinction entre émotions, humeur, habitudes et personnalité profonde
- N1-16 Personnalité initiale personnalisable pour le personnage joueur
- N1-17 Évolution possible de la personnalité du joueur selon ses comportements
- N1-18 Liberté de décision du joueur actif indépendamment de ses traits
- N1-19 Personnalité influençant l'autonomie du joueur absent dans les limites autorisées
- N1-20 Origine influençant le contexte et les connaissances, sans bonus permanent arbitraire
- N1-21 Apparence physique indépendante du métier et des compétences
- N1-22 Apparence et équipements modulaires et évolutifs
- N1-23 Connaissance progressive de la personnalité des autres personnages
- N1-24 Distinction entre personnalité réelle et perception par les autres
- N1-25 Personnalité influençant les décisions sans remplacer les contraintes économiques et les capacités

## Modalités fonctionnelles et vision

Identité stable, nom, origine, date de naissance, résidence, localisation actuelle, apparence, historique, compétences, patrimoine et engagements par références. Génération par graine + identifiant + contexte au moment de création, jamais au rendu. Individualisation atomique selon v0.14 : retrait d'un effectif, de son statut actif/affectation et de sa part de patrimoine, puis création du personnage avec ces mêmes ressources. Départ ou simulation distante ne désindividualisent pas. Les personnages préexistants sont raccordés sans nouveau prélèvement s'ils étaient déjà hors agrégat.

Proposition : neuf axes 0–100 (audace, ambition, sociabilité, discipline, altruisme, curiosité, maîtrise de soi, intégrité, résilience) ; les libellés de tendances sont dérivés sans effet supplémentaire. Traits spécifiques avec déclencheur et effet distincts : frugalité (préférence de dépense), perfectionnisme (préférence qualité/temps), superstition (interprétation), vindicte (persistance des offenses). Exclure les traits dupliquant directement un axe ; catalogue extensible, 0–4 traits initiaux à tester. Valeurs indépendantes (liberté, sécurité, richesse, honneur, connaissance, famille, aventure, justice, pouvoir, tradition). Pas de moralité globale ni bonus universel d'expérience. Évolution lente par événements significatifs et bornes de variation ; traits descriptifs recalculés, traits spécifiques acquis/perdus selon causes explicites. Le joueur peut personnaliser puis agir librement ; ses préférences ne sont pas un mandat d'autonomie. Le rendu utilise des références d'apparence indépendantes du métier ; G3 reste parallèle, ancien sprite conservé. Vieillissement effectif, généalogie et modularité graphique complète reportés.
