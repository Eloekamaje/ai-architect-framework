# 04 · Sélection technologique et alternatives

Ce document présente une évaluation indépendante des **8 frameworks externes** exigés par la Mission 001, complétée par l'analyse des **2 environnements hôtes cibles** (Claude Code et GitHub Copilot CLI) et le choix de la **pile technique minimale** pour le noyau de validation déterministe.

Toutes les versions, dates de publication et licences ci-dessous ont été **vérifiées directement** sur les dépôts GitHub officiels et documentations primaires le **31 décembre 2026**.

---

## 1. Synthèse des décisions sur les 8 frameworks évalués

| Framework / Spécification | Dépôt officiel vérifié | Version / Tag vérifié (au 31/12/2026) | Licence vérifiée | Décision | Horizon |
|---|---|---|---|---|---|
| **Agent Skills Specification** | `agentskills/agentskills` | Spec active (`agentskills.io`, commit `main` 04/11/2026, pas de tag semver) | **Apache-2.0** (code) / **CC BY 4.0** (docs) | **Adopter** (format canonique) | `MVP-0A` |
| **AWS AI-DLC Workflows** | `awslabs/aidlc-workflows` | `v2.12.0` (09/12/2026, actif 31/12/2026) | **MIT-0** | **Emprunter les patrons ; Étendre / Évaluer en option** | `MVP-1B` (si défaut prouvé) |
| **GitHub Spec Kit** | `github/spec-kit` | `v1.5.1` (15/12/2026, actif 24/12/2026) | **MIT** | **Adopter la discipline SDD en dev ; Différer l'outillage** | `MVP-0A` (méthode) / `MVP-1B` (catalogues) |
| **BMAD Method** | `bmad-code-org/BMAD-METHOD` | `v7.3.0` (23/12/2026, actif 31/12/2026) | **MIT** (`LICENSE` vérifié ; API GitHub retourne `NOASSERTION`) | **Différer (packaging optionnel)** | `MVP-1B`+ (équipes BMAD) |
| **AWS Architecture Review Agent** | `aws-samples/sample-architecture-review-agent` | Non versionné (aucune release, 1 étoile, 17/10/2026) | **MIT-0** | **Référence de patrons uniquement (ne pas adopter en dépendance)** | `MVP-0A` / `MVP-0B` (patrons) |
| **Strands Agents** | `strands-agents/harness-sdk` (ex `sdk-python`) | `python/v1.71.0`, `typescript/v1.30.0`, `harness-cli/v0.7.2` (23/12/2026) | **Apache-2.0** | **Différer** | `MVP-1C` (agent autonome dédié) |
| **LangGraph** | `langchain-ai/langgraph` | Core `1.3.6` (22/12/2026), `checkpointpostgres==3.3.1` | **MIT** | **Différer** | `MVP-1C` (workflows durables multi-jours) |
| **Model Context Protocol (MCP)** | `modelcontextprotocol/modelcontextprotocol` | Spécification `2026-07-28` (actif 31/12/2026) | **Transition MIT → Apache-2.0** (code/spec) + **CC-BY-4.0** (docs hors spec) | **Différer en `MVP-0` ; Adopter sous condition en `MVP-1B`** | `MVP-1B` (multi-consommateurs / sources RO) |
| **Noyau déterministe & schémas de mandat** | Interne (`src/architect_kernel/`) | `0.1.0` (à créer, CLI Contract v1.0) | Interne / à définir | **Construire en interne** | `MVP-0B` |

---

## 2. Analyse détaillée des 8 frameworks

### 2.1 Agent Skills Specification (`agentskills/agentskills`) — **ADOPTER**

- **Ce qu'il apporte :** format ouvert minimaliste (`<skill-name>/SKILL.md` + dossiers optionnels `references/`, `scripts/`, `assets/`), divulgation progressive native en 3 paliers (~100 jetons métadonnées, <5 000 jetons corps, ressources à la demande) et outil de validation de référence (`skills-ref validate`).
- **Compatibilité vérifiée :** supporté nativement par **Claude Code** et **GitHub Copilot CLI** (ainsi que de nombreux autres agents CLI/IDE).
- **Limites et contraintes :**
  - Le champ `allowed-tools` est **expérimental** et son comportement n'est pas garanti de façon homogène entre hôtes.
  - Les extensions frontmatter de Claude Code (`context: fork`, `disable-model-invocation`, `agent`, `paths`) ne font pas partie du standard portable.
  - La documentation est sous licence **CC BY 4.0** (obligation d'attribution en cas de reprise d'extraits de spec) ; le code (`skills-ref`) est sous **Apache-2.0**.
- **Décision :** **Adopter** comme format de distribution canonique de l'ensemble de la méthode (`framework/skills/`), en se limitant strictement aux champs standards du frontmatter (`name`, `description`, `license`, `compatibility`, `metadata`).

### 2.2 AWS AI-DLC Workflows (`awslabs/aidlc-workflows`) — **EMPRUNTER LES PATRONS / ÉTENDRE EN OPTION**

- **Ce qu'il apporte (`v2.12.0`) :** une architecture remarquable de « harness engineering » séparant *données déclaratives* (34 étapes, 15 agents, 11 périmètres, règles, capteurs) et *code d'orchestration* (`core/tools/aidlc-orchestrate.ts`, outil CLI déterministe lisant `aidlc-state.md` et `stage-graph.json`), compatible multi-hôtes (Claude Code, Kiro, Codex, Cursor, OpenCode, GitHub Copilot).
- **Licence :** **MIT-0** (très permissive, aucune obligation d'attribution requise).
- **Pourquoi ne pas l'adopter dès la Phase 1 :**
  1. **Désalignement sémantique :** AI-DLC est conçu pour le *cycle de développement logiciel* (Inception → Construction → Operations). Ses portes d'approbation de développement ne remplacent pas les actes de gouvernance d'architecture (`L01`–`L28`).
  2. **Risque de double source de vérité :** son fichier `aidlc-state.md` entrerait en concurrence avec l'état versionné du dossier de mandat (`revisions.yaml`, `mandate.yaml`).
  3. **Coût d'entrée injustifié :** ajoute une chaîne de compilation TypeScript/Node et une maintenance de correspondances avant qu'aucun défaut de coordination manuelle ne soit mesuré.
- **Décision :** **Emprunter** dès la Phase 1 ses deux meilleurs principes (liaison asymétrique étape → rôle, outil CLI déterministe stateless) ; **différer l'intégration AI-DLC** en Phase 3 comme variante optionnelle B, déclenchée uniquement si le critère empirique de `23A` (défaut reproductible ≥ 2 fois sur 3 en Option A+ résolu par B) est démontré.

### 2.3 GitHub Spec Kit (`github/spec-kit`) — **ADOPTER LA DISCIPLINE / DIFFÉRER L'OUTILLAGE**

- **Ce qu'il apporte (`v1.5.1`) :** boîte à outils mature (157k étoiles, MIT) structurant les processus *Spec-Driven Development*, *Bug fixing* et *Idea assessment*, dotée de **Presets** (normes organisationnelles/réglementaires), **Extensions**, **Workflows & Overlays**, **Bundles** et **Catalogues hors ligne / air-gapped**.
- **Nuance importante par rapport à `22A` :** le chapitre 22 ne l'a évalué que comme outil de dev pour Devin. En réalité, ses mécanismes de **Preset** et de **Catalogue air-gapped** pourraient devenir pertinents à terme pour diffuser des normes d'entreprise en environnement déconnecté.
- **Limites :** introduire Spec Kit comme couche normative du produit créerait une seconde source de vérité concurrente aux spécifications `16B`–`16F` et imposerait son modèle de packaging CLI Python.
- **Décision :** **Adopter la discipline** *Spécification → Plan → Tâches → Vérification* pour développer le framework (chaque PR tracée vers `16D`/`16F`), sans installer Spec Kit comme dépendance produit. Réévaluer ses catalogues air-gapped en Phase 3+ si un besoin de diffusion d'entreprise déconnectée est confirmé.

### 2.4 BMAD Method (`bmad-code-org/BMAD-METHOD`) — **DIFFÉRER (EXTENSION OPTIONNELLE)**

- **Ce qu'il apporte (`v7.3.0`) :** framework agile complet structuré en **modules Agent Skills** installables via `npx skills add ... --skill '*'`, doté d'un agent « Chief of Staff » (`bmad`), d'un cycle de vie complet (`setup`, `status`, désinstallation avec aperçu `dry-run` préservant `_bmad/custom/`), et d'un module d'évaluation de skills (`toolsmith` / `bmad-eval`).
- **Licence :** fichier `LICENSE` en **MIT** (attention : l'API GitHub retourne `NOASSERTION` en raison de la mention de `CONTRIBUTORS.md`, et les modules satellites comme `tea` ou `bmad-loop` vivent dans des dépôts séparés à auditer individuellement avant toute redistribution).
- **Limites :** dépendance à l'écosystème Node/`npx`, présence d'un agent coordinateur opinioné (`bmad`) créant un risque de double orchestration, aucune garantie supplémentaire sur les droits ou preuves (`23C`).
- **Décision :** **Différer** le packaging en module BMAD (Option C) aux organisations déjà équipées de BMAD ; **s'inspirer** de son contrat de retrait propre (`dry-run` + préservation des dossiers utilisateur) et des idées d'évaluation de `bmad-eval`.

### 2.5 AWS Sample Architecture Review Agent (`aws-samples/sample-architecture-review-agent`) — **PATRONS UNIQUEMENT**

- **Ce qu'il apporte :** exemple de référence (MIT-0) illustrant une revue de modèles CloudFormation déployée sur Amazon Bedrock AgentCore Runtime, combinant : (1) **analyse statique déterministe** (89 règles Well-Architected + 10 règles d'entreprise) ; (2) **analyse sémantique par LLM** ; (3) **enrichissement documentaire via MCP** ; et (4) **refus d'écriture imposé par la plateforme** via politique Cedar `forbid` (`DenyInfraModify`).
- **Pourquoi ne PAS l'adopter comme code :** dépôt d'exemple non versionné (0 release, 1 étoile), strictement couplé à CloudFormation, Cognito et AgentCore Runtime, totalement étranger aux dossiers d'architecture non-AWS et locaux.
- **Décision :** **Ne pas adopter comme dépendance.** **Réutiliser intégralement deux patrons architecturaux** : la séparation *contrôle déterministe → interprétation sémantique → enrichissement sourcé*, et le principe que toute interdiction d'action doit être appliquée *hors du LLM*.

### 2.6 Strands Agents (`strands-agents/harness-sdk`) — **DIFFÉRER**

- **Ce qu'il apporte :** SDK open source multi-langages (Python `v1.71.0`, TypeScript `v1.30.0`, Rust `v0.1.0`, Apache-2.0) unifiant désormais l'ancien `sdk-python` dans `harness-sdk`, fournissant une boucle agentique contrôlable avec hooks d'interception (`beforeToolCall`/`afterToolCall`) et interruptions.
- **Pourquoi différer :** en Phase 1 et Phase 2, Claude Code et GitHub Copilot CLI assurent déjà le harnais conversationnel et l'exécution d'outils, tandis que notre noyau déterministe ne réalise aucun appel LLM. Introduire Strands imposerait de construire une application agentique autonome (contredisant le principe *« ne pas présumer qu'une application autonome est requise »*).
- **Déclencheur de réévaluation :** besoin avéré en Phase 3/4 d'un agent spécialiste *headless* (ex. exécution CI/batch ou contrôleur multi-outils indépendant des IDE/CLI) nécessitant des hooks programmatiques avant appel d'outil.

### 2.7 LangGraph (`langchain-ai/langgraph`) — **DIFFÉRER**

- **Ce qu'il apporte (`1.3.6`, MIT) :** moteur de graphes d'exécution stateful et API fonctionnelle avec persistance de checkpoints (`checkpointpostgres`, etc.) et primitives d'interruption humaine (`interrupt()`).
- **Pourquoi différer :**
  1. Un point de reprise technique LangGraph ne constitue ni une révision documentaire de mandat, ni une revalidation des droits courants (`21A`, `22D`).
  2. En Phase 1–2, l'état durable est porté par le **dossier de mandat versionné Git** : reprendre un travail après 3 jours consiste à ouvrir `H01_handover.md` et `mandate.yaml`, pas à désérialiser une thread d'exécution LLM.
  3. Coût élevé de complexité opérationnelle (base de checkpoints, gestion d'idempotence des effets externes, couplage écosystème LangChain).
- **Déclencheur de réévaluation :** Phase 4 uniquement, si des investigations asynchrones multi-jours impliquant des appels distants et des attentes humaines en serveur géré justifient un moteur durable.

### 2.8 Model Context Protocol (`modelcontextprotocol/modelcontextprotocol`) — **DIFFÉRER PUIS ADOPTER SOUS CONDITION**

- **Ce qu'il apporte (`2026-07-28`) :** standard JSON-RPC 2.0 exposant `Resources`, `Prompts`, `Tools`, `Elicitation`, et de nouvelles extensions optionnelles (`Tasks`, `Skills over MCP`, `MCP Apps`).
- **Contrainte de licence critique :** le projet est en **transition de licence MIT → Apache-2.0** (contributions nouvelles Apache-2.0, anciennes contributions non re-licenciées toujours MIT, documentation hors spécification CC-BY-4.0). Toute intégration de SDK MCP en entreprise requiert une vérification juridique de la version exacte du SDK retenu.
- **Contrainte de sécurité critique :** la spécification MCP rappelle explicitement qu'elle **ne peut pas faire respecter le consentement, l'autorisation ni la fiabilité des descriptions d'outils au niveau du protocole** — toute sécurité doit être appliquée côté serveur et hôte (confirmant `AC15` : refuser toute opération MCP nouvellement exposée tant qu'elle n'est pas qualifiée).
- **Pourquoi différer en Phase 1 :** un serveur MCP local ajoute de la plomberie (transport stdio, configuration par hôte, surface d'attaque d'outils) alors que des fichiers locaux + un CLI déterministe simple répondent à 100 % du besoin MVP-0.
- **Déclencheur d'adoption (Phase 2/3) :** lorsque **au moins deux consommateurs distincts** (ex. Claude Code + Copilot CLI + outil d'audit) doivent invoquer les mêmes opérations de consultation en lecture seule ou que des connecteurs d'entreprise en lecture seule (SharePoint, Jira, CMDB, registre d'architecture) sont formellement autorisés (`I04`, `AC15`).

---

## 3. Comparaison des environnements hôtes cibles

| Critère | **Claude Code** (Cible 1) | **GitHub Copilot CLI** (Cible 2) | Conséquence architecturale |
|---|---|---|---|
| **Standard de compétence** | Agent Skills (`SKILL.md`) | Agent Skills (`SKILL.md`) | Format commun validé ; authored une seule fois dans `framework/skills/`. |
| **Chemins de découverte projet** | `.claude/skills/` (et `--add-dir`) | `.github/skills/`, `.claude/skills/`, `.agents/skills/` | Utiliser une source neutre `framework/skills/` + adaptateurs minces d'exposition. |
| **Isolation en sous-agent** | `context: fork` + `agent` (propriétaire Claude Code) | Non équivalent via frontmatter portable | Ne pas s'appuyer sur `context: fork` pour garantir l'indépendance `REX` (`AC05`) : imposer une **session vierge sur répertoire isolé** pour les deux hôtes. |
| **Contrôle d'invocation** | `disable-model-invocation: true` (propriétaire) | `/skills disable` ou invocation explicite `/skill-name` | Ne pas coder la sécurité sur l'auto-invocation ; l'exécution de toute mutation passe par validation CLI explicite. |
| **Portée d'`allowed-tools`** | Expérimental ; complété par `.claude/settings.json` et hooks `PreToolUse` / `PreSkillShellCommand` | Avertissement officiel : omettre un outil ne garantit **pas** une confirmation | **Ne jamais** considérer `allowed-tools` comme contrôle d'accès ; documenter les permissions hôtes effectives et bloquer hors LLM. |
| **Mode hors-ligne / sans modèle** | Nécessite un fournisseur configuré | Nécessite authentification Copilot | Le noyau CLI + les gabarits doivent rester **100 % exécutables sans aucun des deux hôtes** (`K20`). |

---

## 4. Sélection de la pile technique du noyau déterministe minimal (`src/architect_kernel/`)

La conception (`20/Passage_Devin_20.md`) demande de proposer un **choix motivé et une alternative** sans présumer d'un langage par analogie avec les outils de développement.

### Comparaison des options pour un CLI local stateless de validation

| Critère | **Option retenue : Python 3.12+** | **Alternative 1 : TypeScript / Node.js 22+** | **Alternative 2 : Go 1.23+ (binaire statique)** |
|---|---|---|---|
| **Adéquation profil équipe IA** | **Très forte** — langage standard des architectes et ingénieurs IA (mentionné en `19A`), aligné avec le validateur officiel `skills-ref` (Python) et l'écosystème d'évaluation IA. | Moyenne — naturel si l'on adopte AI-DLC ou BMAD (`npx`), moins familier aux équipes data/ML. | Faible côté équipes IA, excellent côté plateforme/DevOps. |
| **Dépendances minimales** | Très faibles : `stdlib` (`csv`, `json`, `datetime`, `hashlib`, `pathlib`, `argparse`) + seulement 2 dépendances vérifiées : `PyYAML` et `jsonschema` (ou `pydantic` v2). | Nécessite `node_modules` / bundler ou `tsx`, chaîne d'approvisionnement npm plus large et sensible. | Zéro dépendance à l'exécution (binaire unique), compilation croisée triviale. |
| **Précision calculs & dates** | `decimal.Decimal` natif (zéro erreur virgule flottante sur coûts CAD et pourcentages) et `datetime` avec `timezone`/`zoneinfo` natif. | `number` IEEE 754 par défaut (risque d'arrondi financier sans bibliothèque dédiée). | `time.Time` robuste, mais décimal exact exige une lib externe. |
| **Déterminisme et tests TDD** | `pytest` mature, exécution en millisecondes, typage statique vérifiable (`mypy` / `ruff`). | `vitest`, très rapide également. | `go test` intégré, extrêmement rapide. |
| **Évolutivité vers Phase 3/4** | Directement compatible avec `skills-ref`, SDK MCP Python, Strands Python, LangGraph Python si jamais retenus. | Directement compatible avec AI-DLC (`.ts`), BMAD (`npx`), Strands TS. | Nécessiterait une réécriture ou pont IPC pour les outils d'évaluation IA Python. |

### Choix retenu et portabilité contractuelle (`ADR-007`)

- **Implémentation de référence (`MVP-0B`) :** **Python 3.12+** avec 2 dépendances runtime épinglées par SHA-256 (`PyYAML`, `jsonschema`), `decimal.Decimal` et `datetime`/`zoneinfo` (timezone-aware strict) en stdlib.
- **Contrat CLI indépendant du langage (`CLI Contract v1.0`) :** enveloppe JSON stable sur `stdout`, diagnostics humains sur `stderr`, **6 codes de sortie sémantiques immuables en `v1.x`** (`0` OK, `1` erreur interne, `2` usage/schéma, `3` règle bloquante, `4` conflit concurrence `TR26`, `5` échec audit/intégrité/crash) et **tests de contrat boîte noire** en sous-processus.
- **Contraintes de distribution d'entreprise (`MVP-1C`) :** support des réseaux déconnectés/air-gapped via miroir PyPI interne ou wheelhouse hors ligne avec SBOM ; si les postes d'entreprise interdisent Python 3.12+ (AppLocker / MDM), réimplémentation réversible du même **CLI Contract v1.0** en binaire statique signé (**Go** ou **Rust**) sans impacter aucun skill ni aucun dossier de mandat.
- **Alternative documentée :** **TypeScript / Node.js 22+** (avec `zod` et `vitest`) uniquement si l'organisation impose Node ou adopte AI-DLC / BMAD en `MVP-1B`.
