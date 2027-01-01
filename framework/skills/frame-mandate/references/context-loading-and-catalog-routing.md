# Routage dynamique des catalogues et divulgation progressive (`frame-mandate`)

Ce guide indique quels artefacts de Mission 002A charger **à la demande** durant un atelier `frame-mandate`, afin de garder le contexte sobre et neutre vis-à-vis des fournisseurs.

---

## 1. Ordre de chargement progressif (socle neutre `framework/`)

| Phase de l'atelier | Fichier à charger | Quand le charger | Ce qu'on en extrait |
|---|---|---|---|
| **1. Initialisation** | `framework/policies/adaptive-interaction-policy.md` | **Toujours** dès le tour 1 | Politique transverse de questionnement guidé (`REV-R14.1`), posture conseil (`REV-R14.2`), contrat portable (15 attributs), séparation strictement neutre factuel vs conseil, registre métier clair et dégradation progressive multi-hôtes. |
| **1. Initialisation** | `framework/policies/expert-discovery-policy.md` | **Toujours** dès le tour 1 | Découverte pilotée par les décisions (`REV-R15`), priorisation qualitative (`REV-R16`), génération d'options expertes (`REV-R17`), valeur progressive (`REV-R18`), préférences `Guided`/`Collaborative`/`Expert`, 16 dimensions dynamiques et critères d'achèvement mappés sur `TR01`–`TR26`/`G01`. |
| **1. Initialisation** | `references/expert-prioritization-and-option-generation.md` | À la demande dès que plusieurs incertitudes ou options de réponse sont à arbitrer | Grille opérationnelle de priorisation qualitative (`Blocking` → `Unnecessary`) et méthode de construction d'options contextualisées marchés des capitaux / gestion de patrimoine. |
| **1. Initialisation** | `framework/catalogs/enterprise-principles.yaml` | **Toujours** dès le tour 1 | Les 9 principes `EAP-01`–`EAP-09` (existant d'abord, déterministe avant IA, local/hybride/cloud, Kafka, Entra ID/OIDC, APIs, classification des dérivés, standards EA, gouvernance modèles). |
| **1. Initialisation** | `profiles/examples/<active-profile>/profile.yaml` | **Toujours** si un profil est fourni | Statuts de politique (`enterprise_policy_status` : `mandatory`/`approved`/`preferred`/`unknown`/`forbidden`), `network_mode`, contraintes de données synthétiques — à réutiliser sans les redemander tout en qualifiant les 5 autres dimensions (`REV-R11`). |
| **2. Gouvernance & droits** | `framework/catalogs/authorities/decision-rights.yaml` | Dès qu'on identifie les décideurs ou un blocage | Actes `L01`–`L28` (`L01` cadrage, `L02`/`L04` données/habilitations, `L10` destination/plateforme, `L15` sécurité/conformité, `L21` autonomie, `L22` architecture, `L25` incident). |
| **3. Adéquation IA & options** | `framework/catalogs/architecture-patterns/index.yaml` | Lors de la décomposition par tâche | Source unique de vérité `P01`–`P18` (`REV-R09`) ; **lire d'abord `deterministic-and-integration.yaml` (`P01`–`P06`)** avant d'ouvrir les modules prédictifs/retrieval (`P07`–`P09`), génératifs (`P10`–`P14`) ou agentiques (`P15`–`P18`). |
| **4. Métriques & seuils** | `framework/catalogs/evaluation-criteria/criteria.yaml` | Lors de la définition des résultats mesurables | Critères `M7D-01`–`M7D-24` et rappel strict de la règle `REV-R02` (ne jamais inventer de `measurement_date` ni d'`evidence_ref`). |
| **5. Risques préliminaires** | `framework/catalogs/risks-and-mitigations/index.yaml` puis `pattern-risk-matrix.yaml` et entrées ciblées de `risks.yaml` | Dès que les frontières de confiance ou une classification sensible apparaissent | Risques `7B` applicables aux patterns candidats (ex. `RSK-R01`/`RSK-R02`/`RSK-R03` droits et révocation, `RSK-R04` journaux/preuve `REV-R08`, `RSK-DA01`/`RSK-DA02` données/dérivés, `RSK-DC01`–`RSK-DC05` qualité/fraîcheur). |
| **6. Production du livrable** | `framework/templates/G01_framing.md` | Avant la synthèse finale | Structure canonique exacte du livrable `G01` en statut `proposed`. |

---

## 2. Activation conditionnelle du pack AWS (`providers/aws/` — NON chargé par défaut)

> **Règle d'isolation stricte :** ne **jamais** charger `providers/aws/` pour un mandat local, hybride non AWS, agnostique ou indéterminé.

**Condition unique d'activation :** le mandat ou le commanditaire mentionne explicitement AWS (ou un service AWS comme Amazon Bedrock, Knowledge Bases, AgentCore) comme cible ou contrainte à examiner.

Si et seulement si cette condition est remplie :
1. Lire `providers/aws/manifest.json` et rappeler explicitement la **réserve `F10`** (références publiques AWS datées, ne valent ni attestation de compte, ni conformité bancaire, ni disponibilité régionale garantie).
2. Consulter `providers/aws/well-architected/applicability-controls-10c.yaml` (`C10-01`–`C10-17`) pour identifier dès le cadrage les contrôles d'applicabilité AWS pertinents (résidence, sélection limitée de modèles au Canada `ca-central-1`/`ca-west-1`, sécurité documentaire distincte des appels modèle, cycle de vie).
3. Consulter `providers/aws/references/methodological-video-guidance.yaml` (repères issus des chapitres `19` et `22` de la conception, **sans transcription**) — en particulier pour le cadrage :
   - **Ch. 1 :** valeur métier et preuve bornée avant généralisation (`T01`, `T02`) ;
   - **Ch. 3 :** architecture sobre — alternatives déterministes avant toute complexité IA (`T03`, `T04`) ;
   - **Ch. 13 :** conditions d'arrêt explicites dès le cadrage (`T02`, `T15`) ;
   - **Ch. 20 / 22 / 23 / 30 / 36 :** uniquement comme points d'attention de cadrage (séparation retrieval/génération, coût complet, versionnement conjoint, validation déterministe aux frontières d'outils, tests d'impasses agentiques) — **sans recommander prématurément Bedrock, RAG ou AgentCore**.
