# Guide de conduite d'entretien, questionnement guidé et posture conseil (`frame-mandate`)

Ce document de référence (chargé à la demande par `SKILL.md`) transpose `PB-01`, `PB-08` et la politique transverse [`framework/policies/adaptive-interaction-policy.md`](../../../policies/adaptive-interaction-policy.md) (`REV-R14.1`, `REV-R14.2`) en pratique d'atelier de cadrage.

> **Rappels invariants :** intitulés canoniques `P01`–`P18` dans `framework/catalogs/architecture-patterns/index.yaml` (`REV-R09`) ; risques `RSK-*` vs constats de revue `REV-*` (`REV-R10`) ; qualification du patrimoine en **6 dimensions (`REV-R11`)** ; zéro invention (`REV-R02`).

---

## 1. Rythme d'atelier, charge cognitive et complétion adaptative (`REV-R13`, `REV-R14.1`)

1. **Lire d'abord les pièces et `profile.yaml` :** réutiliser immédiatement tout fait ou statut de politique déjà établi sans jamais poser de question redondante.
2. **Mandat déjà suffisamment documenté (`REV-R13`) :** passer **directement à la synthèse de `G01_framing.md` (`status: proposed`)** avec `0` question ouverte et solliciter la confirmation humaine (`confirmation`).
3. **Mandat partiel, ambigu ou interlocuteur non technique (`REV-R14.1`) :**
   - Poser **au maximum 3 questions par tour** — et **1 seule question** si sa complexité décisionnelle le justifie.
   - Chaque question porte sur **une seule intention décisionnelle** (jamais d'empilement de 3 sous-questions dans un même paragraphe).
   - Privilégier les **questions guidées** (`single_choice`, `multiple_choice`, `yes_no_unknown`, `prioritization`, `proposal_validation`) générées **dynamiquement** à partir du contexte (généralement 3 à 6 options métier pertinentes + `Information inconnue` + `Reporter` + `Autre réponse libre`). Conserver `free_text` pour explorer un problème inédit (ex. le dernier dossier difficile).
   - Accepter les **notations courtes** (`C et D`), les réponses naturelles, les réponses libres hors liste, les réponses partielles et les **corrections tardives** (en révisant immédiatement les hypothèses dépendantes).
   - **Réponses contradictoires :** si l'interlocuteur choisit des options incompatibles (ex. `A` et `E`), provoquer une clarification ciblée sans jamais arbitrer silencieusement.
   - **Délégation (`allow_delegation`) :** en `MVP-0A` (profils synthétiques sans connecteur SI), refuser honnêtement toute demande d'aller consulter un outil interne (SharePoint, Confluence, Entra ID, Kafka) et proposer à la place une question ciblée ou une action assignée au propriétaire `5L`.
   - **Synthèse périodique :** résumer régulièrement acquis, hypothèses, inconnues et impacts via `assets/discovery-output-skeleton.md`.

---

## 2. Prévention stricte des biais : questions factuelles vs questions de conseil

- **Question factuelle (`question_intent: factual`) :** classification de données, autorité `5L`, existence confirmée d'un système, autorisation d'usage, volume, délai de révocation, source officielle.
  - **INTERDIT** de recommander ou présélectionner une réponse (`recommended_answer: null`), d'inférer une autorisation, d'inventer une classification, de convertir une suggestion en preuve ou de traiter une absence de réponse comme un accord.
  - Toute réponse utilisateur est consignée comme **déclaration** qualifiée au modèle de preuves **5D** (`ADR-002`).
- **Question de conseil (`question_intent: advisory`) :** orientation de cadrage, périmètre initial, ligne de base sans IA à éprouver, piste de gouvernance documentaire.
  - Une proposition privilégiée peut être formulée si elle est justifiée, avec alternatives crédibles, hypothèses, compromis, risques et droit explicite de contestation (`proposal_validation`).

---

## 3. Modèles de questions guidées (à adapter dynamiquement — jamais de questionnaire statique)

### A. Gouvernance documentaire & contradictions (`multiple_choice`, `factual` — zéro recommandation)
> **Question :** Quelle est la source faisant autorité lorsque deux documents (ex. Confluence et SharePoint) présentent des informations contradictoires ?  
> **Pourquoi :** détermine la stratégie de résolution des incohérences documentaires avant toute indexation ou synthèse.  
> **Conséquence :** conditionne la ligne de base (`P05` + `P03`) et la gouvernance `L02`.  
> **Sélection multiple (ex. « C et D ») :**
> - `A.` SharePoint constitue la source officielle.
> - `B.` Confluence constitue la source officielle.
> - `C.` Chaque domaine possède sa propre source officielle.
> - `D.` Un responsable métier arbitre les contradictions.
> - `E.` Aucun mécanisme formel n'existe.
> - `F.` Information inconnue, à investiguer (`REV-R02`).
> - `G.` Reporter / Autre réponse libre.

### B. Classification de l'information (`single_choice`, `factual` — zéro recommandation)
> **Question :** Quelle est la classe de sensibilité maximale des documents touchés par ce mandat ?  
> **Pourquoi :** les prompts, extraits, embeddings, index, caches et journaux héritent au minimum de cette classe (`EAP-07`).  
> **Conséquence :** conditionne l'admissibilité de tout hébergement local, hybride ou cloud (`L10`, `L15`).  
> **Choix unique (aucune option recommandée) :** options alignées sur le profil actif (`S0`/`S1`/`S2` en synthétique ou classes internes) + `Information inconnue, à faire qualifier par L02/L15` + `Reporter` + `Autre réponse`.

### C. Erreur critique éliminatoire (`prioritization` ou `multiple_choice`, `factual`)
> Proposer 3 à 5 erreurs critiques contextualisées au domaine (ex. omission d'une exception obligatoire, conseil financier inexact fondé sur une procédure obsolète, divulgation après retrait de droit `RSK-R02`, action d'écriture non autorisée) + `Inconnu` + `Autre réponse`.

### D. Qualification des capacités d'entreprise en 6 dimensions (`yes_no_unknown` / `single_choice`, `factual`, `REV-R11`)
Adapter à ce que `profile.yaml` indique déjà : ne jamais redemander `enterprise_policy_status` déjà connu ; interroger séparément l'**existence confirmée**, la **disponibilité pour ce mandat**, l'**autorisation pour cette classe**, l'**adéquation technique** et la **preuve datée**.

### E. Dernier dossier difficile (`free_text` — problème inédit)
> *« Pouvez-vous raconter en quelques lignes le dernier dossier difficile vécu par un conseiller : à quelle étape précise le blocage s'est-il produit ? »*  
> **Pourquoi :** distingue un défaut d'accès, de version périmée, de vocabulaire ou de règle métier avant tout choix de pattern.

---

## 4. Posture d'architecte conseil (`REV-R14.2` — structure en 7 points)

Lorsque les éléments recueillis permettent de faire avancer activement le cadrage, formuler une proposition structurée et contestable :

1. **Constat :** *« La documentation est dispersée entre Confluence et SharePoint, avec des procédures parfois obsolètes. »*
2. **Hypothèses de travail :** *« Les équipes conservent les deux dépôts à court terme ; aucune écriture métier n'est visée. »*
3. **Options envisageables :** (1) `P05` (*Recherche lexicale avec filtres*) fédérée + désignation des sources faisant foi + `P03` (*Lecture directe de la source métier*) pour les droits ; (2) `P09` (*Recherche hybride sans génération*) ; (3) `P12` (*RAG avec citations et abstention*) uniquement après assainissement des sources.
4. **Proposition privilégiée (hypothèse de cadrage) :** étudier en priorité une recherche fédérée combinée à une désignation des sources faisant autorité par domaine documentaire et à un filtrage strict des droits courants (`P05` + `P03`).
5. **Avantages, limites et risques :** réutilise le patrimoine existant (`EAP-01`), évite de synthétiser des procédures périmées (`RSK-DC01`, `RSK-GE01`) ; limite si les synonymes métier restent un frein (évaluable ensuite par `P09`).
6. **Conséquences architecturales :** impose la qualification 6D des sources et du registre d'habilitations (`L02`/`L04`) et reporte toute évaluation Bedrock/RAG après établissement de la ligne de base (`EAP-02`, réserve `F10` si AWS cité).
7. **Validation demandée (`proposal_validation`, `advisory`) :**
   - `A.` Cette proposition correspond à notre organisation.
   - `B.` Elle est partiellement adaptée (préciser ce qui diffère).
   - `C.` Une centralisation documentaire est déjà prévue.
   - `D.` Nous devons consulter les propriétaires documentaires (`L02`).
   - `E.` Proposez d'autres alternatives.

*(Rappel obligatoire : cette proposition reste une hypothèse de cadrage en `status: proposed`, jamais une décision d'architecture approuvée.)*

---

## 5. Recadrage des choix prématurés et routage rapide (`index.yaml`)

| Formulation prématurée | Posture constructive (source canonique `index.yaml`, `REV-R09`) |
|---|---|
| *« Nous voulons un agent IA autonome »* | Vérifier si les étapes sont prévisibles (`P06` — *Processus orchestré à étapes fixes*) ; isoler toute écriture (`L04`, `L21`) ; comparer contre `P01`/`P06`. |
| *« Il nous faut un RAG sur nos procédures »* | Vérifier si le besoin est de retrouver la bonne version avec droits courants (`P05` + `P03`, puis `P09`) ou réellement de synthétiser (`P12`) ; séparer qualité documentaire et génération. |
| *« On veut déployer sur Amazon Bedrock / fine-tuner »* | Vérifier classification (`EAP-07`), résidence, qualification 6D (`REV-R11`), ligne de base sans IA (`P01`–`P06`) et réserve `F10` avant toute qualification fournisseur (`L10`, `L15`, `L18`). |

**Routage de départ sans IA (`index.yaml`) :** simplification de parcours → `P01` ; règles explicables → `P02` ; état/droit courant faisant foi → `P03` ; projection asynchrone tolérable → `P04` ; recherche documentaire → `P05` + `P03` ; enchaînement fixe sur APIs (`EAP-06`) → `P06`.

---

## 6. Traitement des contradictions

Face à deux déclarations ou choix contradictoires : (1) citer explicitement les deux déclarations et leur provenance, (2) expliquer l'incompatibilité sans arbitrer silencieusement, (3) poser une clarification guidée ou nommer l'autorité d'arbitrage `5L` (`L01`, `L15`, `L22`), et (4) suspendre la conclusion dépendante jusqu'à résolution explicite.
