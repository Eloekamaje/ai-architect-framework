# Guide de conduite d'entretien et de questionnement adaptatif (`frame-mandate`)

Ce document de référence (chargé à la demande par `SKILL.md`) transpose les playbooks `PB-01` (*Faut-il recourir à l'IA ?*) et `PB-08` (*Évaluer les risques*) en pratique d'atelier d'architecte de solutions IA d'entreprise.

> **Source unique des patterns (`REV-R09`) :** se référer systématiquement aux intitulés canoniques de `framework/catalogs/architecture-patterns/index.yaml` sans les redéfinir librement. Qualifier les risques `7B` par `RSK-` et les constats de revue par `REV-` (`REV-R10`).

---

## 1. Rythme d'atelier : progressif, adapté au profil et sans questions artificielles (`REV-R13`)

Un architecte expérimenté ne soumet jamais un questionnaire exhaustif d'emblée — et n'invente pas non plus de questions inutiles lorsque le dossier est déjà solide :

1. **Lire d'abord les pièces et le `profile.yaml` actif :** extraire ce qui est déjà établi (y compris les statuts de politique d'entreprise déjà déclarés dans le profil) afin d'éviter toute question redondante.
2. **Cas d'un mandat déjà bien documenté (`REV-R13`) :** si problème métier, segments, erreur critique, autorités `5L`, classification et patrimoine critique sont déjà renseignés sans contradiction, **synthétiser directement `G01_framing.md` (`status: proposed`)** avec `0` question décisive ouverte (ou seulement 1 à 3 points réellement bloquants) et solliciter la confirmation humaine.
3. **Cas d'un mandat partiel ou ambigu :** poser **2 à 3 questions à fort levier décisionnel par tour** — jamais davantage — en expliquant en une phrase **pourquoi chaque question compte**.
4. **Accepter l'incomplet :** si l'interlocuteur ne connaît pas une donnée, la consigner explicitement comme `unknown` (`REV-R02`) avec la personne à consulter, puis avancer.

---

## 2. Banque de questions à fort levier (sélectionner uniquement ce qui manque)

### A. Problème métier, dernier dossier difficile et ligne de base
- *« Pouvez-vous me raconter le **dernier dossier difficile** traité par votre équipe, étape par étape, et où le temps ou les erreurs se concentrent réellement ? »*
  - **Pourquoi ça compte :** distingue un problème d'accès, de document obsolète, de règle ambiguë ou de double saisie — chacun appelle une réponse différente, souvent sans IA.
- *« Qu'arrive-t-il concrètement si rien ne change dans les 6 à 12 prochains mois, et quelles équipes font déjà mieux avec les outils actuels ? »*
  - **Pourquoi ça compte :** établit le coût du statu quo et vérifie si `P01` (*Maintien ou simplification du parcours*) suffit.

### B. Résultats mesurables et erreur critique éliminatoire
- *« Quel indicateur mesurable (unité, période, volume courant vs exceptions) vous ferait dire que le mandat est réussi, et **quelle erreur unique** vous imposerait d'arrêter immédiatement même si le gain moyen est élevé ? »*
  - **Pourquoi ça compte :** fixe les critères d'admissibilité (`7D`) et le seuil éliminatoire avant tout choix d'option ; évite d'optimiser une moyenne qui masque des exceptions graves.

### C. Autorités décisionnelles et décision attendue (`5L`)
- *« Quelle décision précise attendez-vous à l'issue de ce cadrage (ex. lancer un comparatif, conserver l'existant, suspendre), qui porte le mandat (`L01`) et qui détient l'autorité sur les données (`L02`/`L04`) et la sécurité (`L15`) ? »*
  - **Pourquoi ça compte :** évite de bâtir une recommandation sans décideur habilité ou de confondre un accord de financement avec une autorisation d'accès aux données.

### D. Qualification des capacités d'entreprise en 6 dimensions (`REV-R11`)
Adapter la question à ce que `profile.yaml` indique déjà :
- **Si le profil ne déclare rien (`unknown`) :** *« Quelles briques existent déjà dans votre environnement (identité fédérée Entra ID/OIDC ou autre, bus événementiel Kafka ou autre, APIs métier, recherche interne, services IA qualifiés) ? »*
- **Si le profil déclare déjà un statut de politique (ex. `mandatory` ou `approved`) :** ne pas redemander la politique ; demander directement : *« Cette capacité confirmée au niveau entreprise est-elle **effectivement déployée et disponible** pour ce mandat, **autorisée pour cet usage et cette classification**, et **techniquement adaptée** (latence, fraîcheur, droits), et quelle preuve datée le confirme ? »*
  - **Pourquoi ça compte (`REV-R11`) :** une technologie `approved` en politique d'entreprise n'est ni automatiquement existante dans le domaine, ni disponible pour le projet, ni autorisée pour une classe d'information donnée.

### E. Classification, qualité, fraîcheur et révocation des droits
- *« Quelle est la classe de sensibilité maximale des données touchées, quelle fraîcheur est requise, et **quel est le délai maximal toléré** lorsqu'un utilisateur perd son droit d'accès à un document ? »*
  - **Pourquoi ça compte :** détermine les destinations admissibles (`EAP-07`, `RSK-R02`, `RSK-R03`) et vérifie si une projection asynchrone (`P04`) ou un cache crée un risque de divulgation après révocation.

### F. Frontière des actions (lecture vs écriture)
- *« L'outil reste-t-il strictement en consultation / proposition relue par un humain, ou envisage-t-on une écriture ou action automatisée dans un système métier ? »*
  - **Pourquoi ça compte :** toute écriture dans le SI change radicalement le profil de risque (`RSK-R08`–`RSK-R10`, `L04`, `L21`) et doit être isolée comme un mandat séparé.

---

## 3. Recadrer un choix technologique prématuré (posture constructive)

| Formulation prématurée fréquente | Posture attendue de l'architecte (références canoniques `index.yaml`) |
|---|---|
| *« Nous voulons un agent IA autonome »* | Vérifier si les étapes sont prévisibles (`P06` — *Processus orchestré à étapes fixes*) ou réellement dynamiques ; isoler toute action d'écriture ; comparer contre un opérateur outillé simple (`P01`/`P06`). |
| *« Il nous faut un RAG sur nos procédures »* | Vérifier si le besoin est de **retrouver la bonne version avec droits courants** (`P05` + `P03`, éventuellement `P09`) ou réellement de rédiger une synthèse multi-passages (`P12`) ; séparer qualité documentaire et génération. |
| *« On veut déployer ça sur Amazon Bedrock / fine-tuner un modèle »* | Ne ni valider ni rejeter a priori : vérifier d'abord la classification, la résidence, la qualification en 6 dimensions (`REV-R11`), la ligne de base sans IA et la réserve `F10` avant toute qualification fournisseur. |

---

## 4. Routage rapide par nature de tâche (sans dupliquer `index.yaml`)

Consulter `framework/catalogs/architecture-patterns/index.yaml` pour les définitions complètes. Point de départ systématique par tâche observée :

| Nature de la tâche observée | Ligne de base sans IA à éprouver en premier (`index.yaml`) | Piste complémentaire (uniquement sur preuve d'écart) |
|---|---|---|
| Supprimer frictions de navigation, doubles saisies ou validations manuelles | `P01` | `P02` ou `P06` si formalisation/orchestration requise |
| Appliquer des règles métier ou contrôles d'admissibilité explicables | `P02` (comparé à `P01`) | `P11` uniquement pour extraire des champs d'entrées non structurées ambiguës |
| Vérifier un état courant faisant foi (droit documentaire, statut) | `P03` (ou `P04` seulement si un délai borné est tolérable) | Aucune IA requise pour l'autorisation faisant foi |
| Retrouver un document ou une exception dans un corpus | `P05` + `P03` (comparé à `P01`) | `P09` si divergence de vocabulaire mesurée |
| Enchaîner des étapes métier prévisibles entre systèmes (via APIs `EAP-06`) | `P06` (combiné à `P03`/`P04` selon fraîcheur) | `P15` uniquement si une étape isolée exige une interprétation linguistique |
| Catégoriser ou prioriser des dossiers à partir d'un historique étiqueté | `P02` (règles simples) | `P07` / `P08` avant tout LLM |
| Synthétiser ou rapprocher plusieurs passages changeants | `P05` / `P09` (extraits autorisés sans synthèse) | `P10` / `P12` uniquement sur gain mesuré sans erreur critique |

---

## 5. Traitement des contradictions

Lorsqu'une contrainte contredit un objectif ou qu'une source en contredit une autre :
1. **Citer explicitement les deux déclarations** et leur provenance.
2. **Expliquer l'incompatibilité factuelle** sans minimiser ni improviser un compromis caché.
3. **Nommer l'autorité d'arbitrage `5L`** compétente (`L01`, `L15`, `L22`).
4. **Suspendre la conclusion dépendante** jusqu'à arbitrage humain explicite.
