# Règles du jeu et équilibre

Les sections historiques ci-dessous décrivent les règles livrées jusqu'à v0.13.1. Les nouvelles règles cibles validées le 8 décembre 2026 ne remplacent pas encore le comportement du prototype. Voir [référentiel économique](design/ECONOMY.md) et [spécification v0.14](specs/V0.14.md).

| Paramètre | Valeur |
| --- | --- |
| Vitesse de base de L’Éclaireur | 24 unités par seconde réelle |
| Heure de jeu | 4 secondes réelles, soit 96 secondes pour une journée |
| Consommation | 1 vivre par personne et par jour, capitaine compris |
| Solde | 3 PO par marin et par jour travaillé, avec compteurs individuels |
| Faim | Vitesse divisée par deux lorsque les vivres sont à zéro |
| Coque | Facteur de vitesse égal à 0,55 + 0,45 × intégrité / 100 |
| Voiles | +20 % par niveau |
| Navigateur | +0,25 % par point de la meilleure compétence de navigation active |
| Pêche | Une prise après 18 − 0,12 × compétence heures actives en mer, avec place à bord |
| Entretien autonome | Intervention après 4 heures de travail sous le seuil de coque, si bois disponible |
| Traversée de référence | 3 000 à 3 550 unités entre Port-Libre et le comptoir |
| Contrat de référence | 20 bois livrés, 240 PO, sans échéance |

Les vitesses, la cadence et la consommation de la v0.7.2 sont conservées. À pleine vitesse, 240 unités, soit la largeur d’un secteur, prennent environ 10 secondes ou 2,5 heures de jeu. Une traversée de quelques secteurs dépense donc peu de vivres. Le contrat se situe à la distance d’une expédition, à environ 31–37 heures de jeu à l’aller sur un navire intact sans bonus. Un aller-retour représente environ 2,6–3,1 jours de jeu. Pour un capitaine et deux marins sans pêche, cela représente environ 7–9 vivres, avant incident et selon les compteurs. Le débit réel en cas de dégâts, de faim, de travail ou de solde impayée se calcule dans le simulateur.

La mission est rentable surtout si le bois provient d’un producteur comme Boisvert ou de la récolte. Un achat intégral à Port-Libre peut coûter davantage que la récompense. Les provisions suffisent généralement au premier aller-retour en équipage réduit si elles ont été préservées. Un navire endommagé, un équipage plus nombreux ou un départ avec peu de vivres rendent la pêche et les escales plus utiles. Une éventuelle accélération de la cadence reste configurable via `CONFIG.tickMs`. Elle affecterait simultanément les salaires, la faim, les tâches et le marché et mérite une itération d’équilibrage dédiée.

L’escale à terre dans un port suspend les rations, les soldes et les tâches automatiques du navire. Le temps, le réapprovisionnement des marchés et les marchands continuent. L’exploration d’une île sauvage et la présence à bord, y compris au quai, conservent le rythme ordinaire.

Le simulateur de préparation recopie l’état du navire et appelle les fonctions de navigabilité et de consommation utilisées par la partie. Il suppose des étapes en ligne droite, aucun temps passé aux escales et un intervalle horaire complet avant le premier prélèvement. Les estimations ignorent les transactions, affectations et réparations manuelles futures. La production de pêche affichée couvre les prochaines 24 heures à la mer. L’autonomie indique le premier épuisement des réserves dans un calcul limité à 365 jours.

## Marchés régionaux en v0.9

Chaque comptoir garde sa marchandise de spécialité. Son profil dépend de la graine et de l’identifiant du port. Toutes les 8 heures de jeu, sa production ajoute 8 à 12 unités jusqu’à une cible de 106 à 130. Les autres marchandises sont consommées à raison de 2 à 4 unités par intervalle, ou 4 à 6 pour les vivres. Le comptoir retrouve progressivement un petit niveau de subsistance lorsqu’il passe sous son plancher local. Les prix continuent à dépendre du stock effectif.

Découvrir un comptoir ouvre jusqu’à deux liaisons complémentaires à une distance de 220 à 950 unités. Chaque liaison possède un navire avec 360 PO de fonds, une cale de 12 unités et une vitesse de 13 unités par seconde. Le marchand charge quand le prix de vente prévu dépasse son coût d’achat et tient compte des cargaisons déjà en route vers le même marché. La vente se fait au prix en vigueur à l’arrivée. Les prix du joueur et ceux des marchands utilisent les mêmes fonctions.

Le carnet enregistre les prix d’achat et de vente ainsi que le stock lors d’une consultation du marché. Les comparaisons portent sur ces relevés, par unité et avant les coûts du trajet. Un comptoir connu garde ses derniers relevés jusqu’à la consultation suivante.

## Capacités de navigation en v0.9.1

| Capacité | Navigation requise | Conditions |
| --- | ---: | --- |
| Consulter la carte globale | 0 | Être à la Table des cartes sur le pont |
| Tracer un cap manuel | 0 | Être à bord et choisir un point à 240 unités ou moins |
| Mettre le cap sur Port-Libre | 0 | Être à bord |
| Mettre automatiquement le cap sur un autre lieu | 20 | Être à bord. Le lieu doit être découvert ou désigné par une mission active |
| Ajouter, retirer ou réordonner les escales | 40 | Être à la Table des cartes équipée |
| Consulter les prévisions avancées | 60 | Être à la Table des cartes équipée |

Les seuils sont réglables dans `CAPABILITY_RULES`. Le capitaine est prioritaire s’il remplit les conditions. La délégation sélectionne un seul marin disponible, affecté à Navigation et sans solde impayée. Le meilleur niveau admissible départage les marins. Deux compétences insuffisantes ne s’additionnent pas. Une prévision ou une modification d’escale est ponctuelle et peut être faite pendant une veille de navigation. Un marin occupé à une tâche incompatible ne peut pas prendre cette action.

Le cap déjà engagé continue après une perte de qualification. Le prochain cap automatique est contrôlé au départ suivant. Le départ vers Port-Libre reste possible en mer et l’itinéraire enregistré reste consultable. Une nouvelle partie commence avec un capitaine à 15 en Navigation et à 0 dans les autres compétences. Une sauvegarde ancienne sans valeur de Navigation reçoit 60 pour conserver l’accès aux outils déjà utilisés. Les niveaux enregistrés sont conservés dans l’intervalle de 0 à 100.

L’aperçu ordinaire utilise la distance et la vitesse actuelle. L’estimation avancée détaille aussi les ressources et les soldes sur le trajet simulé. La pêche, l’entretien, la consommation, les salaires, les améliorations et les bonus de vitesse conservent leurs règles. La taverne de Port-Libre propose un marin capable d’exercer toutes les capacités de navigation actuelles s’il est recruté et affecté au poste.

## Apprentissage et formation en v0.9.2

| Activité | Pratique obtenue |
| --- | --- |
| Navigation ou vigie pendant une traversée | 0,8 point pour le capitaine ou 0,2 par marin à ce poste, pour 96 unités réellement parcourues |
| Pêche, entretien ou récolte | 1 point par prise, réparation ou unité rapportée en cale |
| Formation | Jusqu’à 20 points pour l’élève après quatre heures admissibles |

Un niveau demande 10 points au début, puis 2 points supplémentaires par tranche de 20 niveaux. Chaque compétence peut atteindre 100. Une affectation seule ne rapporte aucun point. Le capitaine peut prendre un poste comme un marin, avec la même règle de pêche et d’entretien et le bonus de portée de la vigie. Le bonus de vitesse demeure celui du meilleur marin affecté à la navigation. À terre, le capitaine récolte directement. À partir du niveau 60, chaque cueilleur peut prendre jusqu’à deux unités par action dans le même gisement, avec la place nécessaire en cale.

Une leçon demande un formateur à 35 ou plus et un élève situé à plus de 10 points sous son niveau. La formation peut amener l’élève jusqu’à 10 points sous le formateur. Les deux participants doivent être disponibles, au repos et à jour de leur solde, à bord du navire à quai dans un port. Une seule leçon peut être ouverte. Les compteurs ordinaires de rations et de solde avancent pendant les cours. Un départ en mer, un débarquement ou une affectation incompatible suspend le cours. L’annulation et le départ d’un participant arrêtent la leçon sans crédit pour les heures partielles. Les niveaux acquis restent au personnage.

La simulation d’expédition recalcule la pêche, l’entretien et les variations de vitesse selon le poste et la progression des membres d’équipage. Elle opère sur des copies. Les estimations supposent que le départ est possible à chaque escale. Le jeu vérifie de nouveau le niveau et la solde du navigateur au moment de repartir.

## Aventures et conditions de mer en v0.10

- **Le dernier fanal** se prend à Port-Libre. L’épave se fouille à bord, navire immobile, dans un rayon de 10 unités. Les coordonnées de l’épave ou de l’île indiquent le but sans découvrir les eaux autour. Le coffre nécessite de marcher jusqu’à sa case et contient 90 PO.
- Les rencontres se déclenchent après 280 puis 950 unités réellement parcourues. Les pêcheurs vendent trois vivres pour 12 PO. Le caboteur achète trois bois pour 24 PO. Une offre est visible jusqu’à 120 unités et les transactions sont possibles jusqu’à 85 unités. Le capitaine peut stopper le navire depuis le journal. Une offre traitée, refusée ou dépassée sort du parcours.
- La mer est maniable pendant les 24 premières heures de jeu. Un bulletin déterministe est ensuite établi toutes les 12 heures. Il applique **×1,00** en mer maniable, **×1,12** par vent portant, **×0,87** par calme plat ou **×0,72** sous les grains. Le multiplicateur s’applique après les voiles, le navigateur, la faim et la coque. Le simulateur compte les bulletins du trajet et suppose un départ sans attente entre les étapes.

## Combat naval en v0.11

La patrouille se signale à une distance de 310 à 410 unités de Port-Libre. Le capitaine doit rester à bord, immobiliser le navire à 12 unités ou moins de la cible et disposer de plus de 15 % de coque. La cible a 84 points de coque.

| Choix | Effet du tour |
| --- | --- |
| Offensive | Retire 28 points à l’adversaire. S’il survit, il retire 14 points au navire du capitaine. |
| Protection | Retire 14 points à l’adversaire. S’il survit, il retire 5 points au navire du capitaine. |
| Retrait | Termine le contrat et reprend la navigation depuis la position du combat. |

La victoire verse 85 PO. Une défaite ramène la coque à 15 % et retire jusqu’à 20 PO. Le navire reste sur place après chaque issue. La navigation et les réparations sont suspendues pendant l’affrontement. Les rations, les soldes et l’horloge suivent les règles en mer.

## Construction et artisanat en v0.12

Depuis le poste Atelier sur le pont, deux bois donnent une planche et deux fers donnent une ferrure. Chaque pièce occupe une place en cale. Recycler une pièce rend une unité de sa matière, qui peut ensuite être revendue au marché. Les pièces et les PO sont prélevées à la commande au chantier.

| Modèle | Capacité avant améliorations | Vitesse relative | Coût et durée |
| --- | ---: | ---: | --- |
| Coque standard | 65 | ×1,00 | Disponible au départ |
| Coque de transport | 80 | ×0,92 | 4 planches, 2 ferrures et 45 PO, 8 heures de jeu |
| Coque fine | 60 | ×1,12 | 3 planches, 3 ferrures et 65 PO, 12 heures de jeu |

La commande progresse au chantier d’origine, à bord ou après le débarquement. Elle est suspendue lorsque le navire quitte le quai. Le chantier d’origine accepte une annulation et rembourse les pièces si la cale peut les reprendre. Une coque terminée rejoint les modèles disponibles. Le changement de coque se fait à quai et demande assez de place pour la cargaison déjà embarquée. L’intégrité, l’équipage et les aménagements sont conservés.

## Règles cibles validées — économie et temps (non livrées)
- Population agrégée, PNJ importants persistants et individualisation sans duplication ; établissements avec patrimoine, trésorerie, responsable et personnel propres. Même règles fondamentales joueur/PNJ, sans classes ni points d'action.
- Marchés locaux intermédiaires, offres réelles et prix des acteurs, transactions immédiates/différées/directes, réservation des fonds et stocks, propriété séparée du lieu et de la garde ; transport physique, entrepôts, délégation et propriété libre.
- Ressources déterministes, persistantes et distinctes de la connaissance ; renouvellement conditionnel, épuisement minier, réserves communes, recettes avec temps/intrants/travail/équipement. Qualité, conservation, droits et replantation à étendre.
- Travail et revenus financent consommation réelle ; effectifs limités, contrats et salaires négociables, progression par pratique, repos, aspirations, mobilité et automatisation.
- Monnaie commune initiale, hybride à terme, transferts réels, sources/puits explicites, récompenses provisionnées, trésors existants ; fiscalité avec bénéficiaires, banques et crédits financés à planifier ; pas de plafond arbitraire.
- Temps commun, ordres persistants, activités passives réelles, autonomie encadrée, protection contextuelle sans immunité de déconnexion, hivernage et journal ; simulation multi-échelle et activation unique indépendante de la découverte. Hypothèse expérimentale : 4 h réelles par jour de jeu (×6), non figée ; cadence livrée inchangée.
- Entreprises évolutives, difficultés, faillite/reprise, responsabilité limitée par défaut, croissance par actifs réels ; démographie et localités dynamiques, résilience explicite, histoire persistante sans omniscience.

La liste normative des 134 décisions et les modalités cibles sont dans les sept documents de [conception économique](design/ECONOMY.md). La v0.14 ne couvre que le socle borné défini dans [son cahier des charges](specs/V0.14.md) ; les chiffres de référence sont provisoires. Ne pas appliquer les règles futures aux sauvegardes actuelles tant que la version correspondante n'est pas livrée.

## Règles cibles validées — autonomie humaine v0.15 (non livrées)

Les 307 principes des neuf ateliers, en complément des 134 principes économiques, sont recensés dans [le référentiel](design/NPC_AUTONOMY.md). [Spécification v0.15](specs/V0.15.md) et [tickets](specs/V0.15_BACKLOG.md). Les règles historiques restent celles de la version livrée.

- Identités persistantes, métiers et fonctions évolutifs, personnalité continue, traits non redondants, valeurs et compétences indépendantes ; individualisation sans duplication.
- Aspirations multiples, objectifs mesurables, plans adaptables, satisfaction et possibilité d'échec ; aucun bonus de monnaie ou XP pour simple accomplissement.
- Utility AI, planification orientée objectifs et états persistants, contraintes métier strictes, décisions reproductibles, réservations et mandats ; mêmes opérations pour joueur et PNJ, aucun LLM obligatoire.
- Connaissances individuelles, provenance, dates, confiance, contradictions, partage explicite et mémoire consolidée ; aucune omniscience ni perte d'acquis par oubli.
- Relations directionnelles multidimensionnelles, confiance spécialisée, loyauté, réputation locale par témoins, consentement et engagements distincts des sentiments.
- Travail, formation, mobilité et patrimoine réels ; reconversion et départ sans suppression ; aucune classe ni promotion automatique.
- Navire organisation humaine et matérielle, hiérarchie adaptable, postes et quarts, priorités, délégation et budgets bornés, succession opérationnelle sans transfert de propriété, solo préservé.
- Besoins automatisés, fatigue, moral, stress et santé distincts, soins et récupération réels, capacités temporaires distinctes de maîtrise. **Incapacité temporaire en v0.15 et v0.16 ; mortalité commune avec succession validée à long terme, non implémentée.**
- Coopération volontaire, objectifs collectifs, autorité et réservations, conflits contextualisés, organisations persistantes ; gouvernances complexes, factions et flottes reportées selon roadmap.

Le périmètre immédiat ne couvre pas toutes les règles cibles. La v0.15 dépend de la recette v0.14 ; pas de serveur, nouvelle filière, mort permanente, entreprise complète ni combat libre. Les paramètres et modalités de réalisation sont des propositions testables, pas des arbitrages chiffrés définitifs.


## Règles cibles validées — monde maritime v0.16 (non livrées)

[634 principes des onze ateliers](design/MARITIME_WORLD.md), [spécification](specs/V0.16.md), [recette](specs/V0.16_TEST_PLAN.md). Les règles livrées historiques ci-dessus restent inchangées tant que la version n'est pas réalisée.

- Rencontres entre acteurs réels, perception asymétrique et intentions distinctes ; protection minimale explicite à certains lieux, sécurité dynamique ailleurs. Piraterie sans classe ni gain créé.
- Temps réel tactique, pas fixes, horloge commune, ordres persistants, même navigation en commerce et combat. Vent/météo régionale ; courants et marées reportés.
- Équipements modulaires compatibles, consommables réels, avaries localisées et réparations temporelles. Jauge synthétique, naufrage multicritère sans voies d'eau en v0.16.
- Commandement hybride, affectation automatique par défaut et contrôle facultatif, observations réelles et communication interne simplifiée ; liaisons physiques, groupes, combat individuel générique et compétence générale.
- Fuite réelle, reddition contraignante avec rupture tracée, captivité individualisée et jouable, organisations persistantes et protections anti-blocage.
- Butin réel, possession distincte de propriété, lots traçables, prise de navire sans reset, équipage de prise, possession multiple simple. Rémunération contractuelle hybride, résultat net distribuable par défaut ; paiements réels uniques.
- Blessures et soins réels, incapacité temporaire pour tous, aucune mort ni séquelle permanente en v0.16 ; personnage principal maintenu, reprise financée sans navire gratuit. Long terme : mortalité commune avec succession et continuité, incarnation hybride préparée, vieillissement biologique distinct configurable, séquelles rares et réadaptation.
- IA déterministe commune, aucun LLM requis, difficulté et régulation émergentes sans quota ni scaling joueur. Laboratoire transversal, état complet séparé du joueur, interventions auditées et forks isolés. Recette 1/30/90 jours sur >=3 graines ; valeurs chiffrées à mesurer.


## Règles cibles validées — monde institutionnel v0.17 (non livrées)

Douze ateliers validés : [référentiel](design/INSTITUTIONAL_WORLD.md), [spécification](specs/V0.17.md), [60 tickets](specs/V0.17_BACKLOG.md), [plan de recette](specs/V0.17_TEST_PLAN.md). Les règles historiques livrées restent inchangées.

- Identité persistante distincte des noms, titres et identifications supposées ; réputation locale/professionnelle multidimensionnelle, connaissance limitée et réhabilitation.
- Factions initiales et émergentes, organisation commune, indépendance et appartenances multiples compatibles, gouvernance simple, mandats bornés, patrimoines distincts et transformations explicites.
- Diplomatie asymétrique, traités versionnés, messages différés, alliances conditionnelles, conflits à objectifs et paix sans reset ; aucune hostilité automatique.
- Géographie stable, périmètres et juridictions superposables, souveraineté/administration/contrôle/propriété distincts, fiscalité réelle, Port-Libre politiquement évolutif avec noyau de reprise protégé.
- Lois structurées locales et historiques, qualification contextuelle, responsabilité selon actes et mandats, aucune culpabilité collective automatique ; conflits de juridiction possibles.
- Observations partielles, témoins, provenance, preuves par affirmation, contradictions, dossiers sur renseignements reçus, enquêtes réelles, corrections différées ; aucune omniscience.
- Services publics/privés/mutualisés, patrouilles et inspections réelles, avis contextualisés, sécurité émergente et erreurs institutionnelles examinables.
- Justice motivée, garde réelle, sanctions/obligations et paiements distincts, recours et réhabilitation ; activités et protections anti-blocage, personnage principal et horloge commune, aucune mortalité définitive. Seuils et mécanisme précis de reprise à valider avant recette.
- Course et commissions sans classe, mandats limités, primes publiques intégralement réservées par défaut, attribution vérifiée et paiement unique/cumul borné, prises reconnues contextuellement, redevance sur recettes encaissées par défaut.
- Économie unique, douanes et provenance simple, restrictions juridiques, réserves physiques, échanges parallèles et recel contextualisés ; aucun stock/prix artificiellement ajusté.
- Influence relationnelle, légitimité contextualisée, réformes et transitions réelles, croissance/déclin sans niveaux ni quotas, histoire conservée.
- Laboratoire transversal et moteur déterministe, expériences isolées, audit et campagnes 1/30/90/365 j sur >=3 graines, 1825 j exploratoires ; aucune mesure de performance encore réalisée.

Périmètre borné par la spécification ; systèmes complexes reportés. Aucun serveur ni LLM requis. Les seuils et fixtures sont des propositions, non des résultats de recette.

## Règles cibles v0.18 — missions émergentes et information (non livrées)

[Référentiel des douze ateliers](design/EMERGENT_MISSIONS.md), [spécification](specs/V0.18.md), [62 tickets](specs/V0.18_BACKLOG.md), [100 scénarios](specs/V0.18_TEST_PLAN.md). Atelier 1 validé ; ateliers 2–12 retenus sous validation globale et approfondis par délégation. Les règles historiques livrées restent inchangées.

- Besoins réels/perçus, aspirations, objectifs, opportunités, offres, contrats et activités distincts ; comparer stratégies ordinaires et missions, aucun quota ni priorité joueur. Prévision datée et engagements distincts des stocks reçus.
- Offres versionnées, candidatures non engagements, attribution ouverte/exclusive/collective selon clauses, réservations atomiques, preuves et résultat réel ; expiration offre distincte de rupture contrat, droits acquis conservés.
- Financement réel, garantie intégrale publique par défaut, non garanti et bénévolat explicites, attribution/dette/paiement séparés, plafonds et versements uniques.
- Transport tiers : titre/garde/capacité/quantités distincts, trajets et remises réels, relais et fractions sans duplication ; incidents persistants.
- Exploration libre ou commanditée, objectifs effort/résultat, rapports négatifs admissibles selon contrat ; aucune cible créée à acceptation, secours réel, droits tiers conservés.
- Prestations par tâches, temps, ressources, capacités et critères de réception ; escorte sans attaque obligatoire, réparation sans remise à neuf gratuite.
- Cartes individuelles en couches, provenance, fraîcheur, rumeurs et corrections différées, aucune corroboration par simple copie, aucune découverte implicite.
- Courrier local ou transport physique distant, relais et garde réels, message/version/tentative/réception/lecture distincts, relances et accusés non instantanés, traitement unique.
- Marché de l'information : original/copie/connaissance/licence distincts, valeur contextuelle, confidentialité et droits, paiement réel et recours ; aucun acheteur garanti.
- Autonomie PNJ/joueur, mandats bornés, replanification sans annuler passé, absences selon règles communes ; HTML fermé ne progresse pas spontanément.
- Interface offres connues, journal, carte, courrier et notifications filtrés, narration facultative sans invention métier ; missions écrites compatibles.
- Laboratoire transversal, déterminisme, conservation et campagnes 1/30/90/365 j >=3 graines, 1825 exploratoire ; paramètres et seuils à mesurer.

Aucune modification de code, version ou sauvegarde par la consolidation.

## Règles cibles v0.19 — navires et personnalisation (non livrées)

[Référentiel](design/SHIP_CUSTOMIZATION.md), [spécification](specs/V0.19.md), [ateliers](workshops/README.md#v019--10-décembre-2026). Validation globale ; détails délégués.

- Identité persistante, coque, plan, modules, espaces, organisation, titre et garde distincts.
- Polaires et manœuvres v0.16, charge et personnel réels ; masse/volume/encombrement et stabilité abstraite, aucun double malus.
- Grilles, liaisons, empreintes et cheminement métier indépendants des sprites ; stations accessibles et capacités réelles.
- Compartiments, manutention, lots et droits tiers ; places humaines et couchettes par quarts, confort via besoins existants.
- Avaries localisées et entretien avec moyens ; plans versionnés, chantiers et travaux temporels, transformation sans reset ni perte arbitraire.
- Spécialisations libres et préréglages modifiables, identité visuelle sans effet métier, fallback et animations préservés.
- Autonomie et mandats communs, laboratoire dès premier lot, campagnes et migrations ; aucun chiffre d'équilibrage définitif. Courants, marées, profondeur avancée, voies d'eau, pompes, incendies et mortalité reportés.

## Règles transversales cibles v0.20 — qualification (non livrée)

[Référentiel](design/WORLD_QUALIFICATION.md), [spécification](specs/V0.20.md). Douze ateliers sous validation globale, détails délégués.

- Un état canonique par fait, commandes/événements/résultats distincts, transactions atomiques et idempotence ; migration explicite des contradictions historiques.
- Horloge commune, cadence indépendante des règles, absence simulée explicite en solo ; aucune pause individuelle future.
- Conservation stricte des biens, monnaie, population, droits et obligations, connaissances limitées et provenance ; pas de correction cachée ni de quotas artificiels.
- Continuité et protections Port-Libre, incapacité temporaire sans mortalité définitive, voie de reprise non exclusivement financière ; limites anti-blocage à éprouver.
- Navigation, institutions, missions, logistique et navires réutilisent leurs règles reçues ; optimisation par niveaux de détail sans duplication et sans gel hors écran.
- LAB-00–08, séparation joueur/observateur/fork/admin, audit et replay ; LAB-09 futur serveur. Accessibilité, sauvegarde conservatrice et offline.
- Passage serveur uniquement après G0–G6 PASS ; autorité serveur, concurrence simulée et projections filtrées préparées, aucun choix de stack définitive ni backend livré.
