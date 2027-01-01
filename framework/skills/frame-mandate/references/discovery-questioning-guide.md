# Guide de conduite d'entretien, questionnement guidé et posture conseil (`frame-mandate`)

Ce document de référence (chargé à la demande par `SKILL.md`) transpose `PB-01`, `PB-08`, [`framework/policies/adaptive-interaction-policy.md`](../../../../framework/policies/adaptive-interaction-policy.md) (`REV-R14.1`–`REV-R14.3`) et [`framework/policies/expert-discovery-policy.md`](../../../../framework/policies/expert-discovery-policy.md) (`REV-R15`–`REV-R18`) en pratique d'atelier de cadrage. Pour la priorisation qualitative détaillée et la génération d'options expertes, consulter aussi [`expert-prioritization-and-option-generation.md`](./expert-prioritization-and-option-generation.md).

> **Rappels invariants :** intitulés canoniques `P01`–`P18` dans `framework/catalogs/architecture-patterns/index.yaml` (`REV-R09`) ; risques `RSK-*` vs constats de revue `REV-*` (`REV-R10`) ; qualification du patrimoine en **6 dimensions (`REV-R11`)** ; zéro invention (`REV-R02`).

---

## 1. Rythme d'atelier, découverte décisionnelle et charge cognitive (`REV-R13`, `REV-R14`–`REV-R18`)

1. **Lire d'abord les pièces et `profile.yaml` (`REV-R15`) :** réutiliser immédiatement tout fait ou statut de politique déjà établi sans jamais poser de question redondante ; formuler silencieusement le test décisionnel *« Si A vs Si B »* sans exposer de raisonnement interne brut.
2. **Mandat déjà suffisamment documenté (`REV-R13`, `Ready for framing`) :** passer **directement à la synthèse de `G01_framing.md` (`status: proposed`)** avec `0` question ouverte et solliciter la confirmation humaine (`confirmation`).
3. **Mandat partiel, ambigu ou en cours d'instruction (`REV-R14.1`, `REV-R16`–`REV-R18`) :**
   - **Apporter de la valeur avant de questionner (`REV-R18`) :** restituer brièvement compréhension, implications architecturales, hypothèses et risques émergents (sans répéter mécaniquement toutes les rubriques à chaque tour).
   - **Prioriser qualitativement (`REV-R16`) :** ne poser que les questions `Blocking` ou `High decision value` (**au maximum 3 par tour**, **1 seule** si complexe), jamais de formule numérique arbitraire, et consigner les questions `Deferrable` pour les bons interlocuteurs.
   - **Adapter aux préférences utilisateur :** ajuster le registre entre **`Guided`**, **`Collaborative`** *(défaut)* et **`Expert`** sans forcer un choix avant de commencer ni inférer d'autorité `5L`.
   - Chaque question porte sur **une seule intention décisionnelle** (jamais d'empilement de 3 sous-questions dans un même paragraphe).
   - Privilégier les **options expertes contextualisées (`REV-R17`)** (`single_choice`, `multiple_choice`, `yes_no_unknown`, `prioritization`, `proposal_validation`) générées **dynamiquement** à partir du contexte (3 à 6 options métier pertinentes avec conséquence architecturale brève si utile + `Information inconnue` + `Reporter` + `Autre réponse libre`). Conserver `free_text` pour explorer un problème inédit (ex. le dernier dossier difficile).
   - Accepter les **notations courtes** (`C et D`), les réponses naturelles, les réponses libres hors liste, les réponses partielles et les **corrections tardives** (en révisant immédiatement les hypothèses dépendantes).
   - **Réponses contradictoires :** si l'interlocuteur choisit des options incompatibles (ex. `A` et `E`), provoquer une clarification ciblée sans jamais arbitrer silencieusement.
   - **Délégation (`allow_delegation`) :** en `MVP-0A` (profils synthétiques sans connecteur SI), refuser honnêtement toute demande d'aller consulter un outil interne et proposer à la place une question ciblée ou une action assignée au propriétaire `5L`.
   - **Clôture maîtrisée :** basculer vers `G01_framing.md` dès que les questions restantes sont `Deferrable`/`Unnecessary` et qu'aucune question `Blocking` n'est occultée ; synthétiser périodiquement via `assets/discovery-output-skeleton.md`.

---

## 2. Prévention stricte des biais : questions factuelles vs questions de conseil

- **Question factuelle (`question_intent: factual`) :** classification de données, autorité `5L`, existence confirmée d'un système, autorisation d'usage, volume, délai de révocation, source officielle.
  - **INTERDIT** de recommander ou présélectionner une réponse (`recommended_answer: null`), d'inférer une autorisation, d'inventer une classification, de convertir une suggestion en preuve ou de traiter une absence de réponse comme un accord.
  - Toute réponse utilisateur est consignée comme **déclaration** qualifiée au modèle de preuves **5D** (`ADR-002`).
- **Question de conseil (`question_intent: advisory`) :** orientation de cadrage, périmètre initial, ligne de base sans IA à éprouver, piste de gouvernance documentaire.
  - Une proposition privilégiée peut être formulée si elle est justifiée, avec alternatives crédibles, hypothèses, compromis, risques et droit explicite de contestation (`proposal_validation`).

---

## 3. Modèles de questions guidées (à adapter dynamiquement — jamais de questionnaire statique)

> **Registre et rendu :** les exemples ci-dessous illustrent le **langage métier naturel** (sans exposer les codes internes `REV-R14`, `RSK-*`, `EAP-*`, `L01`–`L28` dans le dialogue, tout en les consignant dans `G01_framing.md`) ainsi que le **repli texte/Markdown (`A. / B. / C.`)**. Lorsque l'hôte expose un **outil natif de question interactive à choix** dans la session, **l'utiliser en priorité** en calibrant le nombre d'options à sa capacité (ex. 2–3 options métier + `Inconnu / reporter`, l'option libre `Autre` étant fournie par l'hôte) et sans jamais marquer une option « Recommandé » sur une question factuelle.

### A. Gouvernance documentaire & contradictions (`multiple_choice`, `factual` — zéro recommandation)
> **Question :** Quelle est la source faisant autorité lorsque deux documents (ex. Confluence et SharePoint) présentent des informations contradictoires ?  
> **Pourquoi :** détermine la stratégie de résolution des incohérences documentaires avant toute indexation ou synthèse.  
> **Conséquence :** conditionne l'option de référence sans IA et le modèle de gouvernance des contenus.  
> **Sélection multiple (ex. « C et D ») :**
> - `A.` SharePoint constitue la source officielle.
> - `B.` Confluence constitue la source officielle.
> - `C.` Chaque domaine possède sa propre source officielle.
> - `D.` Un responsable métier arbitre les contradictions.
> - `E.` Aucun mécanisme formel n'existe.
> - `F.` Information inconnue, à investiguer.
> - `G.` Reporter / Autre réponse libre.

### B. Classification de l'information (`single_choice`, `factual` — zéro recommandation)
> **Question :** Quelle est la classe de sensibilité maximale des documents touchés par ce mandat ?  
> **Pourquoi :** les requêtes, extraits, index, caches et journaux héritent au minimum de ce niveau de sensibilité.  
> **Conséquence :** conditionne l'admissibilité de tout hébergement local, hybride ou cloud.  
> **Choix unique (aucune option recommandée) :** options alignées sur le profil actif (`S0`/`S1`/`S2` en synthétique ou classes internes de l'organisation) + `Information inconnue, à faire qualifier par le propriétaire des données et la sécurité` + `Reporter` + `Autre réponse`.

### C. Erreur critique éliminatoire (`prioritization` ou `multiple_choice`, `factual`)
> Proposer 3 à 5 erreurs critiques contextualisées au domaine (ex. omission d'une exception obligatoire, conseil financier inexact fondé sur une procédure obsolète, divulgation d'un document après retrait d'accès, action d'écriture non autorisée) + `Information inconnue` + `Autre réponse`.

### D. Qualification des capacités d'entreprise en 6 dimensions (`yes_no_unknown` / `single_choice`, `factual`, `REV-R11`)
Adapter à ce que `profile.yaml` indique déjà : ne jamais redemander le statut de politique déjà connu ; interroger séparément l'**existence confirmée**, la **disponibilité pour ce mandat**, l'**autorisation pour cette classe**, l'**adéquation technique** et la **preuve datée** (consigner les 6 dimensions complètes dans `G01_framing.md`).

### E. Dernier dossier difficile (`free_text` — problème inédit)
> *« Pouvez-vous raconter en quelques lignes le dernier dossier difficile vécu par un conseiller : à quelle étape précise le blocage s'est-il produit ? »*  
> **Pourquoi :** distingue un défaut d'accès, de version périmée, de vocabulaire ou de règle métier avant tout choix d'architecture.

---

## 4. Posture d'architecte conseil (`REV-R14.2` — structure en 7 points)

Lorsque les éléments recueillis permettent de faire avancer activement le cadrage, formuler une proposition structurée et contestable en **langage métier clair** (et consigner les codes canoniques `P05`, `P03`, `P09`, `P12`, `RSK-DC01`, `RSK-GE01`, `EAP-01`, `EAP-02`, `L02`, `L04`, `F10` dans le livrable `G01_framing.md`) :

1. **Constat :** *« La documentation est dispersée entre Confluence et SharePoint, avec des procédures parfois obsolètes. »*
2. **Hypothèses de travail :** *« Les équipes conservent les deux dépôts à court terme ; aucune écriture métier n'est visée. »*
3. **Options envisageables :** (1) recherche fédérée filtrée avec désignation des sources officielles et vérification directe des droits d'accès ; (2) recherche hybride sans génération de texte ; (3) assistant génératif avec citations et abstention uniquement après assainissement des sources.
4. **Proposition privilégiée (hypothèse de cadrage) :** étudier en priorité une recherche fédérée combinée à une désignation des sources faisant autorité par domaine documentaire et à un filtrage strict des droits courants.
5. **Avantages, limites et risques :** réutilise le patrimoine existant et évite de synthétiser des procédures périmées ; peut rester insuffisant si les synonymes métier freinent la recherche (ce qu'une recherche hybride permettrait alors d'évaluer).
6. **Conséquences architecturales :** impose de confirmer les propriétaires documentaires et la source faisant foi des habilitations, et reporte toute évaluation d'IA générative ou de service cloud après établissement de la ligne de base sans IA.
7. **Validation demandée (`proposal_validation`, `advisory`) :**
   - `A.` Cette proposition correspond à notre organisation.
   - `B.` Elle est partiellement adaptée (préciser ce qui diffère).
   - `C.` Une centralisation documentaire est déjà prévue.
   - `D.` Nous devons consulter les propriétaires documentaires.
   - `E.` Proposez d'autres alternatives.

*(Rappel obligatoire : cette proposition reste une hypothèse de cadrage, jamais une décision d'architecture approuvée ; la traçabilité technique `status: proposed` est portée dans `G01_framing.md`.)*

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
