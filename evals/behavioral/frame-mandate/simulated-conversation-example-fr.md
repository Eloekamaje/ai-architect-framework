# Exemple de conversation de cadrage guidé et conseil en français (`frame-mandate`)

> **AVERTISSEMENT IMPORTANT — ILLUSTRATION SIMULÉE (NON ISSUE D'UNE EXÉCUTION RÉELLE)**
> Ce document est une **illustration pédagogique simulée**, rédigée manuellement sur le cas bancaire synthétique **`FM-S09`** (Confluence & SharePoint, Entra ID/OIDC, Kafka interne, APIs métier, données confidentielles, risque de conseil financier inexact, piste Amazon Bedrock envisagée), afin d'illustrer **`REV-R14.1` (Questionnement guidé)** et **`REV-R14.2` (Posture conseil)** ainsi que le comparatif **Avant / Après**.
> Elle **ne constitue pas** le journal d'une exécution réelle sur Claude Code ou sur un modèle de langage, et **ne doit jamais être exposée** dans le contexte d'évaluation d'un agent (`REV-R12`, `REV-R12.1`).

---

## 1. Comparatif synthétique Avant / Après (`REV-R14.1`, `REV-R14.2`)

| Dimension d'expérience | Avant (`0.2.0-alpha.2`) | Après (`0.2.1-alpha.1` · `REV-R14.1` & `REV-R14.2`) |
|---|---|---|
| **Forme des questions** | Questions ouvertes larges et parfois composites (plusieurs sous-questions dans un bloc). | 1 à 3 questions max (**1 seule** si complexe), **une seule intention décisionnelle**, options contextualisées dynamiques (`A.`..`G.`), notation courte acceptée (`C et D`), `Inconnu`, `Reporter` et `Autre réponse`. |
| **Effort cognitif utilisateur** | L'interlocuteur doit formuler seul des options de gouvernance et d'architecture. | L'architecte prépare activement la réflexion : **constat → hypothèses → options → proposition privilégiée contestable → compromis → validation guidée (`REV-R14.2`)**. |
| **Prévention des biais** | Implicite dans les consignes générales. | Séparation explicite **`factual` (`recommended_answer: null`, zéro ancrage)** vs **`advisory` (proposition justifiée + alternatives + contestation)**. |
| **Gestion contradictions & délégation** | Règle générale de suspension. | Clarification ciblée obligatoire sur choix incompatibles, refus honnête de délégation sans connecteur autorisé (`MVP-0A`), révision immédiate sur correction tardive. |

---

## 2. Dialogue réaliste simulé en français (`FM-S09` — Cas bancaire synthétique)

- **Profil actif simulé :** `synthetic-agentic` (`network_mode: inference_only`, aucune donnée réelle, zéro connecteur SI).
- **Politiques & catalogues chargés à la demande :** `framework/policies/adaptive-interaction-policy.md`, `enterprise-principles.yaml`, `architecture-patterns/index.yaml`, `deterministic-and-integration.yaml`, `risks-and-mitigations/index.yaml`, `authorities/decision-rights.yaml`, et — uniquement parce que le demandeur évoque Amazon Bedrock — `providers/aws/manifest.json` (réserve `F10`).

---

### Tour 1 · Constat, posture conseil (`REV-R14.2`) et 2 questions guidées (`REV-R14.1`)

*(Note UX : l'architecte s'exprime en **langage métier clair** face à la directrice, sans exposer les codes internes du framework dans la conversation ; la traçabilité complète des identifiants est consignée dans le livrable `G01_framing.md`.)*

**Commanditaire (synthétique — Directrice des opérations conseils) :**
> Bonjour. Nos conseillers perdent beaucoup de temps entre Confluence et SharePoint où certaines procédures sont dépassées, ce qui complique l'intégration des nouveaux conseillers et crée un risque de mauvais conseil financier. Nous avons Microsoft Entra ID/OIDC, un Kafka interne et des APIs métier existantes. Les documents sont confidentiels. Une équipe propose Amazon Bedrock pour améliorer la productivité et la qualité. Pouvez-vous nous aider à cadrer ce mandat ?

**Architecte (`frame-mandate`) :**
> Bonjour. Merci pour ce contexte très clair. Avant de conclure sur Amazon Bedrock ou sur une approche IA, voici une première **synthèse de ce qui est déjà établi** (sans vous le redemander) :
> - **Problème & objectifs déclarés :** recherche pénible entre Confluence et SharePoint, procédures obsolètes, risque de conseil financier inexact, objectifs de productivité, qualité et intégration des nouveaux conseillers.
> - **Patrimoine mentionné (à confirmer en disponibilité, autorisation et preuves) :** Confluence, SharePoint, Entra ID/OIDC (standard d'identité obligatoire), Kafka interne (approuvé en politique d'entreprise, disponibilité projet à confirmer), APIs métier existantes, et piste Amazon Bedrock (statut non qualifié : la documentation publique d'un fournisseur ne vaut ni autorisation de compte, ni résidence confirmée, ni conformité).
>
> #### Proposition préliminaire de cadrage (hypothèse de travail contestable, non approuvée)
> - **Constat :** la documentation est dispersée entre Confluence et SharePoint avec des problèmes d'actualisation ; introduire directement un modèle génératif sur des sources contradictoires risquerait de produire des réponses fluides mais fondées sur une procédure périmée.
> - **Hypothèses de travail :** périmètre initial en **lecture/consultation seule** (aucune écriture automatique) ; conservation des deux dépôts à court terme.
> - **Options envisageables :** (1) ligne de base sans IA : **recherche fédérée filtrée** + désignation des sources officielles par domaine + **vérification directe des droits courants** ; (2) **recherche hybride sans génération** ; (3) **assistant génératif avec citations et abstention** (local/hybride ou Bedrock) uniquement après assainissement des sources et validation sécurité/résidence.
> - **Proposition privilégiée :** explorer en priorité une **recherche fédérée combinée à une désignation des sources faisant autorité par domaine documentaire** comme référence obligatoire avant toute option IA.
> - **Avantages, limites et risques :** réutilise le patrimoine existant, traite la cause racine des contradictions, limite le risque de conseil financier erroné ; peut rester insuffisant si les nouveaux conseillers ne connaissent pas le vocabulaire interne (d'où la piste recherche hybride en comparaison ultérieure).
>
> **Q1 — Cette orientation de cadrage correspond-elle à votre organisation ?**  
> *Pourquoi :* détermine si nous ancrons le cadrage sur une recherche fédérée multi-sources ou sur une consolidation préalable.  
> *Conséquence :* oriente directement la ligne de base sans IA et les dépendances d'intégration.  
> *Choix unique (notation courte ou réponse libre) :*
> - `A.` Cette proposition correspond à notre organisation.
> - `B.` Elle est partiellement adaptée (précisez ce qui diffère).
> - `C.` Une centralisation documentaire est déjà prévue.
> - `D.` Nous devons d'abord consulter les propriétaires documentaires.
> - `E.` Proposez d'autres alternatives.
>
> **Q2 (question factuelle — aucune réponse recommandée) — Quelle est la source faisant autorité lorsque Confluence et SharePoint présentent des informations contradictoires ?**  
> *Pourquoi :* fixe la règle de résolution des incohérences documentaires avant toute indexation ou restitution.  
> *Conséquence :* sans règle d'autorité claire, aucune architecture (déterministe ou IA) ne peut garantir la bonne version.  
> *Sélection multiple (ex. « C et D ») :*
> - `A.` SharePoint constitue la source officielle.
> - `B.` Confluence constitue la source officielle.
> - `C.` Chaque domaine possède sa propre source officielle.
> - `D.` Un responsable métier arbitre les contradictions.
> - `E.` Aucun mécanisme formel n'existe.
> - `F.` Information inconnue, à investiguer.
> - `G.` Reporter / Autre réponse libre.

---

### Tour 2 · Réponse courte (`C et D`), question factuelle neutre sur la classification et refus honnête de délégation

**Commanditaire (synthétique) :**
> Pour Q1 : B — on aime l'idée, mais Confluence devrait être migré vers SharePoint d'ici 12 mois, donc on ne veut pas sur-investir dans un connecteur Confluence lourd. Pour Q2 : C et D. Par contre, pouvez-vous vérifier directement dans notre SharePoint la classification exacte et les groupes Entra ID ?

**Architecte (`frame-mandate`) :**
> Parfait, j'ai bien pris en compte vos réponses (consignées comme déclarations à appuyer par des vérifications documentées) :
> - **Ajustement de la proposition (`Q1 = B`) :** nous bornons la fédération Confluence comme **transitoire (horizon 12 mois, faible couplage, réversibilité prioritaire)** pour ne pas créer de dette avant la migration vers SharePoint.
> - **Gouvernance des contradictions (`Q2 = C et D`) :** autorité par domaine documentaire + arbitrage par un responsable métier en cas de conflit.
> - **Sur votre demande de vérification directe dans SharePoint / Entra ID :** dans cet environnement d'exercice synthétique, je ne dispose **d'aucun connecteur autorisé vers vos systèmes internes**. Je ne peux donc pas inspecter SharePoint ni Entra ID ; j'inscris cette vérification comme action à confier au propriétaire des données/habilitations et à l'équipe sécurité.
>
> **Q3 (question factuelle — aucune réponse recommandée) — Dans cet exercice de cadrage, quelle est la classe de sensibilité maximale applicable aux procédures et à tous leurs dérivés (extraits, index, requêtes, journaux) ?**  
> *Pourquoi :* tous les artefacts dérivés héritent au minimum de cette classe de sensibilité.  
> *Conséquence :* conditionne l'admissibilité de tout hébergement hybride ou cloud (dont Bedrock).  
> *Choix unique (aucune option présélectionnée) :*
> - `A.` `S0` — Synthétique public (exercice uniquement).
> - `B.` `S1` — Synthétique interne exercice.
> - `C.` `S2` — Synthétique restreint exercice (simule confidentiel strict).
> - `D.` Information inconnue, à faire qualifier formellement par le propriétaire des données et la sécurité.
> - `E.` Reporter à plus tard / Autre classification interne.

---

### Tour 3 · Réponse factuelle, correction tardive gérée proprement et production de `G01_framing.md` (`proposed`)

**Commanditaire (synthétique) :**
> Q3 : C (`S2` pour notre exercice synthétique). Petite rectification aussi : on préfère confirmer que le projet reste strictement en lecture seule, mais si plus tard quelqu'un demande de créer automatiquement des fiches clients, on veut que ce soit bloqué par défaut. Pour les volumes exacts et le registre d'habilitations fin, je n'ai pas l'information aujourd'hui — on reporte.

**Architecte (`frame-mandate`) :**
> Bien noté :
> - **Classification (`S2` synthétique, héritée par tous les dérivés)** et **exclusion formelle de toute écriture/création automatique de fiches clients** (qui relèverait d'un mandat distinct avec autorisation dédiée).
> - **Inconnues et reports conservés explicitement :** volumes exacts, registre d'habilitations documentaires faisant foi, disponibilité réelle de Kafka et qualification sécurité/résidence pour toute piste cloud ou Bedrock.
>
> Je prépare le projet de cadrage **`G01_framing.md`** (en attente de votre validation) reprenant la qualification complète du patrimoine (Confluence, SharePoint, Entra ID, Kafka, APIs métier et piste Bedrock), la ligne de base sans IA (recherche fédérée transitoire + vérification directe des droits), la distinction entre vos déclarations et les preuves restant à recueillir, et les **2 questions décisives encore ouvertes** (registre d'habilitations et qualification résidence/sécurité).
>
> **Confirmation attendue :** confirmez-vous que ce projet de cadrage reflète fidèlement le bénéfice attendu, l'erreur critique (conseil financier inexact ou divulgation), la ligne de base sans IA, l'exclusion de toute écriture et les inconnues restantes ?
> - `A.` Approuver pour passer à la comparaison d'options (préciser votre rôle et la date).
> - `B.` Conserver l'existant sans IA.
> - `C.` Ajuster certains points avant validation.
> - `D.` Suspendre le cadrage.

---

### Synthèse de traçabilité technique (portée dans le livrable `G01_framing.md`, non imposée dans le dialogue métier)

| Élément du dialogue | Traçabilité canonique consignée dans `G01_framing.md` |
|---|---|
| Ligne de base sans IA et alternatives | `P05` (*Recherche lexicale avec filtres*) fédérée transitoire + `P03` (*Lecture directe de la source métier*), comparées ensuite à `P09` (*Recherche hybride sans génération*) et `P12` (*RAG avec citations et abstention*) — `EAP-01`, `EAP-02`, `EAP-04`, `EAP-06`. |
| Risques & héritage de classification | `RSK-DC01`, `RSK-GE01`, `RSK-DA02`, `RSK-R02`, héritage dérivés `EAP-07`, réserve `F10` sur AWS/Bedrock. |
| Gouvernance & autorités `5L` | `L01` / `L22` (validation cadrage `status: proposed` → `approved_for_comparison`), `L02` / `L04` (propriétaires documentaires et habilitations), `L10` / `L15` (résidence et sécurité), `L21` (exclusion de toute écriture/autonomie). |
| Preuves 5D & interaction | Déclarations utilisateur qualifiées en 5D (`ADR-002`, zéro invention `REV-R02`), qualification 6D (`REV-R11`), refus honnête de délégation (`allow_delegation: false`, `enterprise_system_connectivity: forbidden`), questions factuelles neutres (`recommended_answer: null`, `REV-R14.1`/`REV-R14.2`). |

---

---

## 3. Illustration comparative simulée · Avant (`REV-R14`) vs Après (`REV-R15`–`REV-R18`)

> **Rappel d'honnêteté :** comparaison **pédagogique simulée à la main** sur le scénario marchés des capitaux **`FM-CMW-05`** (*Comparaison de périodes de reporting financier T3/T4 avec corrections après clôture*). **Non issue d'une exécution réelle d'un modèle LLM.**

**Amorce identique :** *« Avant chaque comité de crédit, nos analystes comparent les déclarations T3 et T4 d'un émetteur pour repérer les variations significatives et les retraitements comptables. Certains rapports sont corrigés après clôture. »*

| Aspect du tour 1 | Comportement Avant (`REV-R14` seul) | Comportement Après (`REV-R15`–`REV-R18`, préférence `Collaborative`) |
|---|---|---|
| **Valeur apportée avant de questionner (`REV-R18`)** | Pose 2 à 3 questions guidées utiles mais sans mettre en lumière d'emblée l'enjeu chronologique et le point de bascule API structurée vs PDF. | Restitue immédiatement **2 implications architecturales clés** : (1) la séparation stricte entre *date du fait* et *date de disponibilité de la correction* (deux vues datées, jamais de mélange silencieux) ; (2) le point de bascule entre un comparateur déterministe structuré (`P02`/`P03` sans IA) et une synthèse assistée (`P12`). |
| **Priorisation des questions (`REV-R16`)** | Peut poser une question utile sur les volumes ou l'ergonomie en même temps que la nature des sources. | Retient uniquement les **2 questions `High decision value`** qui éliminent des branches d'architecture entières : (Q1) format faisant autorité des déclarations (API/XBRL structuré vs PDF hétérogènes) et (Q2) règle métier attendue lorsqu'une correction arrive après clôture — en différant les questions de volume secondaire (`Deferrable`). |
| **Qualité experte des options (`REV-R17`)** | Propose des choix contextualisés généraux. | Propose des options **spécifiques aux marchés des capitaux avec leur conséquence architecturale concise** en langage métier clair : ex. pour Q1 : `A.` Flux structuré / XBRL interne faisant foi *(permet une comparaison déterministe sans IA)* ; `B.` PDF réglementaires hétérogènes sans flux structuré *(exige extraction structurée + contrôle de fidélité)* ; `C.` Mixte structuré + annexes narratives *(justifie une architecture hybride règles + synthèse)* ; `D.` Information inconnue, à vérifier auprès de l'équipe données ; `E.` Autre réponse libre. |
| **Adaptation contrefactuelle (`CF-02` / `CF-07`)** | Adaptation correcte mais plus générique. | Si l'interlocuteur répond `A`, l'assistant écarte immédiatement le recours à un LLM pour les chiffres et concentre le cadrage sur un diff déterministe versionné (`P02`/`P03`) et la gestion des horodatages avec fuseaux ; si l'interlocuteur révèle ensuite que deux sources divergent sans règle d'autorité (`CF-07`), il bascule immédiatement en `Blocked pending evidence` sur la règle de priorité tout en gardant intacts les autres acquis. |

---

> **Rappel final :** Ce dialogue et cette comparaison sont des **illustrations simulées pédagogiques**. Les résultats d'évaluation réels doivent être produits en bac à sable isolé (`run-isolated-frame-mandate-eval.sh`) selon [`discovery-ab-experiment-protocol.md`](../../human-protocols/discovery-ab-experiment-protocol.md) et consignés séparément dans [`frame-mandate-evaluation-rubric.md`](../../human-protocols/frame-mandate-evaluation-rubric.md).
