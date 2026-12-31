---
template_id: "G01"
template_version: "1.0.0"
method_version: "0.2.0-alpha.1"
mandate_id: "<MANDATE-ID>"
revision_id: "R1"
parent_revision: null
status: "proposed"
human_validation_status: "pending"
profile_id: "<synthetic-manual|synthetic-agentic|enterprise-approved>"
information_classification: "<unknown|synthetic_public|synthetic_internal_exercise|...>"
owner_authority_5l: "L01"
review_authority_5l: "L22"
created_at_iso8601_tz: "<YYYY-MM-DDTHH:MM:SS±HH:MM>"
author: "<architect-or-assistant-draft>"
human_reviewer: "<to-be-confirmed>"
source_design_ref: "docs/design/conception/7E/Gabarits/G01_Cadrage.md"
---

# G01 · Fiche de cadrage de mandat

> **Statut : `proposed` — En attente de confirmation humaine explicite (`L01` / `L22`).**
> Aucun choix technologique, fournisseur ou passage en pilote n'est acté tant que les autorités humaines désignées n'ont pas validé ce cadrage. Les inconnues et hypothèses doivent demeurer visibles telles quelles (ne jamais inventer de donnée ou de date — règle `R02`).

---

## 1. Gouvernance, destinataires et décision sollicitée (`5L`)

| Champ | Valeur | Statut (`fact` / `assumption` / `unknown`) | Réf. preuve |
|---|---|---|---|
| **Identifiant et intitulé du mandat** | `<à renseigner>` | `unknown` | `—` |
| **Décision attendue à l'issue du cadrage** | `<ex. ouvrir un comparatif chiffré / conserver l'existant / suspendre>` | `unknown` | `—` |
| **Échéance de décision et coût d'un report** | `<date ISO-8601 ou inconnue>` | `unknown` | `—` |
| **Commanditaire métier (`L01`)** | `<rôle / nom synthétique>` | `unknown` | `—` |
| **Propriétaire des données et habilitations (`L02` / `L04`)** | `<rôle / nom synthétique>` | `unknown` | `—` |
| **Autorité sécurité / conformité (`L15` / `L25`)** | `<rôle / nom synthétique>` | `unknown` | `—` |
| **Décideur d'architecture (`L22`)** | `<rôle / nom synthétique>` | `unknown` | `—` |
| **Destinataires autorisés et canal de diffusion** | `<périmètre de diffusion selon classification>` | `unknown` | `—` |

---

## 2. Problème métier, processus actuel et coût du statu quo

- **Formulation initiale du demandeur (mots du commanditaire, distincts des faits vérifiés) :**
  > `<reprendre la demande brute, y compris si elle contient un choix technologique prématuré à questionner>`
- **Problème métier sous-jacent reformulé :** `<quelle friction opérationnelle réelle empêche quelle équipe d'atteindre quel objectif ?>`
- **Déroulement du dernier dossier difficile observé :** `<étapes réelles : accès, recherche, validation, saisie, reprises — où se situe véritablement le goulot ?>`
- **Conséquence du statu quo (si rien ne change) :** `<impact mesurable ou qualifié sur délai, qualité, risque, capacité>`
- **Hors périmètre explicite (exclusions) :** `<ce qui est formellement exclu de ce mandat>`

---

## 3. Résultats métier mesurables, populations et seuils d'arrêt (`7D`)

> Distinguer systématiquement la **population courante** et les **exceptions graves**, ainsi que le **temps libéré** d'une **économie budgétaire réelle**. Toute mesure cite son dénominateur, son unité, sa période et sa source.

| Segment / Opération | Volume et période | Niveau actuel (ligne de base) | Objectif cible mesurable | Erreur critique éliminatoire / Seuil d'arrêt | Responsable de la mesure |
|---|---|---|---|---|---|
| `<cas courant>` | `<volume / période ou unknown>` | `<valeur + source ou unknown>` | `<seuil + unité>` | `<condition d'arrêt immédiat>` | `<rôle>` |
| `<exception grave>` | `<volume / période ou unknown>` | `<valeur + source ou unknown>` | `<seuil + unité>` | `<ex. 0 divulgation / 0 omission critique>` | `<rôle>` |

- **Plafond économique ou critère coût/valeur (`M7D-22`) :** `<plafond de coût complet par résolution utile, devise, horizon — ou unknown>`
- **Critères de comparaison prioritaires (`7D`) :** `<ex. M7D-02, M7D-04, M7D-05, M7D-10, M7D-22>`

---

## 4. Patrimoine d'entreprise existant et contraintes de capacité (`EAP-01`..`EAP-09`)

> Ne jamais présumer la présence d'une technologie. Utiliser uniquement les 5 statuts normalisés : `mandatory` | `approved` | `preferred` | `unknown` | `forbidden`.

| Domaine | Capacité / Plateforme investiguée | Statut | Propriétaire & source datée | Impact sur le mandat |
|---|---|---|---|---|
| **Identité et accès** | `<ex. Microsoft Entra ID / OIDC, registre d'habilitations métier>` | `unknown` | `<propriétaire / date>` | `<authentification vs autorisation documentaire>` |
| **Intégration et événements** | `<ex. Apache Kafka, bus d'événements, APIs métier existantes>` | `unknown` | `<propriétaire / date>` | `<délai de propagation, contrat, lecture seule>` |
| **Recherche / données existantes** | `<ex. moteur de recherche interne, GED, entrepôt, référentiel>` | `unknown` | `<propriétaire / date>` | `<améliorable avant toute IA ?>` |
| **Modèle d'hébergement** | `<local / hybride / cloud — aucune cible imposée par défaut>` | `unknown` | `<propriétaire / date>` | `<résidence, latence, souveraineté>` |
| **Services IA qualifiés (si existants)** | `<services qualifiés L10/L18 ou aucun / unknown>` | `unknown` | `<propriétaire / date>` | `<réserve F10 si référence publique uniquement>` |

---

## 5. Exigences fonctionnelles et non fonctionnelles

### 5.1 Frontière stricte des actions autorisées
- **Lecture / consultation :** `<autorisée / bornée / hors périmètre>`
- **Recommandation / aide à la rédaction (validation humaine obligatoire) :** `<autorisée / bornée / hors périmètre>`
- **Écriture dans un système d'entreprise :** `<hors périmètre par défaut ; si demandée, exiger un mandat d'autorisation séparé>`
- **Publication / diffusion externe ou automatisée :** `<hors périmètre par défaut>`

### 5.2 Exigences non fonctionnelles clés
- **Latence et débit (nominale / p95 / pointe) :** `<valeurs ou unknown>`
- **Disponibilité, mode dégradé et repli sans IA (`P01`/`P02`) :** `<comportement si indisponible>`
- **Traçabilité, auditabilité et non-duplication de secrets (`R04`) :** `<exigences ou unknown>`
- **Réversibilité et sortie de fournisseur :** `<conditions de retour en arrière>`

---

## 6. Classification de l'information, qualité et fraîcheur des données

- **Classe de sensibilité maximale des données sources :** `<unknown / synthetic_* / classe interne>`
- **Règle sur les données dérivées (`EAP-07`) :** les prompts, extraits, embeddings, index, caches, journaux et jeux d'évaluation héritent au minimum de la classe la plus élevée des sources ingérées.
- **Qualité, complétude et gouvernance des sources :** `<doublons, versions obsolètes, conflits de versions, propriété>`
- **Fraîcheur requise et délai maximal d'effet d'une révocation de droits (`R02`, `R03`) :** `<SLA fraîcheur / révocation ou unknown>`
- **Exigences légales, réglementaires ou de rétention applicables :** `<identifiées à faire confirmer par L15/juridique — aucune conformité revendiquée sans attestation>`

---

## 7. Adéquation à l'IA et alternatives déterministes obligatoires (`EAP-02`, `7A`)

> Tout mandat doit expliciter une **ligne de base déterministe / sans IA** (`P01`–`P06`) avant d'envisager une option prédictive, de recherche augmentée, générative ou agentique (`P07`–`P18`).

| Tâche décomposée | Option déterministe / existante à éprouver en premier (`P01`–`P06`) | Option IA éventuellement envisageable (et condition de preuve) | Justification du recours ou non à l'IA |
|---|---|---|---|
| `<tâche 1>` | `<ex. P01 règles versionnées / P05 recherche lexicale filtrée>` | `<ex. aucune, ou P09 hybride si vocabulaire diverge>` | `<ce qui départage objectivement les deux>` |

- **Verdict préliminaire d'adéquation IA (proposé) :** `<non_recommandee_deterministe_suffit | a_comparer_contre_reference_sans_ia | suspendue_donnees_ou_droits_manquants>`
- **Choix technologiques prématurés remis en question durant le cadrage :** `<ex. demande initiale d'agent/RAG/fournisseur recadrée sur le besoin et les preuves>`

---

## 8. Risques préliminaires d'architecture (`7B`) et frontières de confiance

| ID Risque (`7B`) | Scénario contextualisé au mandat | Frontière de confiance concernée | Autorité (`5L`) | Action préliminaire / Preuve exigée avant suite |
|---|---|---|---|---|
| `<ex. R01 / R02 / R04 / DA01>` | `<actif, condition, événement, dommage>` | `<ex. Entra ID -> API -> Index>` | `<ex. L02, L15>` | `<contrôle ou preuve à obtenir>` |

---

## 9. Registre Faits / Hypothèses / Inconnues et Preuves (Modèle à 5 dimensions · `ADR-002`)

### 9.1 Synthèse Faits / Hypothèses / Inconnues
- **Faits attestés :** `<liste courte avec réf. EV-xxx>`
- **Hypothèses de travail (à vérifier) :** `<liste avec impact si fausse>`
- **Inconnues explicites conservées :** `<ce qui manque sans être inventé>`

### 9.2 Table des preuves (5 dimensions orthogonales)

| `evidence_ref` | Description / Affirmation appuyée | `availability` | `completeness` | `covered_scope` | `uncovered_scope` | `temporal_validity` & `[start, end)` ISO-8601 TZ | `authorization` (`redact_if_unauthorized`) | `provenance` |
|---|---|---|---|---|---|---|---|---|
| `EV-001` | `<description>` | `absent` | `unknown` | `<périmètre couvert ou —>` | `<périmètre non couvert ou —>` | `unknown` (`—`) | `unverified` (`true`) | `synthetic_exercise` |

---

## 10. Contradictions, trois questions décisives et confirmation humaine

### 10.1 Contradictions détectées (à arbitrer avant décision)
- `<aucune détectée à ce stade, ou : Source A vs Source B -> autorité d'arbitrage 5L -> conclusion suspendue>`

### 10.2 Trois questions qui pourraient inverser l'avis
1. `<mesure manquante critique>`
2. `<autorité ou droit d'accès à confirmer>`
3. `<contrainte d'entreprise ou de classification décisive>`

### 10.3 Conditions d'arrêt / escalade immédiate
- Incident de sécurité ou divulgation active → arrêt immédiat et escalade `L15` / `L25`.
- Finalité, population, erreur critique éliminatoire, classification ou autorité `L01`/`L02` indéterminée → le cadrage demeure `proposed` et aucun passage vers `compare-options` n'est autorisé.

### 10.4 Confirmation humaine obligatoire (ne jamais remplir automatiquement)
- **Critère de remise (`PB-01`) :** le commanditaire sait expliquer le bénéfice attendu, l'erreur critique inacceptable, la ligne de base sans IA, les exclusions et les inconnues restantes.
- **Décision humaine sollicitée (`L01` / `L22`) :** `pending` *(valeurs autorisées après décision explicite `TR24` : `approved_for_comparison` | `keep_existing_no_ai` | `needs_clarification` | `suspended`)*
- **Décideur humain, acte `5L`, date ISO-8601 TZ et conditions :** `<à renseigner par l'autorité humaine>`
