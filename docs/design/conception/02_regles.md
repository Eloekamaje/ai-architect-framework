# PB-02 · Préparation de la conception

# PB-01 · Automatiser le contrôle des champs obligatoires

- Décision — Quel contrôle tester ?
- Décideur — Directeur du centre de contact fictif
- Population — Conseillers du service général
- Risque critique — Acceptation d’un dossier incomplet
- Source déclarée — Simulation de novembre 2026, 1 200 demandes du service général

**Dossiers incomplets détectés** · valeur actuelle 84 · cible 98 (%, sens max)

## Vérifier les champs déclarés obligatoires

Piste à comparer · Règles déterministes. Vérifier les exceptions sur cas limites.

Suite proposée · PB-02.

Si une option AWS est étudiée · AWS Well-Architected

Avis préparatoire fondé sur les déclarations. Vérifier les preuves avec le métier. Aucune autorisation accordée.

## Découpage de la solution


### Vérifier les champs déclarés obligatoires

- A · Contrôle dans le formulaire avec validation serveur
- B · Service partagé de règles avec validation serveur
- Test · Comparer erreurs et coût de changement des règles.
- Suite conditionnelle · PB-03

## Conditions communes

- Droits invérifiables · suspendre les deux options sans contenu.
- PB-08 · demander les preuves de refus et de révocation.
- PB-06 · fixer les seuils de qualité, de coût et de p95 avant mesure. Comparer à population égale.
- PB-07 · pour une option AWS, examiner AWS Well-Architected, six piliers, couverture partielle.
- Compléter les interfaces, preuves, hypothèses et contre-argument selon PB-02.md. Aucune mise en service autorisée.
