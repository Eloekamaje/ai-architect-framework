# Routage des catalogues neutres et gouvernance AWS optionnelle (`compare-options`)

Ce guide définit l'ordre de chargement progressif (divulgation progressive `ADR-004`) durant une comparaison d'options, afin de préserver la sobriété du contexte et la séparation stricte entre méthode neutre (`framework/`) et pack fournisseur optionnel (`providers/aws/`).

---

## 1. Chargement progressif du socle neutre (`framework/catalogs/`)

| Phase | Fichier à charger | Quand le charger | Ce qu'on en extrait |
|---|---|---|---|
| **1. Politiques communes** | [`framework/policies/adaptive-interaction-policy.md`](../../../../framework/policies/adaptive-interaction-policy.md) + [`framework/policies/expert-discovery-policy.md`](../../../../framework/policies/expert-discovery-policy.md) | **Toujours** dès le démarrage | Questionnement décisionnel guidé (`REV-R14.1`, `REV-R15`–`REV-R18`), priorisation qualitative, options contextualisées factuellement neutres, adaptation `Guided`/`Collaborative`/`Expert` et langage métier clair — **dans le strict respect de la neutralité `AC05`** (zéro recommandation finale ni biais `REX`). |
| **1. Socle entreprise** | `framework/catalogs/enterprise-principles.yaml` + `profiles/examples/<active-profile>/profile.yaml` | **Toujours** dès le démarrage | Les 9 principes `EAP-01`–`EAP-09`, les statuts de politique (`enterprise_policy_status`) déjà connus à réutiliser sans les redemander, et les contraintes de profil (`network_mode`, données synthétiques). |
| **2. Routage des patterns (`7A`)** | `framework/catalogs/architecture-patterns/index.yaml`, puis **`deterministic-and-integration.yaml` (`P01`–`P06`)** | **Toujours** avant d'ouvrir tout module IA | Source unique de vérité `P01`–`P18` (`REV-R09`) ; construction obligatoire de la ligne de base sans IA et examen du maintien/amélioration de l'existant (`P01`–`P06`). |
| **3. Modules `7A` ciblés** | `predictive-and-retrieval.yaml` (`P07`–`P09`), `generative-and-adaptation.yaml` (`P10`–`P14`), `orchestration-and-agentic.yaml` (`P15`–`P18`) | **Uniquement** pour les familles réellement pertinentes au mandat | Prérequis, contre-indications, compromis, moteurs de coûts, réversibilité et alternatives pour chaque option retenue (ne pas charger les 4 modules simultanément sans raison). |
| **4. Risques & mitigations (`7B`)** | `risks-and-mitigations/index.yaml` → `pattern-risk-matrix.yaml` → fiches ciblées de `risks.yaml` | Dès que les options candidates sont posées | Risques primaires et secondaires par pattern (`RSK-R01`–`RSK-R11`, `RSK-DA*`, `RSK-DC*`, `RSK-EV*`, `RSK-RG*`, `RSK-GE*`, `RSK-AG*`, `RSK-OP*`, `RSK-CO*`), contrôles communs, preuves attendues et risques résiduels. |
| **5. Critères & autorités (`7D`, `5L`, `7F`)** | `evaluation-criteria/criteria.yaml`, `authorities/decision-rights.yaml`, `knowledge-governance.yaml` | Lors de la définition de la grille de comparaison et du plan d'expérimentation | Critères `M7D-01`–`M7D-24`, règles de non-compensation et non-invention (`REV-R02`), autorités `L01`–`L28` (`L10`, `L11`, `L12`, `L13`, `L15`, `L17`, `L18`, `L22`, `L23`), et cycle de vie / veille `WCH-01`–`WCH-17` (`7F`). |
| **6. Livrable canonique** | `framework/templates/G08_comparison.csv` | Avant production des livrables | En-têtes exacts (12 colonnes primaires en liste blanche `REX` + colonnes 5D + `non_ai_baseline_flag` + `notes_neutral`). |

---

## 2. Activation conditionnelle du pack AWS (`providers/aws/` — `loaded_by_default: false`)

> **Règle d'isolation stricte (`ADR-003`) :** ne **jamais** charger `providers/aws/` pour un mandat local, sur site, hybride non AWS ou agnostique. Même lorsqu'AWS est en périmètre, les principes `EAP-01`–`EAP-09` et la ligne de base sans IA (`P01`–`P06`) demeurent prioritaires.

**Condition unique d'activation :** `G01_framing.md` ou le commanditaire inclut explicitement AWS (ou Amazon Bedrock, OpenSearch, Knowledge Bases, Step Functions, AgentCore) parmi les options d'hébergement ou de plateforme à comparer.

Lorsque cette condition est satisfaite, charger **à la demande** selon la matrice de portée (`providers/aws/well-architected/framework-and-lenses.yaml`) :

| Portée de l'option AWS comparée | Modules `providers/aws/` à charger | Points de vigilance obligatoires |
|---|---|---|
| **Toute option AWS** | `manifest.json` + `well-architected/framework-and-lenses.yaml` (`WA-CORE`) + `well-architected/applicability-controls-10c.yaml` (`C10-01`–`C10-17`) | Rappeler explicitement la **réserve `F10`** (documentation publique datée ≠ configuration de compte, quotas, résidence effective ou conformité bancaire). Ne jamais inventer de disponibilité régionale ou de fonctionnalité produit. |
| **Option GenAI / RAG / Modèles sur AWS (`P09`–`P15`)** | `WA-GENAI` (Generative AI Lens : `GENOPS`, `GENSEC`, `GENREL`, `GENPERF`, `GENCOST`, `GENSUS`) + `bedrock/model-selection-and-lifecycle.yaml` + `bedrock/rag-and-agentic-architectures.yaml` + `bedrock/security-eval-cost-resilience.yaml` | Vérifier sélection limitée de modèles au Canada (`ca-central-1`/`ca-west-1`), politiques de routage cross-Region/Global (`C10-14`, `L10`), cycle de vie Active/Legacy/EOL (`WCH-07`, `L18`), parité ACL Entra ID/Kafka distincte d'IAM/S3 (`RSK-R01`/`RSK-R02`), et repli sans génération (`P05`/`P09`, `C10-17`). |
| **Option agentique / multi-agents sur AWS (`P16`–`P18`)** | Ajouter `WA-AGENTIC` (Agentic AI Lens : `AGENTOPS`, `AGENTSEC`, `AGENTREL`, `AGENTPERF`, `AGENTCOST`, `AGENTSUS`) | Comparer d'abord contre Step Functions / orchestration déterministe (`P06`/`P15`), isoler lecture (`P16`) et écriture idempotente (`P17`), vérifier le statut GA vs Preview d'AgentCore avant toute dépendance, borner boucles/budgets/mémoire (`C10-06`, `C10-10`). |
| **Modèles supervisés / adaptation (`P07`, `P08`, `P14`)** | Ajouter `Machine Learning Lens` (et `Responsible AI Lens` si impact décisionnel client `EAP-09`) | Justifier `P14` uniquement après preuve d'échec stable de `P10`/`P12`, chiffrer données étiquetées, maintien et ré-entraînement. |
| **Repères méthodologiques vidéo AWS (`DCLIByl1H8I`)** | `references/methodological-video-guidance.yaml` (**zéro transcription embarquée**) | Mobiliser les chapitres pertinents à la comparaison : **Ch. 3** (sobriété déterministe), **Ch. 20** (séparation retrieval/génération), **Ch. 22** (modèle orienté segment & coût complet), **Ch. 23** (versionnement conjoint), **Ch. 30** (validation déterministe aux frontières d'outils), **Ch. 36–37** (tests d'impasses agentiques et jeux durables), **Ch. 48–49** (observabilité minimale, coûts réels et repli hors IA). |
