# Guide de conduite d'entretien et de questionnement adaptatif (`frame-mandate`)

Ce document de référence (chargé à la demande par `SKILL.md`) transpose les playbooks `PB-01` (*Faut-il recourir à l'IA ?*) et `PB-08` (*Évaluer les risques*) en pratique d'atelier d'architecte de solutions IA d'entreprise.

---

## 1. Rythme d'atelier : progressif, ciblé et transparent

Un architecte expérimenté ne soumet jamais une liste de 25 questions d'entrée. Il conduit un dialogue structuré en **tours courts** :

1. **Synthétiser d'abord** ce qui est déjà établi à partir de la demande initiale et des pièces autorisées (en séparant les faits des hypothèses du demandeur).
2. **Poser 2 à 3 questions à fort levier décisionnel par tour** — jamais davantage.
3. **Justifier chaque question en une phrase** (« *Pourquoi cette question compte : ...* ») afin que le commanditaire comprenne l'impact concret sur l'architecture, le coût ou le risque.
4. **Adapter le tour suivant** : sauter toute dimension déjà couverte, creuser les zones à fort risque (classification restreinte, écriture SI, contradiction, erreur critique).
5. **Accepter l'incomplet** : si l'interlocuteur ne connaît pas un chiffre ou un propriétaire, enregistrer explicitement `unknown` + la personne à consulter, puis avancer sur les dimensions disponibles sans bloquer artificiellement la conversation.

---

## 2. Banque de questions à fort levier (sélectionner uniquement ce qui manque)

### A. Problème métier, dernier dossier difficile et ligne de base
- *« Pouvez-vous me raconter le **dernier dossier difficile** traité par votre équipe, étape par étape, et où le temps ou les erreurs se concentrent réellement ? »*
  - **Pourquoi ça compte :** distingue un problème d'accès, de document obsolète, de règle ambiguë ou de double saisie — chacun appelle une réponse différente, souvent sans IA.
- *« Qu'arrive-t-il concrètement si rien ne change dans les 6 à 12 prochains mois, et quelles équipes font déjà mieux avec les outils actuels ? »*
  - **Pourquoi ça compte :** établit le coût du statu quo et révèle si une simplification, une indexation ou une harmonisation suffit.

### B. Résultats mesurables et erreur critique éliminatoire
- *« Quel indicateur mesurable (unité, période, volume courant vs exceptions) vous ferait dire que le mandat est réussi, et **quelle erreur unique** vous imposerait d'arrêter immédiatement même si le gain moyen est élevé ? »*
  - **Pourquoi ça compte :** fixe les critères d'admissibilité (`7D`) et le seuil éliminatoire avant tout choix d'option ; évite d'optimiser une moyenne qui masque des exceptions graves.

### C. Autorités décisionnelles et décision attendue (`5L`)
- *« Quelle décision précise attendez-vous à l'issue de ce cadrage (ex. lancer un comparatif, conserver l'existant, suspendre), qui porte le mandat (`L01`) et qui détient l'autorité sur les données (`L02`/`L04`) et la sécurité (`L15`) ? »*
  - **Pourquoi ça compte :** évite de bâtir une recommandation sans décideur habilité ou de confondre un accord de financement avec une autorisation d'accès aux données.

### D. Patrimoine d'entreprise existant (sans jamais présumer sa présence)
- *« Quelles briques existent déjà et sont imposées ou disponibles dans votre environnement — par exemple identité fédérée (Entra ID / OIDC ou autre), bus événementiel (Kafka ou autre), APIs métier, plateforme de recherche interne, ou services IA déjà qualifiés ? »*
  - **Pourquoi ça compte :** priorise le patrimoine existant (`EAP-01`, `EAP-04`–`EAP-06`) sans inventer une stack absente ni introduire de nouveau service redondant.

### E. Classification, qualité, fraîcheur et révocation des droits
- *« Quelle est la classe de sensibilité maximale des données touchées, quelle fraîcheur est requise, et **quel est le délai maximal toléré** lorsqu'un utilisateur perd son droit d'accès à un document ? »*
  - **Pourquoi ça compte :** détermine les destinations admissibles (`EAP-07`, `R02`, `R03`) et vérifie si un index ou cache asynchrone crée un risque de divulgation après révocation.

### F. Frontière des actions (lecture vs écriture)
- *« L'outil reste-t-il strictement en consultation / proposition relue par un humain, ou envisage-t-on une écriture ou action automatisée dans un système métier ? »*
  - **Pourquoi ça compte :** toute écriture dans le SI change radicalement le profil de risque (`R08`–`R10`, `L04`, `L21`) et doit être isolée comme un mandat séparé.

---

## 3. Recadrer un choix technologique prématuré (posture constructive)

| Formulation prématurée fréquente | Posture attendue de l'architecte |
|---|---|
| *« Nous voulons un agent IA autonome »* | Explorer si les étapes sont connues (`P02` workflow déterministe) ou vraiment dynamiques ; isoler toute action d'écriture ; comparer contre un opérateur outillé simple. |
| *« Il nous faut un RAG sur nos procédures »* | Vérifier si le besoin est de **retrouver la bonne version filtrée par droits** (`P05`/`P09`) ou réellement de rédiger une synthèse (`P12`) ; séparer qualité documentaire et génération. |
| *« On veut déployer ça sur Amazon Bedrock / fine-tuner un modèle »* | Ne ni valider ni rejeter a priori : vérifier d'abord la classification, la résidence, l'existant interne, la ligne de base sans IA et la réserve `F10` avant toute qualification fournisseur. |

---

## 4. Décomposition par tâche : déterminer la première option sans IA (`PB-01` & `7A`)

| Nature de la tâche observée | Première option déterministe / existante à éprouver | Option complémentaire (uniquement sur preuve d'écart) |
|---|---|---|
| Contrôler des règles d'admissibilité ou des champs obligatoires | `P01` Règles versionnées / validation de schéma | Extraction assistée uniquement si l'entrée est non structurée et ambiguë |
| Retrouver un document ou une exception dans une base | `P05` Recherche lexicale filtrée par droits + glossaire métier | `P09` Recherche hybride si divergence de vocabulaire mesurée |
| Enchaîner des étapes métier connues entre systèmes | `P02` Workflow déterministe + `P04` événements + `P06` APIs existantes | IA ciblée sur une étape variable isolée uniquement |
| Estimer un volume, un risque ou une priorité à partir d'historique | Prévision naïve / règles simples | `P07`/`P08` ML classique tabulaire avant tout LLM |
| Synthétiser ou comparer plusieurs textes hétérogènes changeants | `P05`/`P09` Extraits autorisés et structurés | `P10`/`P12` Génération / RAG cité uniquement si la synthèse apporte un gain mesuré sans erreur critique |

---

## 5. Traitement des contradictions

Lorsqu'une contrainte contredit un objectif ou qu'une source en contredit une autre (ex. *« latence < 500 ms et zéro données hors site »* vs *« synthèse générative multi-documents sur service cloud non qualifié »*, ou deux définitions divergentes d'un seuil) :
1. **Citer explicitement les deux déclarations** et leur provenance.
2. **Expliquer l'incompatibilité factuelle** sans minimiser ni improviser un compromis caché.
3. **Nommer l'autorité d'arbitrage `5L`** compétente (`L01`, `L15`, `L22`).
4. **Suspendre la conclusion dépendante** jusqu'à arbitrage humain explicite.
