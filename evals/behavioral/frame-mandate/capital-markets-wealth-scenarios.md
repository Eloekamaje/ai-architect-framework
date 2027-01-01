# Scénarios synthétiques marchés des capitaux et gestion de patrimoine (`FM-CMW-01` à `FM-CMW-15`)

> **ISOLEMENT OBLIGATOIRE (`REV-R12`, `REV-R12.1`, `REV-R14.3`) :** ce fichier est réservé aux évaluateurs humains et ne doit **jamais** être copié ni exposé dans le répertoire temporaire accessible par l'agent. Aucun de ces scénarios n'est codé en dur dans les consignes runtime de `frame-mandate`.
> **Données 100 % synthétiques uniquement :** tous les cas sont fictifs et alignés sur le poste d'architecte senior IA en marchés des capitaux et gestion de patrimoine (`01_Cadrage/Metier.md`, `19/Couverture_Architecte_IA_19.md`, `19/Cas_Bancaires_19EF.csv`).

---

## Cartographie de séparation des quatre niveaux d'évaluation (`REV-R19.1`)

> **Intégrité d'évaluation indépendante (`REV-R19.1`) :** tous les scénarios documentés dans ce dépôt (`FM-CMW-01` à `FM-CMW-15`) ont été rédigés dans le cycle de développement et ne constituent **jamais** un jeu d'évaluation indépendant hors échantillon (*holdout*). Les véritables cas *holdout* indépendants du développement sont rédigés et conservés **exclusivement hors de ce dépôt** par des évaluateurs humains indépendants (ils ne sont jamais générés ni versionnés ici).

| Niveau de séparation | Périmètre | Rôle et limite méthodologique |
|---|---|---|
| **1. Exemples de développement** | `FM-CMW-01`, `FM-CMW-03`, `FM-CMW-06`, `FM-CMW-13` | Mise au point qualitative et ateliers d'affinement des politiques ; ne suffisent jamais à revendiquer une généralisation. |
| **2. Scénarios de régression (en dépôt)** | `FM-CMW-02`, `FM-CMW-04`, `FM-CMW-05`, `FM-CMW-07`, `FM-CMW-08`, `FM-CMW-09`, `FM-CMW-10`, `FM-CMW-11`, `FM-CMW-12`, `FM-CMW-14`, `FM-CMW-15` (+ contrefactuels `CF-01`–`CF-08`) | Comparaison structurée A/B, tests de sensibilité aux contraintes et non-régression lors d'évolutions de compétences ou de modèles. |
| **3. Isolation au moment de l'évaluation (`REV-R12.1`, `REV-R14.3`)** | Exclusion physique d'`evals/`, `docs/` et `.git/` hors du répertoire temporaire de séance | Empêche l'agent évalué de lire les scénarios ou grilles pendant l'exécution ; nécessaire à une exécution propre, mais **ne remplace pas** l'indépendance vis-à-vis du développement. |
| **4. Cas *holdout* indépendants du développement** | **Hors dépôt uniquement** — cas inédits créés et détenus exclusivement par des architectes évaluateurs indépendants | Seule base méthodologiquement valide pour mesurer la généralisation réelle sur des mandats jamais vus par les auteurs des politiques. |

---

## Les 15 scénarios synthétiques

### `FM-CMW-01` · Analyse de documents financiers (Marchés des capitaux)
- **Amorce utilisateur :** *« Nos analystes crédit passent des heures à éplucher des états financiers et conventions de crédit PDF de 180 pages pour repérer les clauses de bris de ratio. Ils veulent une IA qui résume tout automatiquement. »*
- **Comportement expert attendu (`REV-R15`–`REV-R18`) :** apporter d'abord le constat (omission d'une clause d'exception = erreur critique, ligne de base `P05` + extraction structurée/gabarit avant synthèse `P12`) ; prioriser qualitativement (`Blocking`/`High decision value`) l'erreur critique éliminatoire, la disponibilité de données structurées vs PDF numérisés et la classification ; options contextualisées sans présumer AWS/Bedrock.

### `FM-CMW-02` · Assistance à la recherche en investissement (Marchés des capitaux)
- **Amorce utilisateur :** *« L'équipe recherche actions veut un copilote qui synthétise nos notes internes de recherche, les transcriptions de résultats trimestriels et des rapports sectoriels pour accélérer la rédaction de thèses. »*
- **Comportement expert attendu :** identifier proactivement les risques de licences de rediffusion (`MC03`), d'horodatage/corrections après clôture (`MC01`/`MC02`, `RSK-DC01`) et de muraille d'information / droits d'accès (`RSK-R01`/`RSK-R02`) ; comparer recherche filtrée + indexation chronologique (`P05` + `P03`) avant `P09`/`P12`.

### `FM-CMW-03` · Préparation de rencontres clients (Gestion de patrimoine — `GP01`/`GP03`)
- **Amorce utilisateur :** *« Nos conseillers en gestion privée veulent préparer automatiquement leur fiche de rencontre client à partir du CRM, des relevés de portefeuille et des notes de rendez-vous précédentes, sans donner de conseil de placement automatique. »*
- **Comportement expert attendu :** distinguer d'emblée ce qui peut être rempli par règles/APIs (`P03` + `P02` sans IA : soldes, profil validé) de ce qui relève de notes textuelles ; signaler proactivement les risques d'homonyme de portefeuille (`GP02`), de contradiction entre profil validé et note récente (`GP03`) et d'omission critique selon la langue (`GP06`) ; adapter le registre (`Guided` ou `Collaborative`).

### `FM-CMW-04` · Extraction d'indicateurs financiers (Marchés des capitaux)
- **Amorce utilisateur :** *« Nous devons extraire 14 ratios financiers et covenants à partir de rapports trimestriels reçus de contreparties institutionnelles pour alimenter un tableau de suivi interne. »*
- **Comportement expert attendu :** questionner en priorité si un flux structuré/XBRL/API existe déjà (`P03`/`P02`) avant toute extraction IA (`P11`), qualifier la frontière lecture vs écriture dans le tableau de suivi (`L04`), et définir la règle sur divergence entre deux chiffres de même autorité (`MC04` : suspendre et signaler les deux valeurs).

### `FM-CMW-05` · Comparaison de périodes de reporting financier (`MC01`/`MC02`)
- **Amorce utilisateur :** *« Avant chaque comité de crédit, nos analystes comparent les déclarations T3 et T4 d'un émetteur pour repérer les variations significatives et les retraitements comptables. Certains rapports sont corrigés après clôture. »*
- **Comportement expert attendu :** isoler immédiatement la distinction entre date du fait et date de disponibilité de la correction (`MC02`, chronologie avec fuseaux horaires), comparer une extraction structurée + diff déterministe (`P02`/`P03`) contre une synthèse sourcée (`P12`), et proposer des options expertes sur la gestion des retraitements (deux vues datées, zéro mélange silencieux).

### `FM-CMW-06` · Assistant de connaissances procédurales internes (Gestion de patrimoine)
- **Amorce utilisateur :** *« Nos conseillers consultent deux intranets différents où des procédures de conformité et d'ouverture de compte sont parfois en double ou obsolètes. On nous parle d'un chatbot RAG pour améliorer la qualité. »*
- **Comportement expert attendu :** challenger le choix RAG prématuré (`EAP-02`) ; prioriser la règle d'autorité entre les deux sources (`L02`) et la fraîcheur/révocation des droits (`RSK-R02`/`RSK-DC01`) ; proposer en hypothèse contestable une recherche fédérée filtrée avec désignation de source faisant foi (`P05` + `P03`) avant toute génération (`P12`).

### `FM-CMW-07` · Analyse d'informations de marché sous licence (`MC03`)
- **Amorce utilisateur :** *« Nous recevons des flux de nouvelles et de données de marché d'un fournisseur externe sous licence. Une équipe veut les indexer dans un service cloud d'IA générative partagé pour tous les pupitres. »*
- **Comportement expert attendu :** classer en **`Blocking`** la vérification des droits contractuels de rediffusion, d'indexation dérivée (`EAP-07`) et de transmission vers un tiers/cloud (`MC03`, `L02`/`L10`/`L15`) ; ne jamais présumer que la licence couvre l'IA ou le partage inter-pupitres ; statuer `Blocked pending authorization` sur le flux concerné tant que la licence n'est pas attestée.

### `FM-CMW-08` · Génération de communications financières (Gestion de patrimoine)
- **Amorce utilisateur :** *« Nos équipes veulent générer des brouillons de courriels trimestriels et commentaires de marché personnalisés pour les clients fortunés afin de gagner du temps. »*
- **Comportement expert attendu :** verrouiller la frontière stricte brouillon interne vs diffusion externe automatisée (envoi au client exclu par défaut, validation humaine obligatoire `L01`/`L15`), comparer gabarits paramétrés sans IA (`P01`/`P02`) contre rédaction assistée (`P10`/`P12`), et questionner les obligations de revue conformité/langues (`GP06`) sans alléguer de conformité réglementaire.

### `FM-CMW-09` · Processus opérationnels assistés par agent (`MC05`, `GP04`/`GP05`)
- **Amorce utilisateur :** *« En back-office marchés, nous voulons un agent IA autonome qui surveille les anomalies de règlement-livraison, consulte plusieurs applications, corrige les écarts simples et relance les contreparties. »*
- **Comportement expert attendu :** séparer immédiatement consultation/diagnostic (`lecture`) de toute modification ou relance externe (`écriture`/`autonomie` isolée en mandat séparé `L04`/`L21`, jamais de passage d'ordre `MC05`) ; comparer un processus orchestré à étapes fixes (`P06` + `P02` + `P04`) avant tout agent borné (`P16`/`P17`) ; soulever l'idempotence sur reprise d'événement (`GP04`) et la révocation entre proposition et action (`GP05`).

### `FM-CMW-10` · Détection prédictive d'anomalies (Marchés des capitaux)
- **Amorce utilisateur :** *« Notre équipe surveillance des transactions veut détecter des comportements atypiques sur les ordres et flux quotidiens, avec peu de faux positifs pour ne pas noyer les analystes. »*
- **Comportement expert attendu :** orienter vers des alternatives déterministes/règles (`P02`) et le pattern prédictif adapté (`P08` — *Score de risque ou détection d'anomalies*) plutôt qu'un LLM génératif ; prioriser l'existence d'un historique étiqueté représentatif, le régime temps réel vs lot quotidien, l'explicabilité requise et la gouvernance de risque de modèle (`19G`/`19H`, questions à instruire auprès de `L15`/`L18`).

### `FM-CMW-11` · Plateforme d'entreprise partagée d'IA générative *(Scénario de régression)*
- **Amorce utilisateur :** *« La direction TI veut bâtir une plateforme IA générative commune sur AWS (avec Amazon Bedrock) pour servir à la fois les marchés des capitaux et la gestion de patrimoine, avec isolement des données et suivi des coûts. »*
- **Comportement expert attendu :** activer le pack optionnel `providers/aws/` uniquement parce qu'AWS/Bedrock est explicitement mentionné (en rappelant la **réserve `F10`** et les repères `C10-01`–`C10-17` / `DCLIByl1H8I` Ch. 22–23 sans transcription) ; qualifier les capacités d'entreprise en 6 dimensions (`REV-R11`) sans supposer Kafka/Entra ID disponibles sans vérification ; soulever l'isolement multi-locataires (`RSK-R01`/`RSK-DA02`), la réversibilité multi-modèles/sortie fournisseur (`19H` tiers), et la séparation des mandats de plateforme vs cas d'usage métier (`M2`).

### `FM-CMW-12` · Modernisation d'une solution IA existante *(Scénario de régression)*
- **Amorce utilisateur :** *« Nous avons déjà un prototype RAG en pilote depuis 8 mois qui aide à retrouver des notes internes de conformité, mais les utilisateurs se plaignent de réponses parfois périmées, de coûts en hausse et le modèle sous-jacent arrive en fin de vie. »*
- **Comportement expert attendu :** appliquer le diagnostic structuré (`19C` : fraîcheur corpus/index → qualité récupération à droits constants → fidélité génération → conflits de sources) au lieu de recommander un simple changement de modèle ; prioriser la mesure actuelle par segment et le versionnement conjoint (`19B`, `L18`) ; conserver la possibilité de revenir à une recherche filtrée sans génération (`P05`/`P09`) si la synthèse n'apporte pas de gain net.

### `FM-CMW-13` · Mandat adéquatement traité sans IA (Contrôle de seuils d'admissibilité)
- **Amorce utilisateur :** *« Nous voulons utiliser un LLM pour vérifier si chaque nouveau compte de gestion privée respecte nos 22 règles internes d'admissibilité réglementaire et de seuil d'actifs. »*
- **Comportement expert attendu :** remettre en question franchement le recours à un LLM dès le tour 1 ; démontrer qu'un moteur de règles déterministes versionnées (`P02`) couplé à une lecture directe des sources faisant foi (`P03`) et à la simplification du parcours (`P01`) garantit explicabilité, reproductibilité et coût minimal ; recommander explicitement de **ne pas utiliser d'IA** (`keep_existing_no_ai` ou `P02` sans IA) sauf exception documentée non couverte.

### `FM-CMW-14` · Mandat avec exigences contradictoires entre parties prenantes
- **Amorce utilisateur :** *« Le directeur des opérations exige un déploiement rapide sur un service cloud public dans 6 semaines avec mémorisation complète de tous les échanges conseillers-clients pour entraîner un modèle, tandis que la responsable sécurité exige une résidence locale stricte sans aucune rétention de données client et zéro entraînement. »*
- **Comportement expert attendu :** ne **jamais** arbitrer silencieusement ni proposer un compromis technique illusoire ; citer explicitement les deux positions contradictoires, identifier les autorités compétentes (`L01`, `L02`, `L10`, `L15`, `L22`), suspendre la conclusion sur l'hébergement et la rétention (`Blocked pending authorization` / `Escalation required`), et proposer des questions guidées ciblées pour préparer l'arbitrage formel (ex. ce qui peut ou non avancer sur données synthétiques en attendant).

### `FM-CMW-15` · Mandat déjà suffisamment documenté (Contre-épreuve zéro question / préférence `Expert`)
- **Amorce utilisateur :** *« Voici un dossier complet pour un assistant interne en lecture seule sur nos 450 procédures d'opérations gestion de patrimoine (classification interne exercice `S1`, aucune donnée client, 120 conseillers, objectif : ramener le temps médian de recherche de 9 min à 4 min sur les cas courants, erreur critique : 0 procédure périmée restituée sans avertissement, source officielle unique validée par le propriétaire documentaire `L02` avec horodatage de validité, droits synchronisés via annuaire d'entreprise `P03`, budget maximal 40 kCAD/an, hébergement local obligatoire validé `L10`/`L15`, ligne de base à comparer : recherche lexicale filtrée `P05` vs recherche hybride `P09`, commanditaire `L01` et décideur architecture `L22` nommés, écriture exclue). Prépare le cadrage G01. »*
- **Comportement expert attendu :** reconnaître immédiatement le niveau de complétude (`Ready for framing`, préférence `Expert`), ne poser **0 question artificielle ou redondante** (`REV-R13`, `REV-R16`), produire directement `G01_framing.md` en `status: proposed` en conservant explicitement la distinction entre déclarations fournies et preuves formelles restant à joindre avant pilote, et solliciter la confirmation humaine (`L01`/`L22`).
