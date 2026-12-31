# 10 · Feuille de route d'implémentation incrémentale

Cette feuille de route réorganise la trajectoire en **paliers courts et démontrables** (`Phase 0` → `MVP-0A` → `MVP-0B` → `MVP-0C` → `MVP-1`) afin de **valider l'expertise architecturale du framework au plus tôt**, avant d'investir dans le durcissement déterministe, la portabilité multi-hôtes et l'industrialisation progressive (Constat 7).

### Règles invariantes appliquées dès le premier incrément (`MVP-0A`)
1. **Restrictions de sécurité obligatoires dès le Jour 1 :** données **100 % synthétiques**, zéro connecteur SI, zéro déploiement cloud, zéro accès réseau non sollicité, séparation physique entre `evals/fixtures/blind/` et `evals/oracles/`.
2. **Honnêteté technique stricte :** **aucune garantie technique déterministe n'est revendiquée avant d'avoir été implémentée et prouvée par des tests automatisés** (pas de garantie C2 en `MVP-0A`, pas de qualification multi-hôtes `AC17` avant `MVP-0C`, pas d'autorisation entreprise C5 avant `MVP-1C`).

---

## 1. Vue d'ensemble des paliers

| Palier | Intitulé | Objectif principal | Profil d'évaluation | Critère de passage (Gate humain `5L`) |
|---|---|---|---|---|
| **Phase 0** *(PR #1)* | Bootstrap architectural | Ratifier les ADR (`ADR-001`–`ADR-007`), la structure du dépôt et `AGENTS.md`. | Documentaire | Approbation humaine `L22` + `L27` |
| **`MVP-0A`** | **Démonstration de valeur agentique** | Prouver rapidement que le framework produit une réelle expertise d'architecte de solutions IA sur un mandat synthétique de bout en bout. | `synthetic-manual` + `synthetic-agentic` *(revue qualitative humaine)* | Évaluation qualitative humaine favorable + `Essai 0` (calibrage) — **zéro garantie C2 revendiquée** |
| **`MVP-0B`** | **Fiabilité déterministe** | Implémenter et prouver en TDD le noyau CLI (`CLI Contract v1.0`), les schémas (preuves 5 dimensions), la liste blanche `REX` et les révisions transactionnelles (`HEAD.json`). | `synthetic-manual` *(CI 100 % déterministe)* | **9 cas cœur** (`AC01`, `AC03`, `AC04`, `AC05`, `AC08`, `AC09`, `AC10`, `AC13`, `AC20`) + `AC17-core` verts en CI |
| **`MVP-0C`** | **Portabilité multi-hôtes** | Industrialiser les adaptateurs minces **Claude Code** et **GitHub Copilot CLI**, prouver la reprise croisée sans historique et la désinstallation sans perte. | `synthetic-agentic` *(hôtes réels épinglés)* | **`AC17` complet** validé dans les deux sens (Claude ↔ Copilot ↔ Manuel) + tests install/`--uninstall` verts |
| **`MVP-1`** | **Industrialisation progressive** (`1A`, `1B`, `1C`) | Compléter les 18 cas locaux + 12 skills + EDD (`1A`), activer les extensions prouvées MCP/AWS/AI-DLC/BMAD (`1B`), puis ouvrir le pilote d'entreprise (`1C`). | `synthetic-manual`, `synthetic-agentic`, puis `enterprise-approved` | `18/18` cas locaux (`1A`), critères objectifs d'extension (`1B`), actes `L01`–`L28` + BSIF (`1C`) |

---

## 2. Détail des incréments `MVP-0A`, `MVP-0B`, `MVP-0C` et `MVP-1`

### `MVP-0A` — Démonstration de valeur agentique *(valider l'expertise architecturale en premier)*

- **Contenu livré :**
  1. **4 compétences Agent Skills strictement portables (`framework/skills/`) :** `frame-mandate`, `compare-options`, `challenge-and-recommend`, `handover-and-resume` (validées statiquement par `skills-ref validate`).
  2. **4 gabarits canoniques vierges (`framework/templates/`) :** `G01_framing.md`, `G08_comparison.csv`, `G09_committee_note.md`, `H01_handover.md`.
  3. **Profils d'entreprise synthétiques (`profiles/examples/`) :** `synthetic-manual/` et `synthetic-agentic/` (avec les 5 statuts de contrainte et la matrice d'autorités synthétiques).
  4. **Catalogues d'architecture neutres (`framework/catalogs/`) et références AWS Lens optionnelles (`providers/aws/`) :** extraction propre des options `7A`, risques `7B`, critères `7D`, actes `5L`, et module optionnel AWS Well-Architected / Generative AI Lens & Agentic AI Lens (`7C`/`7F`, chargé uniquement sur mandat AWS, avec réserve explicite `F10` qu'il s'agit de documentation de référence sans qualification de compte).
  5. **Mandat synthétique de bout en bout (`workspaces/examples/`) :** `sim-12-01-wealth` (et `mc-01-capital-markets`), séparé physiquement d'`evals/fixtures/blind/` et `evals/oracles/`.
  6. **Évaluation qualitative humaine :** parcours guidé complet + **`Essai 0`** (2 humains, 45 min à l'aveugle) évaluant la pertinence architecturale, la qualité des compromis/objections et l'utilisabilité des gabarits.
- **Restrictions de sécurité actives dès `MVP-0A` :** données synthétiques uniquement, aucun connecteur SI, aucun cloud, pas d'accès réseau, isolation physique des corrigés, et **mention explicite qu'aucun contrôle déterministe automatisé (C2) n'est encore actif**.
- **Gate `MVP-0A` → `MVP-0B` :** confirmation humaine que les livrables produits apportent une réelle valeur d'architecture IA justifiant l'investissement dans le noyau déterministe.

### `MVP-0B` — Fiabilité déterministe *(verrouiller les invariants critiques en TDD)*

- **Contenu livré :**
  1. **Schémas JSON Draft 2020-12 (`framework/schemas/`) :** `mandate`, `revision_manifest`, `head`, `evidence` (modèle à **5 dimensions orthogonales** couvrant `AC04`), `decision`, `profile` et `manifest.json`.
  2. **Noyau CLI déterministe mince (`src/architect_kernel/`) :** implémentation Python 3.12+ (2 dépendances runtime : `PyYAML`, `jsonschema`) conforme au **CLI Contract v1.0** (`ADR-007` : `stdout` JSON normalisé, codes de sortie `0..5`, tests boîte noire).
  3. **Contrôles des preuves et de neutralité :** `evaluate` (`Decimal` `G08`, `AC13`, `MC-01`), `check-access` (`AC03`, `AC04`, `AC08`, `AC20` avec bornes `[start, end)`), `prepare-blind-pack` par **liste blanche stricte** excluant la colonne `Avis` + `check-neutrality` (`AC05` + 4 tests négatifs), `decisions` (`AC09`), `audit.jsonl` (`AC10`).
  4. **Révisions transactionnelles (`ADR-002`) :** staging scellé, instantanés immuables + `SHA-256`, verrou local `.locks/publish.lock`, bascule atomique **`HEAD.json`** (`TR26`, `AC01`), commande `recover` (détection de révisions incomplètes et reprise après crash).
  5. **Suite TDD automatisée complète en CI (`synthetic-manual`) :** 9 cas cœur (`AC01`, `AC03`, `AC04`, `AC05`, `AC08`, `AC09`, `AC10`, `AC13`, `AC20`) + prérequis `AC17-core` + tests de contrat boîte noire.
- **Gate `MVP-0B` → `MVP-0C` :** 100 % des tests déterministes verts en CI ; les garanties applicatives C2 peuvent désormais être documentées avec précision (tout en conservant les limites OS C4 explicites).

### `MVP-0C` — Portabilité multi-hôtes *(valider Claude Code & GitHub Copilot CLI sur le terrain)*

- **Contenu livré :**
  1. **Adaptateur Claude Code (`adapters/claude-code/`) :** `install.sh` + `--uninstall`, `settings.recommended.json`, `README.md`, `LIMITATIONS.md`.
  2. **Adaptateur GitHub Copilot CLI (`adapters/copilot-cli/`) :** `install.sh` + `--uninstall`, profil CLI restrictif, `README.md`, `LIMITATIONS.md` (documentant les limites réelles d'`allowed-tools`).
  3. **Qualification complète **`AC17`** (`synthetic-agentic`) :** reprise croisée sans historique Claude Code → Copilot CLI → Manuel et sens inverse sur `SIM-12-01`, avec droits réduits et journalisation des versions exactes d'hôtes/modèles.
  4. **Tests d'installation et de retrait propre :** vérification automatisée qu'`--uninstall` supprime uniquement l'adaptateur et laisse le dossier de mandat 100 % valide (`architect-kernel validate`, `exit 0`).
- **Gate `MVP-0C` → `MVP-1` :** portabilité prouvée entre les deux cibles hôtes et validation humaine `L22`/`L27`.

### `MVP-1` — Industrialisation progressive

- **`MVP-1A` (Complétude locale & EDD) :** décomposition des 12 compétences atomiques (`SKL-01`..`SKL-12`), nettoyage des 14 playbooks (`PB-01`..`PB-14`) et gabarits complets (`G02`–`G13`), implémentation des 9 cas locaux restants (`AC02`, `AC06`, `AC07`, `AC11`, `AC12`, `AC14`, `AC19`, `AC21`, `AC22`, soldant `F01`–`F07`), harnais EDD (`E01`–`E14`, `ADV-01..03`, `pass@k`/`pass^k`).
- **`MVP-1B` (Extensions optionnelles sur déclencheur objectif) :**
  - Serveur MCP lecture seule (`AC15`) uniquement si ≥ 2 consommateurs distincts ou sources RO autorisées (+ audit licence MCP) ;
  - Contrôles Bedrock actifs (`AC16`, porte `F10`) uniquement sur charge AWS qualifiée ;
  - Benchmark comparatif **AWS AI-DLC** (Option B) uniquement si défaut reproductible ≥ 2/3 en Option A+ (`23A`) ;
  - Packaging **BMAD** (Option C) uniquement à la demande d'équipes déjà standardisées sur BMAD (+ test de retrait sans perte).
- **`MVP-1C` (Pilote d'entreprise contrôlé) :** profil `enterprise-approved` en dépôt privé interne, contraintes de distribution sur postes d'entreprise (wheelhouse / miroir interne ou réimplémentation binaire statique du CLI Contract v1.0 si Python interdit), contrôles C5 (IAM/Entra ID, ACL Git, DLP), revue BSIF `B-10`/`B-13`/`E-23` (`F09`), acte **`L28`**, et évaluation **Strands / LangGraph / AgentCore (`AC18`)** uniquement si un besoin asynchrone/headless durable est prouvé.

---

## 3. Plan de réversibilité par palier

| Palier | Retour arrière sans perte |
|---|---|
| `Phase 0` | Amender ou fermer la PR #1 ; `docs/design/conception/` reste intact. |
| `MVP-0A` | Conserver uniquement les gabarits/catalogues utiles ; zéro dette logicielle engagée. |
| `MVP-0B` | Les dossiers de mandats sont des fichiers texte standards lisibles sans CLI ; le noyau est remplaçable via le CLI Contract v1.0. |
| `MVP-0C` | `--uninstall` retire proprement Claude Code ou Copilot CLI sans altérer les dossiers de mandats. |
| `MVP-1` | Bascule complète en mode manuel local (`K20`, `L20`) ou confinement (`L25`) avec historique et traces `I10` intacts. |
