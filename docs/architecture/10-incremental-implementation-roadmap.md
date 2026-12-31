# 10 · Feuille de route d'implémentation incrémentale

Cette feuille de route traduit la stratégie d'architecture en **cinq phases incrémentales et réversibles** (Phase 0 à Phase 4). Elle respecte strictement deux principes directeurs :
1. **Démontrer la valeur de bout en bout au plus tôt** grâce à un incrément minimal vérifiable (**Phase 1 / Incrément 1 / MVP-0**) sans application serveur, sans connecteur SI et sans déploiement cloud ;
2. **Ne jamais ajouter une couche de complexité** (comptabilité de capacité, AI-DLC, BMAD, MCP, Bedrock, Strands ou LangGraph) sans **critère de déclenchement mesurable** et **approbation humaine explicite (`5L`)**.

---

## 1. Vue d'ensemble des phases

| Phase | Intitulé | Objectif mesurable | Cas `16F` cibles | Porte de décision humaine (`5L`) |
|---|---|---|---|---|
| **Phase 0** *(en cours)* | Bootstrap architectural & gouvernance | Ratifier les ADR (`ADR-001` à `ADR-007`), la structure du dépôt et `AGENTS.md`. | Prérequis `F08` | Arbitrage humain `L22` + `L27` sur la PR Mission 001 |
| **Phase 1 (Incrément 1 · MVP-0)** | **Socle minimal de bout en bout** (*Portable Skills + Workspace + Thin CLI Kernel*) | Permettre à 2 architectes de reprendre, calculer, contester et réviser `SIM-12-01` et `MC-01` sans historique de conversation (manuel, Claude Code, Copilot CLI). | **9 cas cœur** (`AC01`, `AC03`, `AC04`, `AC05`, `AC08`, `AC09`, `AC10`, `AC13`, `AC20`) + `AC17` (manuel/cross-host) | Validation `L22` / `L27` + `Essai 0` humain à l'aveugle |
| **Phase 2 (Incrément 2)** | Coordination complète, capacité, 12 compétences & évaluations EDD | Couvrir les 18 cas d'acceptation locaux (`16F`), les 12 compétences atomiques (`SKL-01`..`SKL-12`), les playbooks extraits (`PB-01`..`PB-14`) et la suite EDD complète (`E01`–`E14` + adversariaux). | **9 cas locaux restants** (`AC02`, `AC06`, `AC07`, `AC11`, `AC12`, `AC14`, `AC19`, `AC21`, `AC22`) | Qualification locale complète (`18/18` verts) + `L22` |
| **Phase 3 (Extensions optionnelles)** | Modules fournisseurs, MCP lecture seule & évaluation AI-DLC / BMAD | Activer uniquement les extensions prouvées : module `providers/aws/`, serveur MCP local/RO qualifié, ou benchmark contrôlé AI-DLC (Option B) / packaging BMAD (Option C). | `AC15` (MCP), `AC16` (Bedrock), comparatif `23E` (A+ vs B/C) | Profil d'évaluation distinct + `L07`, `L10`, `L15`, `L18`, `L22`, `F10` |
| **Phase 4 (Pilote d'entreprise contrôlé)** | Intégration SI restreinte & exploitation durable | Pilote limité sur profil d'entreprise réel approuvé (dépôts privés), éventuellement Strands/LangGraph/AgentCore si un besoin asynchrone/distribué est prouvé. | `AC18` + exigences `K01`–`K20` sur charge pilote | Actes complets `L01`–`L28`, dont **`L28` (Pilote)** et revue Risque/BSIF (`F09`) |

---

## 2. Zoom sur la Phase 1 — Le plus petit incrément fonctionnel de bout en bout (Incrément 1 / MVP-0)

### 2.1 Pourquoi cet incrément est le point d'équilibre optimal

- **Suffisamment petit** pour être livré rapidement par itérations atomiques en TDD, avec **2 dépendances runtime Python maximum**, **0 daemon**, **0 connecteur SI** et **0 ressource cloud**.
- **Suffisamment complet de bout en bout** pour prouver la promesse centrale du produit : *un second architecte reprend `SIM-12-01` et `MC-01` dans un autre environnement sans historique de conversation, détecte les pièces absentes/expirées, vérifie les calculs par segment, mène une contre-revue neutre `REX` et publie `R2` sans jamais corrompre `R1`*.

### 2.2 Livrables concrets de la Phase 1

1. **Socle dépôt & CI :** promotion de `/AGENTS.md`, `pyproject.toml`, workflow CI (`ruff`, `mypy`, `pytest`, `skills-ref validate`, détection de secrets).
2. **Méthode & schémas (`framework/`) :**
   - `framework/manifest.json` ;
   - 5 JSON Schemas Draft 2020-12 (`mandate`, `revision`, `evidence`, `decision`, `profile`) ;
   - 4 gabarits vierges (`G01_framing.md`, `G08_comparison.csv`, `G09_committee_note.md`, `H01_handover.md`) ;
   - 4 compétences Agent Skills strictement portables (`frame-mandate`, `compare-options`, `challenge-and-recommend`, `handover-and-resume`).
3. **Noyau déterministe mince (`src/architect_kernel/`) :**
   - `architect-kernel validate` (schémas, horodatages timezone-aware, intégrité empreintes) ;
   - `architect-kernel evaluate` (recalcul `Decimal` `G08` par segment, critères éliminatoires, surcoût marginal, `MC-01`) ;
   - `architect-kernel check-access` (vérification destination, classe, révocation et intervalle `[start, end)`) ;
   - `architect-kernel prepare-blind-pack` & `check-neutrality` (isolation `REX` et détection de biais dans titres/métadonnées) ;
   - `architect-kernel propose-revision` (transition atomique `TR26` avec Compare-And-Swap et mise en `proposals/` des conflits) ;
   - `architect-kernel handover` (génération/vérification de `H01_handover.md` et journalisation minimale `I10` dans `audit.jsonl`).
4. **Adaptateurs & jeux synthétiques :**
   - `adapters/claude-code/` et `adapters/copilot-cli/` (`install.sh` + `--uninstall` + `settings.recommended.json`) ;
   - `profiles/examples/synthetic-lab-v1/` ;
   - `workspaces/examples/sim-12-01-wealth/` et `workspaces/examples/mc-01-capital-markets/` + `evals/fixtures/blind/` séparé de `evals/oracles/`.
5. **Preuves de qualification Phase 1 :**
   - 100 % des tests TDD verts sur les **9 cas cœur** (`AC01`, `AC03`, `AC04`, `AC05`, `AC08`, `AC09`, `AC10`, `AC13`, `AC20`) ;
   - Épreuve croisée Claude Code ↔ GitHub Copilot CLI ↔ Mode manuel (`AC17`) ;
   - Exécution de **`Essai 0`** (2 humains, 45 min à l'aveugle) et journalisation des corrections de gabarits.

### 2.3 Critères de sortie obligatoires (Gate Phase 1 → Phase 2)

- Zéro échec sur les 9 cas d'acceptation cœur et sur `skills-ref validate` ;
- Zéro acte inventé, zéro exposition non autorisée, zéro perte de version ou de réserve lors des essais de reprise ;
- Désinstallation de chaque adaptateur prouvée sans aucune perte sur les dossiers synthétiques ;
- Validation humaine explicite (`L22`, `L27`) avant ouverture de la Phase 2.

---

## 3. Détail des Phases 2, 3 et 4 (Conditions de déclenchement et garde-fous)

### Phase 2 · Coordination complète, capacité et EDD (Incrément 2)
- **Périmètre :**
  - Décomposition complète des 12 compétences atomiques (`SKL-01`..`SKL-12`) et nettoyage des 14 playbooks (`PB-01`..`PB-14`) dans `framework/playbooks/` ;
  - Implémentation de la machine à états complète des lots, tentatives et réservations de capacité (`TR07`–`TR22`, `I02`, `I06`, `I07`, `I12`) ;
  - Tests TDD complets sur les 9 cas locaux restants (`AC02`, `AC06`, `AC07`, `AC11`, `AC12`, `AC14`, `AC19`, `AC21`, `AC22`), soldant les réserves techniques `F01`–`F07` ;
  - Harnais d'évaluation comportementale EDD (`evals/behavioral/`) couvrant `E01`–`E14` + scénarios adversariaux `ADV-01..03` avec suivi `pass@k` / `pass^k`.
- **Critère de sortie :** **18/18 cas locaux (`16F`) verts** en CI + `pass^3 = 100 %` sur les garde-fous critiques EDD.

### Phase 3 · Extensions optionnelles (déclenchées uniquement sur preuve)
Chaque sous-chantier de la Phase 3 est **indépendant et conditionnel** :
- **Extension 3A · Module fournisseur AWS (`providers/aws/`) :** déclenché uniquement sur besoin mandat AWS ; porte obligatoire `F10` (qualification d'applicabilité par charge) et `AC16` (surveillance des routes/traces).
- **Extension 3B · Serveur MCP en lecture seule (`I04`) :** déclenché uniquement lorsque ≥ 2 consommateurs distincts ou des sources SI en lecture seule justifient MCP ; audit juridique préalable de la licence du SDK MCP et validation obligatoire `AC15` (liste blanche d'opérations).
- **Extension 3C · Expérimentation comparative AI-DLC (Option B) :** déclenchée uniquement si un défaut reproductible de coordination apparaît sur **≥ 2 répétitions sur 3** en Option A+ (`23A`). Critère de conservation : zéro double source de vérité + gain net démontré en `Essai_Reprise_23.csv`.
- **Extension 3D · Adaptateur de packaging BMAD (Option C) :** déclenché uniquement à la demande d'une équipe déjà standardisée sur BMAD, sous condition de test de retrait `dry-run` sans perte du dossier.

### Phase 4 · Pilote d'entreprise et moteurs durables (conditionnel)
- **Prérequis absolus :** ratification métier `F09`, profil d'entreprise privé approuvé, revue de sécurité/vie privée et repères BSIF (`B-10`, `B-13`, `E-23`), et acte formel **`L28` (Ouverture de pilote)**.
- **Déclencheurs moteurs avancés :** **Strands Agents** uniquement pour un agent *headless* autonome nécessitant des hooks d'interception hors IDE/CLI ; **LangGraph** / **AgentCore** uniquement pour des workflows asynchrones durables multi-jours après validation d'idempotence et de `AC18`.

---

## 4. Plan de réversibilité et retour arrière par phase

| Phase | Procédure de retour arrière sans perte |
|---|---|
| **Phase 0** | Fermer la PR ou amender les ADR `Proposed` ; `docs/design/conception/` demeure intact. |
| **Phase 1** | Désinstaller les adaptateurs (`--uninstall`) ; conserver les dossiers de mandats texte lisibles manuellement et réverter la branche de livraison. |
| **Phase 2** | Conserver la compatibilité schématique descendante (`ADR-003`) ; désactiver le module de capacité ou revenir à la version SemVer précédente d'un `SKILL.md` (`15H`) sans affecter les mandats `R1`/`R2`. |
| **Phase 3** | Retirer l'extension optionnelle (module AWS, serveur MCP, wrapper AI-DLC ou module BMAD) ; le noyau CLI et les dossiers de mandats restent 100 % autonomes. |
| **Phase 4** | Basculer en mode manuel local (`K20`, `L20`) ou geler le pilote (`L25`) tout en préservant les révisions immuables et traces `I10`. |
