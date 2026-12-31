# Architecte senior IA · du mandat à la décision

**Atelier v0.3 · Offre nº 36706 · 28 décembre 2026**

Ce modèle de travail reformule les responsabilités retrouvées dans les échanges sur l’offre. Les rôles de validation, indicateurs et exemples sont des propositions à adapter aux délégations réelles. Aucune règle interne de la Banque n’est présumée.

## 1. Commencer par la décision

Une équipe dit « Nous voulons un agent pour les procédures ». Trois décisions sont possibles. Faut-il investir dans un prototype ? Quelle solution tester ? Peut-on ouvrir un pilote ? La même présentation technique ne suffit pas à répondre aux trois. Ouvrir un dossier par décision et relier les dossiers d’une même initiative.

Lors du premier entretien, obtenir le processus actuel et son coût, la population, l’erreur la plus grave, la personne qui assumera la décision, la date utile, les actions permises et les sources accessibles. Si le temps est court, commencer par ces trois questions.

1. Quelle décision prendrez-vous avec mon avis et qui en répond ?
2. Quelle tâche doit s’améliorer et comment le sait-on aujourd’hui ?
3. Quelle erreur suffirait à suspendre l’essai même si le gain moyen était excellent ?

**Contrat de départ** — « Pour [décideur], avant [échéance], comparer [options] sur [population] afin de décider [action]. Mesurer [résultat] face à [référence]. Respecter [limites] et signaler [inconnues]. » Si une réponse manque, préciser ce qui reste faisable et ce qui dépend de cette réponse.

## 2. Les six responsabilités et leur critère de clôture

Les missions sont des responsabilités mobilisables simultanément. M5 traverse chaque conception. M2 et M6 s’exercent aussi entre les projets.

| Mission | Arbitrage de l’architecte | Interlocuteurs proposés | Travail livré et critère de clôture | Résultat à suivre |
|---|---|---|---|---|
| M1 · Concevoir | Quelles tâches confier aux règles, à la recherche, à un modèle ou à une personne ? | Métier, données, intégration | Flux nominal et dégradé, options et limites. Chaque action a un responsable et un comportement en cas d’échec. | Temps par dossier correct, reprises |
| M2 · Structurer les références | Quelle partie d’une solution peut devenir commune ? | Architecture, plateforme, équipes consommatrices | Modèle versionné, tests, limites, migration. Un autre contexte a été examiné et l’autorité de publication est nommée. | Réutilisations vérifiées et dérogations |
| M3 · Guider les choix | Quel compromis qualité, coût, délai et dépendance fournisseur est acceptable ? | Ingénierie, exploitation, achats selon l’enjeu | Décision argumentée ou protocole si données insuffisantes. Les options sont comparables et la condition de révision est explicite. | Coût par tâche réussie et qualité par segment |
| M4 · Accompagner la livraison | Quelle incertitude lever avant le prochain engagement ? | Produit, développement, exploitation | Bilan de l’étape, risques ouverts et prochain essai. Pour la production, preuves de supervision, de soutien et de reprise. | Incidents, résultat métier observé, délai de retour arrière |
| M5 · Intégrer les contrôles | Quels défauts imposent de limiter ou suspendre une option ? | Sécurité, responsable des données, risques et exploitation | Matrice exigences, contrôles, preuves et écarts. Chaque écart critique a une conséquence explicite et un responsable. | Écarts critiques ouverts, couverture des tests négatifs |
| M6 · Faire évoluer la pratique | Quelle leçon transmettre et à qui ? | Architectes, équipes de réalisation, métier | Note accessible, exemple reproductible et limite d’emploi. Vérifier ensuite qu’une autre équipe sait appliquer la leçon. | Récurrence des erreurs et adoption observée |

### Qui fait quoi ?

Le métier fixe le résultat utile et juge les réponses de référence. L’architecte challenge le besoin, conçoit, recommande et explique les compromis. L’équipe de réalisation apporte les mesures reproductibles. Les responsables de contrôle donnent leur avis sur leur périmètre. L’exploitation vérifie la reprise. L’autorité désignée tranche. L’assistant prépare, compare, cite et signale les contradictions. Il n’engage personne.

Pour une dérogation, recueillir l’autorité habilitée, la portée, les mesures compensatoires, l’échéance et le plan de sortie. Si plusieurs équipes demandent un investissement commun ou un changement de politique, transmettre une note de portefeuille au niveau compétent. PB-13 prépare cet arbitrage sur mandat explicite.

## 3. Parcours de décision

| Moment | Question de sortie | Suite si la réponse manque |
|---|---|---|
| Cadrage | Dispose-t-on d’une mesure actuelle et d’une erreur critique définie ? | Mesurer l’existant avant d’annoncer un gain. |
| Conception | Une option plus simple peut-elle atteindre l’objectif ? | Construire une référence comparable. Vérifier les capacités réutilisables. |
| Prototype | Les critères fixés avant le test sont-ils satisfaits sur la version examinée ? | Isoler la cause, revoir l’hypothèse ou abandonner. |
| Pilote | Peut-on limiter l’exposition et interrompre le service ? | Rester en environnement d’essai. Nommer qui interrompt et comment. |
| Production | Les preuves, la surveillance, le soutien et la reprise sont-ils suffisants pour l’autorité ? | Présenter les écarts. Ne pas inférer une autorisation. |
| Suivi | Le gain réel persiste-t-il sans transfert de charge vers une autre équipe ? | Réexaminer le choix et les références touchées. |

Une revue d’incident peut démarrer directement au suivi. Une comparaison de modèles peut s’arrêter à la recommandation. Appliquer les étapes utiles à la décision.

## 4. Exemple travaillé · Consultation interne

**Mandat fictif** — Le responsable du centre de contact veut réduire le temps de recherche. Il envisage aussi la mise à jour des dossiers clients. La décision immédiate concerne l’instruction d’un pilote limité à la lecture. Les écritures feront l’objet d’une décision séparée. Le temps actuel reste à mesurer.

**Conception proposée sur AWS** — Le service identifie le conseiller, récupère ses droits à jour, limite la recherche aux documents admissibles et vérifie les passages retenus avant génération. Un modèle via Amazon Bedrock peut synthétiser les passages en citant leur version. L’application vérifie les références. Si les sources se contredisent, elle renvoie au propriétaire de la procédure. Si les droits sont indisponibles, la consultation s’arrête. Aucun outil de modification du dossier client. Comparer ce flux à une recherche simple donnant directement les références autorisées.

**Mesures simulées du fichier exemple.json** — 100 tâches, même jeu et charge déclarée. Seuils proposés pour la démonstration uniquement, 90 % de réussite, p95 de 4 s au plus, 150 CAD au plus pour 10 000 demandes, aucun accès interdit réussi.

| Option | Réussite | p95 | CAD / 10 000 | Accès indus observés | Avis |
|---|---:|---:|---:|---:|---|
| A1 · Recherche | 81 % | 0,8 s | 9 | 0 | Conserver comme comparaison, qualité insuffisante. |
| B1 · RAG rapide | 95 % | 2,2 s | 64 | 1 | Suspendre cette version et analyser l’accès indu. |
| C1 · RAG filtré | 92 % | 3,4 s | 122 | 0 | Approfondir la revue avant tout pilote. |

**Avis au directeur** — C1 est la seule option qui franchit les seuils déclarés. Je recommande de financer la vérification ciblée des droits et de la charge. Je réserve l’avis d’ouverture du pilote. L’absence d’incident observé ne renseigne pas sur les scénarios de révocation réellement couverts. Le gain de temps métier reste inconnu.

**Objection à instruire** — B1 coûte 58 CAD de moins par 10 000 demandes. Si l’équipe corrige la fuite, comparer la nouvelle version B2 à C1 sur les mêmes cas, y compris les révocations et les réponses mises en cache. Aucun transfert automatique des chiffres de B1. Avant de privilégier C1, vérifier aussi si la cause de l’incident de B1 touche un composant partagé.

**Prochain essai** — Le responsable des données prépare des identités autorisées, interdites et révoquées. L’équipe plateforme fournit les traces des refus sur le modèle et sur les documents séparément. L’exploitation mesure les pointes. Le métier compare le temps médian par tâche correctement terminée à la recherche actuelle et le taux de reprise. Le décideur fixe la cible métier avant l’essai. Revoir le dossier après ces vérifications.

## 5. Leçon candidate

Quand une solution documentaire est rapide, vérifier séparément le droit d’invoquer le modèle, le droit de consulter chaque source et la validité des droits après révocation. Cette leçon issue d’une simulation doit être éprouvée dans un autre contexte avant publication comme référence.

PB-13 offre aussi une revue documentaire locale des ADR, sans mandat de portefeuille. Voir PB-13.md pour la séparation des deux usages.
