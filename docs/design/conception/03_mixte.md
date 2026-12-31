# PB-02 · Préparation de la conception

# PB-01 · Un agent pour consulter les procédures et mettre à jour les dossiers

- Décision — Quelle piste tester pour réduire les délais de consultation ?
- Décideur — Directeur du centre de contact fictif
- Population — Conseillers du service général
- Risque critique — Divulgation d’un document interdit
- Source déclarée — Simulation de novembre 2026, 1 200 demandes du service général

**Temps moyen par demande, reprises incluses** · valeur actuelle 8 · cible 5 (minutes, sens min)

## Retrouver une procédure

Piste à comparer · Recherche avec filtres. Mesurer la présence de la bonne version parmi les premiers résultats.

Suite proposée · PB-02.

Si une option AWS est étudiée · AWS Well-Architected

## Synthétiser plusieurs versions en vigueur

Piste à comparer · Recherche avec extraits puis RAG si nécessaire. Comparer sources retrouvées, fidélité, abstention et temps de résolution.

Suite proposée · PB-04 et PB-06 si la recherche est insuffisante.

Si une option AWS est étudiée · AWS Well-Architected · Generative AI Lens si génération

## Modifier le dossier client

Périmètre à revoir · PB-08. Isoler l’action ou clarifier les droits avant tout essai.

Avis préparatoire fondé sur les déclarations. Vérifier les preuves avec le métier. Aucune autorisation accordée.

## Découpage de la solution

- Hors conception · Modifier le dossier client · PB-08

### Retrouver une procédure

- A · Recherche existante
- B · Recherche filtrée améliorée
- Test · Comparer les versions retrouvées et les omissions.
- Suite conditionnelle · PB-03

### Synthétiser plusieurs versions en vigueur

- A · Recherche avec extraits
- B · Même recherche avec synthèse citée
- Test · Mesurer le délai de synthèse quand les bonnes sources sont présentes.
- Suite conditionnelle · PB-04
- Complément B · Generative AI Lens
- Repli en cas de panne du modèle · extraits après recontrôle des droits. Sources contradictoires · abstention.

## Conditions communes

- Droits invérifiables · suspendre les deux options sans contenu.
- PB-08 · demander les preuves de refus et de révocation.
- PB-06 · fixer les seuils de qualité, de coût et de p95 avant mesure. Comparer à population égale.
- PB-07 · pour une option AWS, examiner AWS Well-Architected, six piliers, couverture partielle.
- Compléter les interfaces, preuves, hypothèses et contre-argument selon PB-02.md. Aucune mise en service autorisée.
