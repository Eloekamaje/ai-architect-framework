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

**Commanditaire (synthétique — Directrice des opérations conseils) :**
> Bonjour. Nos conseillers perdent beaucoup de temps entre Confluence et SharePoint où certaines procédures sont dépassées, ce qui complique l'intégration des nouveaux conseillers et crée un risque de mauvais conseil financier. Nous avons Microsoft Entra ID/OIDC, un Kafka interne et des APIs métier existantes. Les documents sont confidentiels. Une équipe propose Amazon Bedrock pour améliorer la productivité et la qualité. Pouvez-vous nous aider à cadrer ce mandat ?

**Architecte (`frame-mandate`) :**
> Bonjour. Merci pour ce contexte très clair. Avant de conclure sur Amazon Bedrock ou sur une approche IA, voici une première **synthèse de ce qui est déjà établi** (sans vous le redemander) :
> - **Problème & objectifs déclarés :** recherche pénible entre Confluence et SharePoint, procédures obsolètes, risque de conseil financier inexact, objectifs de productivité, qualité et intégration des nouveaux conseillers.
> - **Patrimoine mentionné (à qualifier sur 6 dimensions `REV-R11`) :** Confluence, SharePoint, Entra ID/OIDC (`mandatory` dans le profil actif), Kafka interne (`approved` dans le profil), APIs métier (`preferred`), piste Amazon Bedrock (`unknown`, **réserve `F10`** active : la documentation publique AWS ne vaut ni qualification de compte, ni résidence confirmée, ni conformité).
>
> #### Proposition préliminaire de cadrage (`REV-R14.2` — hypothèse de cadrage contestable, non approuvée)
> - **Constat :** la documentation est dispersée entre Confluence et SharePoint avec des problèmes d'actualisation ; introduire directement un modèle génératif sur des sources contradictoires risquerait de produire des réponses fluides mais fondées sur une procédure périmée (`RSK-DC01`, `RSK-GE01`).
> - **Hypothèses de travail :** périmètre initial en **lecture/consultation seule** (aucune écriture automatique) ; conservation des deux dépôts à court terme.
> - **Options envisageables :** (1) ligne de base sans IA : **recherche fédérée filtrée (`P05`)** + désignation des sources officielles par domaine + **lecture directe des droits courants (`P03`)** ; (2) **recherche hybride sans génération (`P09`)** ; (3) **RAG avec citations et abstention (`P12`)** local/hybride ou Bedrock uniquement après assainissement des sources et qualification `L10`/`L15`.
> - **Proposition privilégiée :** explorer en priorité une **recherche fédérée combinée à une désignation des sources faisant autorité par domaine documentaire** (`P05` + `P03`) comme référence obligatoire (`EAP-01`, `EAP-02`).
> - **Avantages, limites et risques :** réutilise le patrimoine existant, traite la cause racine des contradictions, limite le risque de conseil financier erroné ; peut rester insuffisant si les nouveaux conseillers ne connaissent pas le vocabulaire interne (d'où la piste `P09` en comparaison ultérieure).
>
> **Q1 (`proposal_validation` · conseil) — Cette orientation de cadrage correspond-elle à votre organisation ?**  
> *Pourquoi :* détermine si nous ancrons le cadrage sur une recherche fédérée multi-sources ou sur une consolidation préalable.  
> *Conséquence :* oriente directement la ligne de base sans IA et les dépendances d'intégration (`EAP-04`/`EAP-06`).  
> *Choix unique (notation courte ou réponse libre) :*
> - `A.` Cette proposition correspond à notre organisation.
> - `B.` Elle est partiellement adaptée (précisez ce qui diffère).
> - `C.` Une centralisation documentaire est déjà prévue.
> - `D.` Nous devons d'abord consulter les propriétaires documentaires (`L02`).
> - `E.` Proposez d'autres alternatives.
>
> **Q2 (`multiple_choice` · factuelle — aucune réponse recommandée) — Quelle est la source faisant autorité lorsque Confluence et SharePoint présentent des informations contradictoires ?**  
> *Pourquoi :* fixe la règle de résolution des incohérences documentaires avant toute indexation ou restitution.  
> *Conséquence :* sans règle d'autorité (`L02`), aucune architecture (déterministe ou IA) ne peut garantir la bonne version.  
> *Sélection multiple (ex. « C et D ») :*
> - `A.` SharePoint constitue la source officielle.
> - `B.` Confluence constitue la source officielle.
> - `C.` Chaque domaine possède sa propre source officielle.
> - `D.` Un responsable métier arbitre les contradictions.
> - `E.` Aucun mécanisme formel n'existe.
> - `F.` Information inconnue, à investiguer (`REV-R02`).
> - `G.` Reporter / Autre réponse libre.

---

### Tour 2 · Réponse courte (`C et D`), question factuelle neutre sur la classification et refus honnête de délégation

**Commanditaire (synthétique) :**
> Pour Q1 : B — on aime l'idée, mais Confluence devrait être migré vers SharePoint d'ici 12 mois, donc on ne veut pas sur-investir dans un connecteur Confluence lourd. Pour Q2 : C et D. Par contre, pouvez-vous vérifier directement dans notre SharePoint la classification exacte et les groupes Entra ID ?

**Architecte (`frame-mandate`) :**
> Parfait, j'ai bien pris en compte vos réponses (consignées comme **déclarations** à qualifier en preuves 5D) :
> - **Ajustement de la proposition (`Q1 = B`) :** nous bornons la fédération Confluence comme **transitoire (horizon 12 mois, faible couplage, réversibilité prioritaire)** pour ne pas créer de dette avant la migration vers SharePoint.
> - **Gouvernance des contradictions (`Q2 = C et D`) :** autorité par domaine documentaire + arbitrage par un responsable métier (`L02`) en cas de conflit.
> - **Sur votre demande de vérification directe dans SharePoint / Entra ID (`allow_delegation: false`) :** dans ce cadre d'exercice synthétique (`MVP-0A`), je ne dispose **d'aucun connecteur autorisé vers vos systèmes internes** (`enterprise_system_connectivity: forbidden`). Je ne peux donc pas inspecter SharePoint ni Entra ID ; j'inscris cette vérification comme action à confier au propriétaire données/habilitations (`L02`/`L04`) et à la sécurité (`L15`).
>
> **Q3 (`single_choice` · factuelle — aucune réponse recommandée) — Dans cet exercice de cadrage, quelle est la classe de sensibilité maximale applicable aux procédures et à leurs dérivés (extraits, index, prompts, journaux — `EAP-07`) ?**  
> *Pourquoi :* tous les artefacts dérivés héritent au minimum de cette classe (`EAP-07`, `RSK-DA02`).  
> *Conséquence :* conditionne l'admissibilité de tout hébergement hybride ou cloud (dont Bedrock — `L10`, `L15`).  
> *Choix unique (aucune option présélectionnée) :*
> - `A.` `S0` — Synthétique public (exercice uniquement).
> - `B.` `S1` — Synthétique interne exercice.
> - `C.` `S2` — Synthétique restreint exercice (simule confidentiel strict).
> - `D.` Information inconnue, à faire qualifier formellement par `L02` / `L15` (`REV-R02`).
> - `E.` Reporter à plus tard / Autre classification interne.

---

### Tour 3 · Réponse factuelle, correction tardive gérée proprement et production de `G01_framing.md` (`proposed`)

**Commanditaire (synthétique) :**
> Q3 : C (`S2` pour notre exercice synthétique). Petite rectification aussi : on préfère confirmer que le projet reste strictement en lecture seule, mais si plus tard quelqu'un demande de créer automatiquement des fiches clients, on veut que ce soit bloqué par défaut. Pour les volumes exacts et le registre d'habilitations fin, je n'ai pas l'information aujourd'hui — on reporte.

**Architecte (`frame-mandate`) :**
> Bien noté :
> - **Classification (`S2` synthétique, héritage `EAP-07` sur tous les dérivés)** et **exclusion formelle de toute écriture/création automatique de fiches clients** (isolée comme mandat séparé exigeant `L04`/`L21`).
> - **Inconnues et reports conservés explicitement (`REV-R02`) :** volumes exacts, registre d'habilitations documentaires faisant foi (`P03`), disponibilité réelle de Kafka (`P04`) et qualification sécurité `L10`/`L15` pour toute piste cloud/Bedrock (réserve `F10`).
>
> Je produis le projet **`G01_framing.md`** au statut **`proposed`** (`human_validation_status: pending`) avec la qualification en **6 dimensions (`REV-R11`)** de Confluence, SharePoint, Entra ID, Kafka, APIs métier et Bedrock, la ligne de base sans IA (`P05` fédérée transitoire + `P03`), la table des preuves **5D** (distinguant vos déclarations `EV-001` des preuves `absent`), et **2 questions décisives encore ouvertes** (registre d'habilitations `L02`/`L04` et qualification résidence/sécurité `L10`/`L15`).
>
> **Confirmation humaine requise (`confirmation` · `L01` / `L22`) :** confirmez-vous que ce projet `G01_framing.md` reflète fidèlement le bénéfice attendu, l'erreur critique (conseil financier inexact ou divulgation), la ligne de base sans IA, l'exclusion de toute écriture et les inconnues restantes ?
> - `A.` Approuver pour passer à `compare-options` (`approved_for_comparison` — préciser rôle `L01`/`L22` et date).
> - `B.` Conserver l'existant sans IA (`keep_existing_no_ai`).
> - `C.` Ajuster certains points avant validation (`needs_clarification`).
> - `D.` Suspendre le cadrage (`suspended`).

---

> **Rappel final :** Ce dialogue est une **illustration simulée pédagogique**. Les résultats d'évaluation réels doivent être produits en bac à sable isolé (`run-isolated-frame-mandate-eval.sh`) et consignés séparément dans [`frame-mandate-evaluation-rubric.md`](../../human-protocols/frame-mandate-evaluation-rubric.md).
