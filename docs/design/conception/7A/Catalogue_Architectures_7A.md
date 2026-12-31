# 7A · Choisir une architecture à partir du mandat

**Atelier Architecte IA · 0.41 · Conception proposée · 29 décembre 2026**

## Décider en atelier

Un commanditaire demande « un agent qui trouve la bonne procédure et modifie le dossier ». L’architecte a deux décisions à instruire. La lecture peut relever d’une recherche simple. La modification exige une autorité métier, un contrôle d’exécution et une preuve de l’effet. Il est possible de recommander une amélioration de la première tout en suspendant la seconde.

**Mode de lecture.** Dans le comparatif CSV, filtrer par besoin puis lire la fiche correspondante ci-dessous. Les identifiants P01 à P18 sont propres au catalogue 7A. PB désigne un playbook. Pour citer une décision, consigner le dossier, la version et l’identifiant complet, par exemple « E01 · 7A P12 · 0.41 ». Les fiches sont des propositions réutilisables. Seules les sources reconnues selon 6C peuvent établir les faits du mandat.

| Question initiale | Première comparaison | Ce qui justifierait un approfondissement |
|---|---|---|
| Le processus est-il inutilement lent ? | P01, P02, P06 | Une part importante du délai subsiste après correction du processus. |
| Faut-il lire une donnée courante ou une copie ? | P03, P04 | Le délai de propagation touche un droit, une décision ou une suppression. |
| Comment retrouver la procédure applicable ? | P05 puis P09 | La recherche échoue sur les paraphrases ou le conseiller doit rapprocher plusieurs passages. |
| Faut-il classer ou prioriser ? | P02 puis P07 ou P08 | Les règles ne couvrent plus la variabilité et une évaluation indépendante est possible. |
| Faut-il rédiger, extraire ou répondre ? | P10, P11, P12 ou P13 selon la sortie | Le travail de correction, les omissions ou la fréquence des erreurs critiques dépassent les limites convenues. |
| Faut-il modifier le modèle ? | P10 ou P12 puis P14 | Un comportement reproductible reste insuffisant sur des cas jamais vus. |
| Qui détermine la prochaine étape ? | P06 ou P15 puis P16 | Le parcours dépend réellement des observations et l’ensemble des outils peut être borné. |
| Qui peut agir ou déléguer ? | P16, P17, P18 | L’action est autorisée ou l’isolation des rôles apporte un bénéfice démontrable. |

### Règles de comparaison

1. **Fixer la référence.** Avec PB-01, préciser la population, les exceptions critiques, le temps total, les coûts de reprise et la personne qui arbitre. Si le besoin est satisfait, documenter le maintien de l’existant.
2. **Évaluer l’admissibilité.** Pour chaque flux, examiner classe, droits, finalité, destinataire, région, conservation et repli. Une inconnue suspend l’usage concerné. Une interdiction l’écarte sur ce périmètre. Un avantage économique ne compense aucun de ces deux états.
3. **Comparer à conditions égales.** Conserver les mêmes dossiers, périodes et règles d’acceptation. Faire varier une dimension à la fois. Définir les seuils par segment avec le métier avant l’essai. Compter le travail humain, les échecs et les reprises. Calculer le coût par résolution utile uniquement si le dénominateur est positif.
4. **Décider.** Retenir, écarter, différer ou demander une expérimentation bornée. Identifier la preuve qui ferait changer l’avis. Une autorisation d’étude ne couvre aucune mise en service.

### Assembler sans confondre les responsabilités

P03 et P04 sont des stratégies de lecture et de propagation. Une application peut exploiter P04 pour repérer un document et P03 pour vérifier le droit courant. P12 peut utiliser P05 ou P09. P14 modifie le modèle et peut être étudié séparément du mode de recherche. P17 décrit la limite entre proposition et exécution. P18 concerne la division du travail. Le recours à des experts dans l’atelier n’impose aucune architecture multiagent à la solution cible.

## Fiches de conception

### P01 · Maintien ou simplification du parcours

**Sans IA.** Le temps se perd dans les validations ou la navigation.

- **Parcours** — Cartographier les attentes, supprimer un détour autorisé, conserver le contrôle métier.
- **Comparateur** — Parcours actuel inchangé.
- **Garde-fou** — Ne pas retirer une validation requise. Vérifier chaque exception.
- **Preuve à demander** — Temps par dossier correct et taux de reprise avant et après, par segment.
- **Repli à qualifier** — Rétablir le parcours témoin.
- **Guides** — PB-01, PB-06. **Risques associés** — R01, R04.

### P02 · Règles déterministes versionnées

**Sans IA.** Les conditions peuvent être exprimées et expliquées par le métier.

- **Parcours** — Entrée validée → table de décision datée → résultat motivé ou exception.
- **Comparateur** — P01.
- **Garde-fou** — Une règle inconnue ou contradictoire déclenche une revue. Conserver la version applicable à la date du dossier.
- **Preuve à demander** — Cas limites, faux rejets et acceptations indues. Isoler les critères éliminatoires.
- **Repli à qualifier** — File d’exceptions et traitement humain.
- **Guides** — PB-01, PB-02, PB-06. **Risques associés** — R01, DC01.

### P03 · Lecture directe de la source métier

**Sans IA.** La décision exige un état courant, par exemple un droit ou un statut.

- **Parcours** — Identifier la ressource → interroger le service responsable → restituer le minimum admis.
- **Comparateur** — P04 si le décalage est tolérable.
- **Garde-fou** — Ne pas utiliser une copie obsolète pour autoriser un accès. Lier contrôle et opération lorsque nécessaire.
- **Preuve à demander** — Retrait en session, panne du registre et témoin habilité. Mesurer aussi la latence de pointe.
- **Repli à qualifier** — Suspendre l’opération sensible. Présenter uniquement les fonctions encore autorisées.
- **Guides** — PB-02, PB-08. **Risques associés** — R01, R02, DC01.

### P04 · Projection événementielle ou synchronisation planifiée

**Sans IA.** Le service de lecture doit absorber une charge distincte et peut tolérer un décalage défini.

- **Parcours** — Source versionnée → événement Kafka ou lot → projection → rapprochement périodique.
- **Comparateur** — P03.
- **Garde-fou** — Écarter si la fraîcheur exigée est indémontrable. Contrôler doublons, ordre, suppressions et restauration.
- **Preuve à demander** — Rejouer une ancienne version après suppression et mesurer le délai de purge après panne.
- **Repli à qualifier** — Revenir à P03 si admissible ou bloquer la lecture affectée.
- **Guides** — PB-02, PB-08, PB-11. **Risques associés** — R03, DC01, DC02, DC03, DC05.

### P05 · Recherche lexicale avec filtres

**Sans IA.** Le conseiller connaît les mots, les codes ou les catégories du document.

- **Parcours** — Requête → index lexical → contrôle de lecture → titre, extrait et lien versionné.
- **Comparateur** — P01.
- **Garde-fou** — Filtrer avant toute exposition, y compris titre et cache. Un extrait périmé ne suffit pas.
- **Preuve à demander** — Présence de la bonne version dans les premiers résultats, temps de résolution et retrait de droit.
- **Repli à qualifier** — Navigation dans le catalogue autorisé.
- **Guides** — PB-02, PB-04, PB-08. **Risques associés** — R02, R03, DC04.

### P06 · Processus orchestré à étapes fixes

**Sans IA.** Les étapes, erreurs et acteurs sont prévisibles.

- **Parcours** — État métier → transition autorisée → tâche ou validation humaine → journal d’effet.
- **Comparateur** — P02.
- **Garde-fou** — Suspendre sur effet inconnu. Réconcilier une émission avant toute nouvelle tentative.
- **Preuve à demander** — Interrompre après acceptation distante et avant l’accusé. Vérifier un seul effet métier.
- **Repli à qualifier** — Réconciliation manuelle sur identifiant stable.
- **Guides** — PB-02, PB-05, PB-09. **Risques associés** — R07, R09, R10.

### P07 · Classification supervisée avec abstention

**IA prédictive.** Catégoriser des demandes variables avec exemples étiquetés représentatifs.

- **Parcours** — Entrée minimisée → classifieur → seuil par catégorie → affectation ou revue.
- **Comparateur** — P02.
- **Garde-fou** — Écarter l’automatisation si les étiquettes ne sont pas fiables ou si une classe critique est mal couverte.
- **Preuve à demander** — Précision et rappel par classe, taux de renvoi et charge de la file humaine sur période distincte.
- **Repli à qualifier** — Routage manuel ou règles sur les cas sûrs.
- **Guides** — PB-01, PB-03, PB-06. **Risques associés** — R04, R06.

### P08 · Score de risque ou détection d’anomalies

**IA prédictive.** Prioriser une investigation lorsque le volume dépasse la capacité de revue.

- **Parcours** — Signaux disponibles à la date considérée → score → file priorisée → analyste.
- **Comparateur** — P02.
- **Garde-fou** — Ne pas confondre score et preuve. Exclure les variables connues seulement après l’événement.
- **Preuve à demander** — Cas pertinents retrouvés à capacité de revue constante, dérive et groupes sous-détectés.
- **Repli à qualifier** — File métier de référence avec échantillon de contrôle.
- **Guides** — PB-03, PB-06, PB-08. **Risques associés** — R04, R06, DC01.

### P09 · Recherche hybride sans génération

**Recherche assistée.** Les synonymes et paraphrases font échouer une recherche par mots seuls.

- **Parcours** — Résultats lexicaux et vectoriels → fusion → contrôle des droits → extraits sourcés.
- **Comparateur** — P05.
- **Garde-fou** — Qualifier les représentations vectorielles et leur destination. Ne pas exposer de document interdit pendant le reclassement.
- **Preuve à demander** — Même corpus et mêmes droits. Comparer rappel, erreurs sur codes exacts, latence et coût par succès.
- **Repli à qualifier** — Conserver la voie lexicale si les droits restent fiables.
- **Guides** — PB-03, PB-04, PB-08. **Risques associés** — R02, R03, R06, DC04.

### P10 · Rédaction guidée par consignes et exemples

**IA générative.** Préparer un brouillon à partir de faits fournis et d’un style explicite.

- **Parcours** — Données admises → gabarit et exemples → brouillon → revue humaine avant diffusion.
- **Comparateur** — Gabarit déterministe dans P06.
- **Garde-fou** — Aucune invention de faits ou de politique absente du dossier. Séparer contenu et instructions.
- **Preuve à demander** — Comparaison à l’aveugle du style, des omissions, des ajouts erronés et du temps de correction.
- **Repli à qualifier** — Modèle rédactionnel standard et rédaction manuelle.
- **Guides** — PB-01, PB-06, PB-08. **Risques associés** — R04, R05, R06.

### P11 · Extraction structurée et validation

**IA générative.** Des pièces de formats variables contiennent des champs à vérifier.

- **Parcours** — Document autorisé → extraction avec emplacement de preuve → validation de format et règles → revue des écarts.
- **Comparateur** — P02 sur formulaires normalisés.
- **Garde-fou** — Une valeur plausible sans preuve ne doit pas déclencher une écriture. Exiger le renvoi des cas ambigus.
- **Preuve à demander** — Exactitude par champ critique, valeurs absentes inventées, coût des corrections et du contrôle.
- **Repli à qualifier** — Saisie assistée avec consultation de la pièce.
- **Guides** — PB-02, PB-06, PB-08. **Risques associés** — R05, R06, R09.

### P12 · RAG avec citations et abstention

**IA générative.** Une réponse exige de rapprocher plusieurs passages applicables et le temps de lecture reste élevé.

- **Parcours** — P05 ou P09 → passages admis et versionnés → synthèse → vérification des appuis et droits → réponse ou abstention.
- **Comparateur** — P05 ou P09 sans synthèse.
- **Garde-fou** — Bloquer les faits critiques non étayés, les versions incompatibles et toute destination inconnue.
- **Preuve à demander** — Geler les passages pour isoler la génération. Comparer fidélité, applicabilité, abstention et temps complet.
- **Repli à qualifier** — Extraits seuls si la chaîne de lecture et les traces restent admissibles.
- **Guides** — PB-04, PB-06, PB-08. **Risques associés** — R02, R03, R05, R06, DC04.

### P13 · Requête structurée en lecture seule

**IA générative.** L’utilisateur interroge des indicateurs métier définis dans un catalogue contrôlé.

- **Parcours** — Question → intention structurée → validation des dimensions et droits → requête paramétrée → résultat daté.
- **Comparateur** — Rapport prédéfini via P03.
- **Garde-fou** — Écarter toute opération libre non validée. Limiter volumes, périmètre et agrégats sensibles.
- **Preuve à demander** — Comparer comptes et agrégats à un jeu de référence. Tester ambiguïté des dates et périmètres interdits.
- **Repli à qualifier** — Rapport contrôlé et clarification par un analyste.
- **Guides** — PB-02, PB-05, PB-08. **Risques associés** — R01, R05, R07, R08.

### P14 · Ajustement supervisé du modèle

**Adaptation.** Une erreur stable de comportement persiste malgré des consignes et exemples évalués.

- **Parcours** — Corpus admissible → séparation apprentissage et évaluation → version candidate → qualification comparative.
- **Comparateur** — P10 ou P12 avec modèle inchangé.
- **Garde-fou** — Écarter si le besoin porte seulement sur des informations changeantes ou si les droits sur les exemples sont incertains.
- **Preuve à demander** — Gain sur cas inédits, régressions hors cible et coût complet de maintien d’une version.
- **Repli à qualifier** — Version qualifiée antérieure et gabarits approuvés.
- **Guides** — PB-03, PB-06, PB-09. **Risques associés** — R04, R06, R11.

### P15 · Chaîne générative à étapes imposées

**Orchestration.** L’ordre est connu mais certaines étapes demandent une interprétation linguistique.

- **Parcours** — P06 → extraction ou résumé → contrôle déterministe → approbation de la sortie.
- **Comparateur** — P06 sans modèle.
- **Garde-fou** — Un texte généré ne choisit pas ses propres permissions. Arrêter la branche si une validation échoue.
- **Preuve à demander** — Mesurer l’erreur finale et l’erreur propagée par étape. Rejouer une entrée contradictoire.
- **Repli à qualifier** — Reprise humaine à la dernière étape vérifiée.
- **Guides** — PB-02, PB-05, PB-06. **Risques associés** — R05, R07, R09.

### P16 · Agent d’investigation en lecture seule

**Agentique.** Les résultats intermédiaires déterminent la prochaine source utile.

- **Parcours** — Question bornée → choix parmi les outils permis → observations → synthèse sourcée ou escalade.
- **Comparateur** — P15.
- **Garde-fou** — Fixer portée, nombre d’appels, temps et coût. Contrôler chaque appel hors du modèle.
- **Preuve à demander** — Comparer le taux de résolution à P15 et compter les appels inutiles, les boucles et tentatives interdites.
- **Repli à qualifier** — Rapport partiel avec sources et question à reprendre.
- **Guides** — PB-05, PB-06, PB-08. **Risques associés** — R05, R07, R08, R11.

### P17 · Proposition d’action avec exécution contrôlée

**Agentique.** Une demande variable conduit à une action métier sensible précisément définie.

- **Parcours** — Proposition immuable → contrôle externe des droits → accord lié à la version → service transactionnel → preuve d’effet.
- **Comparateur** — P06 ou P16 avec exécution humaine.
- **Garde-fou** — Sans délégation métier, rester au brouillon. Si résultat incertain, suspendre toute réémission et rapprocher l’identifiant.
- **Preuve à demander** — Tester accord périmé, action modifiée, réponse perdue et redémarrage. Vérifier l’effet unique.
- **Repli à qualifier** — Transmettre au responsable habilité avec état et preuve disponibles.
- **Guides** — PB-05, PB-08, PB-11. **Risques associés** — R07, R08, R09, R10.

### P18 · Coordination de spécialistes isolés

**Agentique.** Les sources, droits ou exigences d’indépendance diffèrent selon les expertises.

- **Parcours** — Coordinateur → questions et pièces minimales par rôle → avis séparés → confrontation → arbitrage humain.
- **Comparateur** — P16 ou revue humaine structurée.
- **Garde-fou** — Ne pas transférer le dossier entier par commodité. Isoler la contre-revue de la conclusion initiale.
- **Preuve à demander** — Mesurer les contradictions utiles, les omissions, le coût total et tout transfert hors mandat.
- **Repli à qualifier** — Réduire le mandat et désigner un relecteur humain indépendant.
- **Guides** — PB-05, PB-07, PB-08. **Risques associés** — R06, R07, R08, R11.

## Application au patrimoine d’entreprise

| Capacité | D’abord vérifier dans l’entreprise | Candidats AWS à étudier si la cible le justifie | Question éliminatoire |
|---|---|---|---|
| Identité et lecture | Entra ID via OpenID Connect, API métier, source des habilitations | Accès aux ressources AWS et intégration de l’identité existante | Qui vérifie le droit sur le document à l’instant de l’exposition ? |
| Propagation | Kafka local, lots ou journal de changements | Amazon MSK ou mécanisme de diffusion déjà admis | Quel retard et quelle perte de mise à jour peut-on tolérer ? |
| Recherche | Catalogue, index et filtres existants | Amazon OpenSearch Service, capacités de recherche envisagées avec Amazon Bedrock Knowledge Bases | Les titres, passages et dérivés suivent-ils le même retrait ? |
| Classification et prévision | Modèles et chaînes analytiques internes | Amazon SageMaker AI | Les étiquettes, périodes et critères sont-ils représentatifs du mandat ? |
| Génération | Gabarits, service de modèles approuvé, traitement local admissible | Amazon Bedrock avec modèle, version et destinations à qualifier | Quels contenus sont transmis, conservés ou repris sur une autre route ? |
| Coordination | Moteur de workflow, service transactionnel, supervision en place | AWS Step Functions ou services AgentCore selon les responsabilités à couvrir | Le point d’autorisation, la preuve d’effet et la reprise sont-ils identifiables ? |

Ces noms servent à organiser une comparaison. Confirmer les capacités exactes, régions, versions, coûts et engagements auprès des sources officielles et internes avant de sélectionner une réalisation. Pour un autre fournisseur, conserver les mêmes questions et remplacer la colonne des candidats. Pour une option AWS, instruire le socle Well-Architected, puis les Lens générative et agentique selon les comportements présents. Une architecture mixte peut relever des deux. Le contrôle détaillé reste au chantier 7C.

## Six exercices de décision repris de 6E

| Exercice | Candidats à lire | Avis sur les faits fictifs | Fait susceptible de changer l’avis |
|---|---|---|---|
| E01 · RAG hybride | P03 + P04 + P05, puis P09 ou P12 | Étudier la recherche sur corpus fictif. Isoler P12 pour mesurer la valeur de la synthèse. Garder les traces communes en réserve. | Qualification des traces et du repli, preuves sur la révocation et le temps de lecture. |
| E02 · Formulaires | P02 + P06, P07 à justifier | Conserver les règles comme piste de correction. Le seul dossier critique manqué bloque l’ouverture malgré 99,5 % de détection globale. | Contrôle explicite du cas critique, jeu élargi et mesure des faux rejets. |
| E03 · Modification | P06, P17 | Limiter l’agent au brouillon. Dans l’exercice distinct OP-17, garder l’effet incertain et demander une réconciliation. | Preuve du destinataire et délégation métier distincte de L21. |
| E04 · Migration | Conserver le pattern actuel à identifier, comparer les versions avec PB-03 et PB-06 | Les données ne précisent pas la fonction du modèle. Ne pas en déduire un RAG ou un besoin d’ajustement. Conserver la référence qualifiée. | Qualité sur exceptions, capacité de pointe et restauration prouvées. |
| E05 · Retrait de droit | PB-11 en premier, puis P03 + P04 | Conserver le confinement ciblé. Un témoin autorisé échoue alors que le retard est résorbé. | Contrôles positif et négatif réussis et isolement démontré des consommateurs du cache. |
| E06 · Référence | P03 + P04 pour la lecture. P06 ou P17 à instruire séparément pour écrire | Généraliser la vérification du droit courant dans une référence candidate. Conserver plusieurs modes de propagation. | Limites métier démontrées, mandat de normalisation et décision d’investissement distincte. |

### Exemple de note au comité · E01

**Décision sollicitée.** Autoriser la préparation d’un comparatif sur documents fictifs. Conserver le moteur actuel comme témoin et vérifier la recherche lexicale sur les codes exacts. Ajouter une variante hybride si les synonymes expliquent une part importante des échecs.

**Mesure.** Constituer avec les conseillers trois segments, codes exacts, paraphrases et exceptions multi-documents. Vérifier d’abord le document et la version retrouvés. Sur les mêmes passages autorisés, comparer ensuite lecture directe et synthèse citée. Mesurer la réponse correcte de bout en bout et le temps de correction. Une sortie confidentielle après retrait impose l’arrêt de la variante affectée et l’examen des dépendances communes.

**Réserves.** Le responsable des habilitations confirme le contrôle avant exposition. Le propriétaire des données qualifie la route de secours. Le responsable de conservation examine les traces partagées. Aucun essai réel n’est couvert par cette demande.

### Trame de décision réutilisable

| Champ | À consigner |
|---|---|
| Objet | Mandat, opération, population, décision et personne habilitée |
| Référence | Parcours actuel, période, coût complet, résultats par segment et erreurs critiques |
| Options | Combinaison de fiches, rôle de chaque composant et variante minimale |
| Admissibilité | Classe, droits, destination, repli, exclusions, incertitudes et propriétaire de la preuve |
| Comparaison | Hypothèse, variable modifiée, conditions constantes, seuils convenus et contre-exemple |
| Décision | Avis, objection, risque résiduel, responsable, repli et déclencheur de réexamen |

## Sources et limites

Le découpage des 18 options est une proposition de l’atelier. Les renvois R et DC sont une sélection du catalogue existant. Consulter les [risques complémentaires de 7B](../7B/Risques_par_architecture_7B.csv) pour qualifier les options et leurs dépendances. Ils ne constituent aucune attestation de couverture.

- Références internes de l’archive, PB-01 à PB-14, classification, risques et solutions, matrices 5K et 5L, autorité 6C, sélection 6D et revue 6E. La contre-revue indépendante demeure ouverte.
- [AWS Prescriptive Guidance, Retrieval Augmented Generation options and architectures on AWS](https://docs.aws.amazon.com/pdfs/prescriptive-guidance/latest/retrieval-augmented-generation-options/retrieval-augmented-generation-options.pdf), comparaison de la récupération documentaire et de l’ajustement du modèle. Repère pour P12 et P14.
- [AWS Well-Architected, Agentic AI Lens, principes de conception](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/design-principles.html), périmètre des agents, responsabilités et traçabilité. Repère pour P16 à P18.
