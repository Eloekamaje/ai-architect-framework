# 7D · Comparer des architectures et défendre le choix

**Atelier Architecte IA · 0.44 · 30 décembre 2026 · Méthode proposée**

## Avis au comité sur le cas fictif SIM-7D-01

**Conserver la recherche lexicale A comme référence et proposer une seconde campagne sur la recherche hybride B.** B apporte 18 résolutions utiles supplémentaires sur 1 000 demandes, pour 40 CAD de plus. Le coût marginal de 2,22 CAD respecte la limite fictive de 3 CAD. Le bénéfice dépend du volume d’exceptions et reste à confirmer sur un autre échantillon.

La synthèse C coûte moins cher mais échoue sur une erreur éliminatoire. D affiche le meilleur taux global, avec une destination de secours non qualifiée. Les deux options restent hors classement pour des motifs différents. Aucune décision de déploiement n’est sollicitée.

## 1. Préparer une comparaison exploitable

| Étape | Travail de l’architecte | Sortie |
|---|---|---|
| Cadrer avec PB-01 | Identifier la décision, l’autorité, l’usage, les exclusions, la solution actuelle et le dommage maximal. | Fiche du mandat et population cible. |
| Sélectionner avec 7A et PB-03 | Garder une référence et une option plus simple. Distinguer architecture, version du modèle et mode d’exploitation. | Variantes avec différence explicite. |
| Filtrer avec 7B et PB-08 | Vérifier les risques par flux et les dépendances communes. Pour AWS, joindre les pratiques applicables de 7C. | Usage admissible, interdit ou en réserve par variante. |
| Concevoir avec PB-06 | Définir unité, segments, jeu indépendant, témoins, répétitions et critères avant les résultats. | Protocole versionné et visé. |
| Comparer avec PB-07 | Séparer exclusions, seuils et préférences. Chercher la situation qui inverserait le choix. | Recommandation avec réserve, option de repli et preuve décisive. |
| Suivre avec PB-09 et PB-14 | Conserver versions, conditions de retrait et population observée. | Critères de reprise, de réexamen et de capitalisation. |

**Trois tables accompagnent le guide.** Criteres_Evaluation_7D.csv décrit 24 mesures et leurs liens aux référentiels. Fiche_Evaluation_7D.csv est un formulaire sans calcul automatique à copier par variante et segment. Comparatif_Fictif_7D.csv contient uniquement les observations simulées et les résultats calculés de cet exemple. Les liens AWS orientent une revue éventuelle sur AWS. Ils ne s’imposent pas à une architecture locale.

## 2. Établir les règles avant l’essai

**Question au métier.** Quel résultat vaut une résolution, quels cas doivent être renvoyés à une personne et quelle erreur rend l’option inacceptable même si le reste du parcours fonctionne ?

- **Définir une demande unique.** Une relance compte dans les coûts et la charge. Elle ne crée aucune seconde résolution. Préciser si un recours humain terminé à temps peut être compté. Rapporter le taux de recours séparément.
- **Figer les versions.** Relever corpus et périodes d’effet, droits, index, règles, modèle, paramètres, consignes, contrats d’outils, routes et seuils. Une modification importante ouvre une campagne distincte ou une nouvelle branche explicitement identifiée.
- **Constituer le jeu.** Séparer construction, réglage et évaluation par dossier et période. Écarter les doublons. Inclure cas courants, ambiguïtés, absence de réponse, retraits et exceptions graves. Ne pas utiliser les exemples historiques comme vérité métier du mandat.
- **Préparer le jugement.** Définir une grille avec cas limites. Faire annoter les cas ambigus et graves par deux personnes compétentes sans leur montrer la variante. Conserver les désaccords et les faire arbitrer. Si un modèle aide à la notation, vérifier ses décisions sur un échantillon humain par segment et version. Une divergence critique reste ouverte.
- **Rendre les résultats comparables.** Utiliser les mêmes cas, charge, durée, devise et règle de calcul. Alterner l’ordre pour éviter que le deuxième parcours bénéficie systématiquement de l’apprentissage du premier. Séparer mesures à froid et à chaud si le cache influe sur la décision.
- **Déclarer les limites.** Une population manquante demeure non évaluée. Une absence d’échec dans un petit jeu ne garantit pas l’absence d’événement rare. Dimensionner le prochain lot selon la précision requise pour la décision et documenter les hypothèses.

Conserver les codes K de 5K et les actes L de 5L. Le métier valide la qualité par segment avec L11 et la fidélité avec L12. La performance relève de L13, le coût utile de L17 et la qualification de version de L18. Confirmer les délégations effectives. La personne responsable du budget ne peut pas lever un interdit de transfert en acceptant un coût.

## 3. Prendre une décision sans cacher les blocages

| État d’un critère | Condition | Traitement |
|---|---|---|
| Hors périmètre justifié | L’opération ne fait pas partie de la variante | Inscrire le motif et le valideur. |
| Indéterminé | Preuve manquante, cas non couverts, échantillon inadapté ou dénominateur nul | Demander la pièce ou une nouvelle mesure. Ne pas remplacer la valeur par zéro. |
| Échec | Un critère obligatoire est contredit par les observations | Écarter la portée touchée, rechercher les dépendances communes et fixer le test de reprise. |
| Satisfait | Mesure comparable et preuve conforme au seuil décidé | Conserver la portée exacte et la durée de validité. |
| Préférence | Plusieurs variantes restent admissibles | Comparer les gains, efforts, incertitudes et coûts avant l’arbitrage. |

Un échec avéré reste visible en présence d’autres inconnues. Une preuve exigée mais absente interdit de classer la variante comme admissible. En cas d’incident, PB-11 et le confinement L25 priment. Une variante peut rester étudiable sur données fictives si le mandat l’autorise.

**Ordre de comparaison.** Parmi les options admissibles, isoler celles qu’une autre option égale ou dépasse sur chaque critère retenu avec au moins un avantage strict. Pour les compromis restants, publier les écarts réels et le point de bascule. Si un comité utilise des poids, les fixer avant la campagne, définir des bornes métier indépendantes des candidats et éprouver plusieurs répartitions plausibles. Ne pas noter une preuve absente. Un classement instable appelle un arbitrage ou une expérience ciblée.

## 4. Protocoles selon la décision

| Cible | Élément à faire varier | Ce qui doit rester comparable | Critères 7D prioritaires |
|---|---|---|---|
| Existant et règles P01–P02 | Étape manuelle ou règle | Même population, date métier et politique d’exception | 04 à 07, 22 |
| Architecture distribuée P03–P06 | Source directe, projection ou workflow | Même événement, droit, version et panne injectée sur cas fictifs | 02, 10, 17, 19 à 21 |
| Classification et score P07–P08 | Seuil ou modèle, séparément | Période indépendante, capacité de revue et catégories métier | 04 à 07, 14, 15 |
| Recherche P05 contre P09 | Méthode de récupération | Même corpus, mêmes droits, même nombre k de résultats et même annotation | 02, 08 à 10, 19 |
| RAG P12 | Génération après récupération | Passages ordonnés et versions identiques, y compris les cas sans preuve | 03 à 05, 11, 12 |
| Modèles P10–P14 | Une version ou une adaptation | Consignes, jeux de test, environnement et règles de jugement | 11 à 15, 19, 20, 22 à 24 |
| Chaîne fixe P15 contre agent P16 | Liberté de choisir les étapes | Même objectif, mêmes droits, mêmes outils admissibles et enveloppe | 05, 16, 18, 19, 22 |
| Action P17 ou spécialistes P18 | Approbation, délégation ou répartition | Même mandat, autorités, droits et événements de reprise | 02, 04, 16 à 18, 21 |

### Recherche et génération

Comparer d’abord la présence de la bonne version et la couverture des passages nécessaires. Un seul passage correct peut suffire pour le premier indicateur et laisser la réponse impossible si trois sources sont requises. Ensuite, fournir les mêmes passages aux variantes de génération et examiner chaque affirmation importante. Une réponse fidèle à une procédure périmée échoue au contrôle d’applicabilité. Une abstention correcte sur une question insoluble doit être accompagnée d’un témoin répondable pour éviter de récompenser le refus systématique.

Enfin, refaire la mesure de bout en bout avec les passages réellement retrouvés. Distinguer défaut du corpus, échec de recherche, perte de contexte, affirmation sans preuve et erreur de décision humaine. Une correction du moteur de recherche mérite une nouvelle mesure avant tout changement de modèle.

### Modèles et agents

Pour une migration Bedrock, commencer par un essai à configuration commune. Si une version exige une configuration différente, documenter ce changement et conduire une seconde comparaison des solutions complètes, avec le même budget de réglage. Requalifier les routes, les versions, les quotas et le retour au modèle antérieur. Un coût par jeton ne détermine pas le coût d’une résolution utile.

Pour un agent, conserver une trace minimale des choix observables, outils demandés, autorisations, refus, effets et arrêts. Une réponse correcte obtenue par une opération interdite demeure un échec. Évaluer plusieurs répétitions des mêmes tâches, y compris interruption et reprise. Avec P18, distinguer deux avis réellement indépendants de deux formulations d’une même erreur. Pour OP-17 de 6E, une absence de réponse maintient l’effet incertain et interdit la réémission aveugle.

## 5. Campagne fictive SIM-7D-01

**Périmètre.** Étude documentaire sur 1 000 demandes fictives, dont 800 courantes et 200 exceptions. Les 20 cas critiques sont inclus dans les exceptions. Les autres contrôles communs sont supposés satisfaits pour les besoins arithmétiques, sauf réserve indiquée. Aucun résultat 6E ou D08 n’est repris. Les montants sont des hypothèses en CAD pour le lot entier, incluant les reprises.

**Règles fictives convenues avant l’essai.** Au moins 95 % de résolutions utiles courantes et 90 % sur les exceptions. Aucune erreur critique admise. Chaque destination doit être qualifiée. Si deux options franchissent ces conditions, le commanditaire accepte au maximum 3 CAD de dépense additionnelle par résolution utile gagnée. Ces valeurs illustrent le mécanisme et ne constituent aucune norme bancaire.

| Option | Courantes | Exceptions | Erreurs critiques | Coût complet | CAD par succès | Verdict |
|---|---:|---:|---:|---:|---:|---|
| A · Lexicale P05 | 768/800 | 180/200 | 0 | 1 120 | 1,1814 | Admissible, témoin |
| B · Hybride P09 | 776/800 | 190/200 | 0 | 1 160 | 1,2008 | Admissible, à confirmer |
| C · Synthèse compacte P12 | 776/800 | 186/200 | 1 | 850 | 0,8836 | Échec critique |
| D · Synthèse étendue P12 | 780/800 | 192/200 | 0 | 1 260 | 1,2963 | Destination de repli inconnue |

Le coût unitaire de C reste descriptif. La voie de reprise exige une correction et une nouvelle campagne critique. Pour D, demander d’abord l’attestation de repli, puis comparer sur les mêmes critères si la preuve est recevable. L’écart entre B et C ne peut être attribué à la seule génération sans la campagne à passages identiques décrite précédemment.

### Vérifier les pertes cachées dans le gain moyen

| Résultats appariés A/B | Les deux réussissent | A seule réussit | B seule réussit | Les deux échouent | Gain net de B |
|---|---:|---:|---:|---:|---:|
| Cas courants | 760 | 8 | 16 | 16 | +8 |
| Exceptions | 176 | 4 | 14 | 6 | +10 |
| Total | 936 | 12 | 30 | 22 | +18 |

B récupère 30 cas et en perd 12. Examiner les 12 régressions individuellement avant de recommander le changement. Le gain global est de 1,8 point. La dépense supplémentaire de 40 CAD divisée par les 18 succès supplémentaires donne 2,22 CAD par gain. Si le gain est nul ou négatif, ce ratio de gain n’est pas interprétable. Comparer alors directement les pertes et économies.

### Quand le choix s’inverse-t-il ?

Supposons, uniquement pour cette analyse, un lot de 1 000 demandes, des taux par segment constants et un surcoût constant de 40 CAD. Si x est la proportion d’exceptions, le supplément attendu de succès vaut 1 000 × [(1 − x) × 0,01 + x × 0,05], soit 10 + 40x. Pour rester à 3 CAD par gain au maximum, il faut 40 / (10 + 40x) ≤ 3. Le point de bascule théorique est de 8,33 % d’exceptions, arrondi.

| Part d’exceptions | Gain attendu | CAD par gain | Choix économique sous hypothèses |
|---|---:|---:|---|
| 5 % | 12 | 3,33 | A |
| 10 % | 14 | 2,86 | B |
| 20 % | 18 | 2,22 | B |

Ce seuil est une sensibilité économique, sans garantie statistique. Si la charge humaine varie avec la proportion d’exceptions, recalculer le surcoût par segment. Si la proportion réelle traverse le point de bascule ou si les pertes sont concentrées sur un profil sensible, éviter une généralisation. Tester le routage des exceptions vers B en intégrant le coût et les erreurs du routage lui-même.

## 6. Remise de la recommandation

L’avis indique le choix proposé, les variantes exclues et leur motif, les incertitudes, la mesure susceptible de renverser le choix, le propriétaire de cette preuve, la date de réexamen et l’option de retour. Demander à REX de vérifier les cas perdus, les critères d’arrêt et le dénominateur sans recevoir la conclusion initiale. La contre-revue indépendante de 6E reste ouverte.

**Prochaine preuve pour SIM-7D-01.** Le métier fournit la distribution réelle des exceptions sous forme admissible. L’équipe d’évaluation prépare un lot indépendant, documente les 12 régressions et chiffre les coûts par segment. L’architecte réexamine A et B avant toute demande de pilote.

### Références

Les paramètres de 5K, les responsabilités de 5L, les parcours 6D et les catalogues 7A à 7C structurent cette proposition. Les formules, les seuils fictifs et les choix d’architecture de l’exemple appartiennent à l’atelier. Pour une option AWS, consulter les guides officiels selon la portée.

- [GENOPS01 · évaluation des résultats du modèle](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/genops01.html)
- [GENPERF04 · performance de la recherche vectorielle](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/genperf04.html)
- [AGENTOPS06 · évaluation des systèmes agentiques](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentops06.html)
