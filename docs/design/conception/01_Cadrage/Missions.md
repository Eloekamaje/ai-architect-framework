# Six missions de l’architecte IA

Chaque mission peut démarrer indépendamment.

## M1 · Concevoir une solution

**Déclencheur** — Une équipe demande un assistant ou une automatisation. Identifier l’utilisateur, la tâche, l’erreur la plus coûteuse, le processus actuel, les données et les limites de délai. Pour chaque étape, distinguer calcul stable, consultation, génération et action. Comparer règles, recherche simple, RAG et orchestration selon le besoin réel. Si la séquence est connue, expliciter ce qui justifierait de confier le choix de l’étape suivante au modèle.

**Livrable** — Un schéma de flux nominal et dégradé, avec identités, données, frontières et points de reprise. Refuser de conclure si le propriétaire de l’action est inconnu. Mesurer le temps de traitement et les reprises humaines par rapport à l’existant.

## M2 · Faire évoluer les références

**Déclencheur** — Une conception semble réutilisable ou déroge à une référence. Comparer deux contextes, dégager les invariants et isoler les paramètres locaux. Chercher un cas où le modèle échoue. Distinguer principe, architecture logique, déclinaison AWS, contrôle testable et exemple de code.

**Livrable** — Une fiche versionnée avec problème, conditions d’emploi, contre-indications, interfaces, tests, responsable, migration et retrait. Indiquer le statut proposé ou approuvé, avec pièce de décision. Suivre les réutilisations effectives et dérogations motivées.

## M3 · Guider les choix technologiques

**Déclencheur** — Choix d’un modèle, d’une plateforme ou d’un fournisseur. Éliminer d’abord les options incompatibles avec les contraintes confirmées. Comparer les autres sur le même corpus, les mêmes droits et la même charge. Inclure exploitation, sortie fournisseur, compétences et délais. Distinguer coût par requête et coût par tâche réussie. Tester si le classement change quand le volume double.

**Livrable** — Une décision d’architecture (ADR) qui nomme l’option retenue, le meilleur argument concurrent et la condition de révision. Si les résultats sont incomparables, livrer un protocole de comparaison.

## M4 · Accompagner du prototype à la production

**Déclencheur** — Une démo convainc l’équipe. Figer avant le test la population, les seuils, le jeu de référence validé métier et les versions. Séparer développement et test tenu à l’écart. Pour le RAG, mesurer récupération puis fidélité et utilité. Pour un agent, examiner résultat final, ordre des outils, paramètres, permissions et arrêts. Isoler les cas critiques. Documenter taille, variabilité et limites.

**Livrable** — Un bilan par étape. Prototype pour lever une incertitude, pilote limité pour mesurer l’usage, production après revue des contrôles, supervision, soutien et retour arrière testé. Nommer qui peut interrompre le service. Le script ne couvre que la comparaison chiffrée du prototype.

## M5 · Intégrer les contrôles

**Déclencheur** — Toute donnée sensible, autonomie, nouvelle intégration ou modification des droits. Pour chaque risque, identifier événement, impact, prévention, détection, réaction, propriétaire et preuve. Tester un document contenant une fausse consigne, des droits révoqués et une réponse ambiguë d’un outil après écriture. Vérifier la portée de l’autorisation au moment de l’action, la déduplication et la reprise. Exiger les avis compétents selon le cadre interne.

**Livrable** — Une matrice risque → contrôle → scénario → résultat → preuve → risque résiduel. Un défaut critique reste visible indépendamment des moyennes. Une exception requiert une autorité, un périmètre et une échéance.

## M6 · Faire évoluer la pratique

**Déclencheur** — Incident, retour d’équipe ou changement technologique. Séparer observation locale et tendance. Identifier les décisions concernées, rejouer un test ciblé et proposer de conserver, corriger ou retirer la recommandation.

**Livrable** — Une note de vulgarisation pour décideurs, un exercice reproductible pour les équipes et une proposition de mise à jour. Suivre la fréquence du problème avant et après adoption.

## Extension · Architecture en chef

Sur un portefeuille autorisé, regrouper les problèmes par capacité commune. Comparer investissement partagé et réalisation locale par valeur, dépendances, risque et délai. Produire une feuille de route avec décideur, budget à confirmer, indicateur et condition d’arrêt. Distinguer ce qui relève de l’équipe, de la plateforme et d’une décision d’entreprise. Ce travail exige des données de portefeuille supplémentaires.
