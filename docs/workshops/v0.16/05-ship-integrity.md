# v0.16 — Atelier 05 : Intégrité, avaries et réparation

**Archive reconstituée et enrichie**, pas transcription intégrale. Le référentiel Git est reproduit exactement ; il s'agit lui-même d'une synthèse thématique, non de la liste complète d'origine. Les laboratoires et situations sont reconstitués ou nouveaux. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/SHIP_INTEGRITY.md) · [Spécification](../../specs/V0.16.md) · [Plan de recette](../../specs/V0.16_TEST_PLAN.md).

## Intention et situation
Un navire présente une avarie localisée qui bloque une fonction sans détruire immédiatement toute la coque.

## Mécanismes, discussion et arbitrages
Composants et zones, intégrité synthétique dérivée, causalité des dégâts, effets fonctionnels, réparation avec intrants/temps, épave et récupération persistantes, naufrage multicritère. Voies d'eau, inondation et pompes reportées en v0.16.

## Laboratoire à reproduire
Exemple abstrait : coque 80/100, gouverne 40/100, gréement 60/100 ; afficher état par composant, capacités affectées, jauge indicative séparée. Réparation cible 20 points, atelier et matériaux disponibles ; afficher consommations selon recette reçue, sans imposer une correspondance universelle bois/points. Varier stock, compétence et temps.

## Scénarios de recette
Composant détruit bloque fonction associée ; réparation sans matériel impossible ; dommage ne disparaît pas à quai ; récupération préserve identité ; naufrage ne crée pas mort définitive ; aucune voie d'eau simulée en v0.16.

## Référentiel validé conservé intégralement

# Intégrité, avaries et naufrages — atelier v0.16 n°5

Statut : conception validée le 9 décembre 2026 ; non implémentée. 55 principes recensés dans l'atelier. Synthèse normative regroupée par thème (pas transcription mot à mot). Les arbitrages de périmètre priment sur les propositions antérieures. Voir [spécification](../specs/V0.16.md) et [recette](../specs/V0.16_TEST_PLAN.md).

## 1. Règles et conséquences

Intégrité localisée et composants fonctionnels, jauge synthétique ; intégrité/durabilité/disponibilité distinctes. Dommages causaux sur zones/éléments réellement concernés, structure/fonction/matériel/humains distincts, protection locale et pas de double pénalité. Aucune perte de coque sans cause ; paramètres fictifs, RNG déterministe. Capacités selon composants et personnel, fonctionnement partiel.

## 2. Règles et conséquences

Avarie persistante(id, origine, zone, gravité, état, historique), stable/évolutive/conditionnelle. Vision cible : voies d'eau distinctes des dégâts, accumulation selon débit entrant/sortant, pompes et personnel réels, stabilisation distincte de résolution ; impact charge/installations, compartiments progressifs, incendies extensibles.

## 3. Règles et conséquences

Entretien, stabilisation, réparation temporaire, complète, remplacement distincts ; à bord selon moyens, chantier économique réel ; matériaux/temps/services, compétence entretien, tâches et réservations communes. Priorités configurables, réparation pendant combat possible, interruptions conservent progrès, restrictions temporaires explicables.

## 4. Règles et conséquences

État physique, opérationnel et occupation distincts ; navigabilité multi-capacités. Naufrage multi-critères, détresse récupérable, abandon distinct de destruction ; identité/localisation/biens conservés. Assistance par acteurs réels, remorquage collectif, épave émergente et persistante, récupération unique, évolution et historique. Marchandises intactes/endommagées/inaccessibles/perdues/récupérables, pertes comptabilisées ; propriété distincte. Devenir humain indépendant, mortalité selon atelier 10. Détection autonome, politiques déléguées, UI motifs, mêmes règles PNJ, sauvegarde/lab.

## 5. Arbitrages

Arbitrages : composants fonctionnels et zones localisées, jauge synthétique ; naufrage selon plusieurs états critiques, stabilisation/sauvetage possibles ; **aucune voie d'eau ni inondation en v0.16**. Pompes et propagation incendies différées. Naufrage résolu par états structurels critiques autres que l'inondation ; pas de disparition automatique au seuil de jauge.

## 6. Contrats et réalisation

Proposition quatre zones proue/poupe/bâbord/tribord et composants voilure/gouvernail/installations ; paramètres non validés. Épave conserve référence du navire et inventaire restant ; ne jamais matérialiser deux copies. Remorquage simple, liaison collective et capacités vérifiées.


## Limites
Les présentations et checklists intégrales originales n'ont pas été retrouvées. Aucun test exécuté ; les valeurs d'exemple ne sont pas des barèmes validés. Les arbitrages existants priment.
