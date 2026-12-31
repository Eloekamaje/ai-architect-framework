# 11 · Backlog initial d'implémentation

Ce backlog traduit exactement la trajectoire réorganisée **`MVP-0A` → `MVP-0B` → `MVP-0C` → `MVP-1`** (`10-incremental-implementation-roadmap.md`). Il est pleinement aligné avec la stratégie de test (`08-testing-and-agent-evaluation-strategy.md`), notamment sur le phasage d'**`AC17`**, les **3 profils d'évaluation**, le **modèle d'état des preuves à 5 dimensions**, la **publication transactionnelle `HEAD.json`** et le **CLI Contract v1.0**.

> **Règle d'exécution :** aucune tâche n'est lancée avant la ratification humaine (`L22`, `L27`) de la PR #1. Aucune garantie technique n'est revendiquée avant l'achèvement vérifié de la tâche et de ses tests correspondants.

---

## 1. `MVP-0A` — Démonstration de valeur agentique (Valider l'expertise architecturale)

### Épic A1 · Fondation documentaire, profils synthétiques et catalogues d'architecture

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **A1-01** | Promouvoir `/AGENTS.md` et mettre en place la CI statique initiale (`skills-ref validate`, vérification liens, détection de secrets). | `21C`, `12-proposed-agents-md.md` | `/AGENTS.md`, `.github/workflows/ci-static.yml` | CI statique passe à vert ; `docs/design/conception/` demeure intact. | Gate Phase 0 (`L22`) |
| **A1-02** | Créer les deux profils synthétiques distincts **`synthetic-manual`** et **`synthetic-agentic`** (et le modèle de structure documenté pour `enterprise-approved` hors dépôt). | `14D`, `16E`, Constat 4 | `profiles/examples/synthetic-manual/`, `profiles/examples/synthetic-agentic/`, `profiles/README.md` | Les 5 statuts de contrainte (`mandatory`, `approved`, `preferred`, `unknown`, `forbidden`) sont normalisés ; interdiction explicite de données réelles/connecteurs/réseau. | `A1-01` |
| **A1-03** | Extraire les catalogues d'architecture neutres (`7A` options, `7B` risques, `7D` critères, `5L` actes) et le module de référence optionnel **AWS Lens** (`providers/aws/`). | `7A`, `7B`, `7C`, `7D`, `7F`, `5L`, `F10` | `framework/catalogs/*`, `providers/aws/{manifest.json,well-architected/,bedrock-governance/}` | `providers/aws/` est isolé, daté (`source_url`, `reviewed_at`), non chargé par défaut et porte explicitement la réserve `F10` (référence publique sans attestation de compte). | `A1-01` |

### Épic A2 · 4 compétences Agent Skills portables et 4 gabarits canoniques

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **A2-01** | Produire les 4 gabarits canoniques vierges : `G01_framing.md`, `G08_comparison.csv`, `G09_committee_note.md`, `H01_handover.md` (avec modèle d'état des preuves à 5 dimensions). | `7E`, `23B`, `INC-06`, Constat 5 | `framework/templates/{G01,G08,G09,H01}*` | Chaque gabarit sépare faits, hypothèses, statut `proposed` et autorité humaine ; `H01` résout définitivement la collision `G10`. | `A1-02` |
| **A2-02** | Rédiger les 4 compétences strictement portables (`agentskills.io`) : `frame-mandate`, `compare-options`, `challenge-and-recommend`, `handover-and-resume` + références ciblées. | `15` (`SKL-01..03, 05, 07..12`), `22B`, `23B`, `ADR-004` | `framework/skills/{frame-mandate,compare-options,challenge-and-recommend,handover-and-resume}/SKILL.md` | 100 % passent `skills-ref validate`, < 300 lignes chacun, zéro champ propriétaire d'hôte, rappel explicite que les pièces sont des données non fiables et qu'aucun contrôle C2 n'est encore actif en `MVP-0A`. | `A1-03`, `A2-01` |

### Épic A3 · Mandat synthétique de bout en bout & évaluation qualitative humaine

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **A3-01** | Construire le mandat synthétique complet `sim-12-01-wealth` (et `mc-01-capital-markets`) en isolant physiquement `evals/fixtures/blind/` (sans colonne `Avis` ni `G09`) d'`evals/oracles/`. | `13`, `17`, `19E`, `20A`, `INC-13`, Constat 3 | `workspaces/examples/{sim-12-01-wealth,mc-01-capital-markets}/`, `evals/fixtures/blind/`, `evals/oracles/` | Aucune fuite de corrigé ni de recommandation (`Avis`/`G09`) dans `evals/fixtures/blind/`. | `A2-01` |
| **A3-02** | Conduire l'**évaluation qualitative humaine** + **`Essai 0`** (45 min, 2 architectes à l'aveugle) sur le mandat synthétique et consigner les retours d'expertise architecturale. | `23E`, `K05`, Constat 7 | `evals/human-protocols/mvp-0a-qualitative-review.md`, `evals/human-protocols/essai-0.md` | Les architectes valident la valeur métier des 4 skills/catalogues, retrouvent 5/5 éléments critiques sans historique et autorisent le passage en `MVP-0B` (`L22`/`L27`). | `A2-02`, `A3-01` |

---

## 2. `MVP-0B` — Fiabilité déterministe (Noyau CLI, schémas & transactions)

### Épic B1 · Schémas canoniques, packaging Python 3.12+ et contrat CLI v1.0

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **B1-01** | Initialiser `pyproject.toml` (Python 3.12+, `PyYAML`, `jsonschema` épinglés par SHA-256 > 7 j), CI TDD (`ruff`, `mypy --strict`, `pytest`), `framework/manifest.json` et documentation wheelhouse/entreprise. | `14G`, `16E`, `ADR-003`, `ADR-007`, Constat 6 | `pyproject.toml`, `framework/manifest.json`, `.github/workflows/ci.yml` | Installation reproductible hors ligne testée ; 0 erreur `ruff`/`mypy`. | Gate `MVP-0A` |
| **B1-02** | Rédiger les JSON Schemas Draft 2020-12 : `mandate`, `head`, `revision_manifest`, **`evidence` (5 dimensions orthogonales)**, `decision`, `profile`, `cli_response_v1`. | `16B`, `ADR-002`, `ADR-007`, Constat 5 | `framework/schemas/*.schema.json` + tests positifs/négatifs | Rejette horodatages sans fuseau, intervalles invalides, preuves sans les 5 dimensions (`availability`, `completeness`, `temporal_validity`, `authorization`, `provenance`) ou `partial` sans `covered_scope`/`uncovered_scope`. | `B1-01` |
| **B1-03** | Implémenter l'ossature **CLI Contract v1.0** (`architect-kernel` : enveloppe JSON `stdout`, `stderr` diagnostics, codes de sortie `0..5`) + suite de tests de contrat **boîte noire**. | `ADR-007`, Constat 6 | `src/architect_kernel/cli.py`, `tests/contract/test_cli_contract.py` | Tous les codes `0..5` et schémas de réponse JSON sont vérifiés par invocation en sous-processus externe. | `B1-02` |

### Épic B2 · Contrôles de preuves, calculs, neutralité `REX` et décisions

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **B2-01** | Implémenter `evaluate` (`Decimal` exact `G08` par segment, critères éliminatoires, surcoût marginal, dénominateur nul, `MC-01`). | `7D`, `12`, `13`, `19E`, `AC13`, `E07`, `E08` | `src/architect_kernel/rules/evaluator.py`, `tests/acceptance/test_ac13.py` | Reproduit `36/40`, `35/40 = 87,5 % < 90 %`, `226/240 = 94,17 %`, `13,33 CAD`, élimination `C`, variation `MC-01` (`+2 % → -1 %`, `-3` pts). | `B1-03` |
| **B2-02** | Implémenter `check-access` sur le modèle à 5 dimensions (`AC03` destination, `AC04` couverture partielle, `AC08` révocation, `AC20` validité `[start, end)` à `09:30`, `10:00`, `12:00:00` exact, `13:00`) + prérequis **`AC17-core`**. | `I03`, `I04`, `I08`, `AC03`, `AC04`, `AC08`, `AC20`, `AC17-core`, `F04` | `src/architect_kernel/rules/access.py`, `tests/acceptance/test_ac03_ac04_ac08_ac20.py`, `test_ac17_core.py` | Retourne `exit 3` sans fuite de contenu/titre protégé ; gère `completeness=partial` (`AC04`) et `EX-17` expirée dès `12:00:00-05:00` (`AC20`). | `B1-03` |
| **B2-03** | Implémenter `prepare-blind-pack` (**projection sur liste blanche des 12 colonnes primaires excluant `Avis`**) et `check-neutrality` + **4 tests d'acceptation négatifs `AC05`**. | `I05`, `AC05`, `E09`, `L03`, Constat 3 | `src/architect_kernel/rules/neutrality.py`, `tests/acceptance/test_ac05.py` | Exclut automatiquement `Avis` et `CAD par succès net admissible` de `G08` ; les 4 tests négatifs (`Avis` réinjecté, biais dans corps Markdown, titre biaisé, présence `G09`/`.git/`) retournent `exit 3`. | `B1-03` |
| **B2-04** | Implémenter la validation des décisions (`decisions.jsonl`, `TR24`, rejet « OK » ambigu `AC09`) et la journalisation minimale `I10` (`audit.jsonl`, `occurred_at`/`received_at`, arrêt `exit 5` si indisponible `AC10`). | `I09`, `I10`, `TR24`, `AC09`, `AC10` | `src/architect_kernel/rules/decisions.py`, `audit/logger.py`, `tests/acceptance/test_ac09_ac10.py` | Bloque toute approbation implicite (`exit 3`) et toute mutation si `audit.jsonl` est indisponible (`exit 5`). | `B1-03` |

### Épic B3 · Publication transactionnelle (`HEAD.json`), reprise après crash et mise à jour des skills

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **B3-01** | Implémenter `propose-revision`, `validate`, `recover` et `handover` selon le protocole **instantanés immuables + `revision_manifest.json` (`SHA-256`) + verrou local + bascule atomique `HEAD.json`**. | `I01`, `I11`, `TR25`, `TR26`, `AC01`, `F01`, `ADR-002`, Constat 1 | `src/architect_kernel/workspace/{revisions,validator,recovery,handover}.py`, `tests/integration/test_tr26_transactions.py` | Concurrence locale `TR26` → `exit 4` + isolement sous `proposals/` ; crash simulé avant/après `os.replace(HEAD.json)` détecté (`exit 5`) et mis en quarantaine proprement ; altération d'un fichier de `R1` détectée (`exit 5`). | `B2-02`, `B2-04` |
| **B3-02** | Connecter les 4 compétences `SKILL.md` aux sous-commandes stables du CLI Contract v1.0 et exécuter la qualification complète `MVP-0B` sous profil **`synthetic-manual`**. | `16F` (9 cas cœur + `AC17-core`) | Mise à jour `framework/skills/*/SKILL.md` + `tests/acceptance/test_e2e_mvp0b.py` | 100 % des tests déterministes (`synthetic-manual`) verts en CI ; mise à jour explicite des garanties C2 prouvées vs limites OS C4. | `B2-01`–`B3-01` |

---

## 3. `MVP-0C` — Portabilité multi-hôtes (Claude Code & GitHub Copilot CLI)

### Épic C1 · Adaptateurs minces, reprise croisée `AC17` et tests d'installation/retrait

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **C1-01** | Construire `adapters/claude-code/` (`install.sh`, `--uninstall`, `settings.recommended.json`, `README.md`, `LIMITATIONS.md`). | `14F`, `22B`, `ADR-004` | `adapters/claude-code/*` + test install/retrait | Zéro logique métier dupliquée ; `--uninstall` laisse les dossiers 100 % valides (`validate` `exit 0`). | Gate `MVP-0B` |
| **C1-02** | Construire `adapters/copilot-cli/` (`install.sh`, `--uninstall`, profil restrictif, `README.md`, `LIMITATIONS.md` incluant avertissement `allowed-tools`). | `14F`, `22B`, `ADR-004`, Constat 2 | `adapters/copilot-cli/*` + test install/retrait | Exposition `.agents/skills/` (ou `.github/skills/`) vérifiée ; `--uninstall` laisse les dossiers 100 % valides (`exit 0`). | Gate `MVP-0B` |
| **C1-03** | Exécuter et consigner la qualification complète **`AC17`** (Claude Code ↔ GitHub Copilot CLI ↔ Manuel à droits réduits, sans historique) sous profil **`synthetic-agentic`**. | `AC17`, `23/Essai_Reprise_23.csv`, Constat 4 | Rapport `AC17` sous `evals/reports/` + entrée `Essai_Reprise_23.csv` | Reprise bidirectionnelle réussie sans fuite de contexte ni d'autorisation ; versions exactes d'hôtes et modèles consignées ; zéro perte de réserve. | `C1-01`, `C1-02` |

---

## 4. Amorce `MVP-1` — Industrialisation progressive (Aperçu ordonné)

À n'ouvrir qu'après validation humaine du jalon `MVP-0C` :

| ID | Lot `MVP-1` | Traçabilité v0.68 | Cas soldés |
|---|---|---|---|
| **M1-01** | Machine à états lots/tentatives/capacité (`I02`, `I07`, `TR07`–`TR22`), sélection modèle (`I06`), cycle de vie leçons (`I12`), relève droits réduits (`I11`) et exposition tardive (`I08`/`PB-11`). | `10B`, `16C`, `16D`, `F02`, `F05`–`F07` | `AC02`, `AC06`, `AC07`, `AC11`, `AC12`, `AC14`, `AC19`, `AC21`, `AC22` (`18/18` locaux) |
| **M1-02** | Décomposition des 12 compétences atomiques (`SKL-01`..`SKL-12`) + 14 playbooks nettoyés (`PB-01`..`PB-14`) + gabarits complets (`G02`–`G13`). | `15`, `03_Playbooks`, `7E`, `F03` | Couverture complète `T01`–`T17` |
| **M1-03** | Harnais comportemental EDD (`evals/behavioral/` sous `synthetic-agentic`) : `E01`–`E14` + `ADV-01..03` avec calcul `pass@k` / `pass^k`. | `15/Evaluation_Agents_15.csv`, `21D` | `E01`–`E14`, `M7D-01`–`M7D-24` |
| **M1-04** | Extensions conditionnelles `MVP-1B` (MCP lecture seule `AC15`, Bedrock `AC16`/`F10`, benchmark AI-DLC Option B ou packaging BMAD Option C si critères déclenchés). | `22E`, `23A`, `ADR-005` | `AC15`, `AC16`, comparatif `23E` |
| **M1-05** | Préparation pilote d'entreprise `MVP-1C` (`enterprise-approved` privé, distribution wheelhouse/binaire statique, IAM/DLP C5, revue BSIF `B-10`/`B-13`/`E-23`, acte `L28`). | `19H`, `5L`, `F09`, `ADR-007` | `AC18` (si AgentCore), pilote `L28` |
