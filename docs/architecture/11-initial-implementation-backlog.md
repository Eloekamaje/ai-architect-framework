# 11 · Backlog initial d'implémentation

Ce backlog découpe l'**Incrément 1 (Phase 1 / MVP-0)** en **5 épics et 20 tâches techniques atomiques**, suivis d'une amorce structurée pour l'**Incrément 2 (Phase 2)**. Chaque item est tracé explicitement vers les artefacts de la conception `v0.68`, les contrats `I01`–`I12`, les transitions `TR01`–`TR26`, les compétences `SKL-01`–`SKL-12` et les critères d'acceptation `AC01`–`AC22`.

> **Règle d'exécution :** aucune tâche ci-dessous ne doit être implémentée avant la validation humaine (`L22`, `L27`) des ADR et de la PR Mission 001. Lors de l'implémentation, chaque tâche suit strictement la boucle **TDD (test rouge → implémentation minimale → test vert → revue)**.

---

## 1. Incrément 1 (Phase 1 · MVP-0) — Backlog priorisé

### Épic E1 · Fondation du dépôt, schémas canoniques et manifeste

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **B1-01** | Promouvoir `AGENTS.md`, initialiser `pyproject.toml` (Python 3.12+, `PyYAML`, `jsonschema`) et la pipeline CI locale/GitHub (`ruff`, `mypy --strict`, `pytest`, `skills-ref`). | `21C`, `21/Mandat_Devin_21.md`, `ADR-007` | `/AGENTS.md`, `pyproject.toml`, `.github/workflows/ci.yml` | CI passe à vert sur un squelette minimal avec empreintes de dépendances épinglées (> 7 j). | Gate Phase 0 (`L22`) |
| **B1-02** | Créer `framework/manifest.json` et la politique SemVer (méthode, schémas, noyau, adaptateurs). | `14G`, `16E`, `INC-08`, `ADR-003` | `framework/manifest.json` + test de contrat | Le manifeste déclare les plages compatibles et échoue proprement sur version incompatible. | `B1-01` |
| **B1-03** | Rédiger les 5 JSON Schemas Draft 2020-12 (`mandate`, `revision`, `evidence`, `decision`, `profile`). | `16B`, `14D`, `23B`, `INC-03`, `INC-14`, `ADR-002` | `framework/schemas/*.schema.json` + tests positifs/négatifs | Rejette tout horodatage sans fuseau, tout intervalle mal formé, toute énumération hors des 5 statuts de profil et toute pièce sans statut explicite. | `B1-02` |
| **B1-04** | Créer le profil synthétique `synthetic-lab-v1` et les deux dossiers synthétiques canoniques (`sim-12-01-wealth`, `mc-01-capital-markets`) + séparation `evals/fixtures/blind/` vs `evals/oracles/`. | `13`, `16E`, `17`, `19E`, `20A`, `INC-13` | `profiles/examples/synthetic-lab-v1/`, `workspaces/examples/*`, `evals/fixtures/blind/`, `evals/oracles/` | Tous les fichiers passent la validation JSON Schema ; `fixtures/blind/` ne contient aucun corrigé ni `G09` de `R1`. | `B1-03` |

### Épic E2 · Noyau déterministe mince (`src/architect_kernel/`)

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **B1-05** | Implémenter `architect-kernel validate` (validation schématique complète, intégrité SHA-256 des révisions immuables, vérification de compatibilité `manifest.json`). | `16B`, `I01`, `ADR-001`, `ADR-002` | `src/architect_kernel/workspace/validator.py` + `tests/contract/` | Détecte toute altération d'une révision publiée `R1`, toute clé manquante ou tout fichier CSV mal encodé. | `B1-03`, `B1-04` |
| **B1-06** | Implémenter `architect-kernel evaluate` (recalcul exact `Decimal` de `G08` par segment, critères éliminatoires, surcoût marginal par succès net, détection dénominateur nul, règle `MC-01`). | `7D`, `12`, `13`, `19E`, `20A`, `AC13`, `E07`, `E08`, `M7D-22` | `src/architect_kernel/rules/evaluator.py` + `tests/unit/` + `tests/acceptance/test_ac13.py` | Reproduit exactement `B: 191/200, 36/40, 12,31 CAD` (R1) puis `35/40 = 87,5 % < 90 %, 226/240 = 94,17 %, 13,33 CAD` (EX-17 → report proposé), élimine `C` (`232/240`, erreur critique), calcule `MC-01` (`+2 % → -1 %`, `-3` pts). | `B1-05` |
| **B1-07** | Implémenter `architect-kernel check-access` (évaluation des droits, destination autorisée vs profil, révocation et validité temporelle `[start, end)`). | `I03`, `I04`, `I08`, `TR12`, `AC03`, `AC04`, `AC08`, `AC20`, `F04` | `src/architect_kernel/rules/access.py` + `tests/acceptance/test_ac03_ac04_ac08_ac20.py` | Bloque destination inconnue sans fuite (`AC03`) ; bloque pièce révoquée malgré accord tardif (`AC08`) ; valide `EX-17` à `10:00-05:00` et rejette à `12:00:00-05:00` exact et `13:00-05:00` (`AC20`) ; borne une couverture incomplète (`AC04`). | `B1-05` |
| **B1-08** | Implémenter `architect-kernel propose-revision` (`TR26` atomique par Compare-And-Swap + isolement des propositions concurrentes dans `proposals/`). | `I01`, `TR25`, `TR26`, `AC01`, `F01`, `ADR-002` | `src/architect_kernel/workspace/revisions.py` + `tests/integration/test_tr26_concurrency.py` | Deux propositions simultanées depuis `R1` → une seule `R2` publiée, `R1` intacte, seconde proposition isolée sans écrasement (`AC01`). | `B1-05`, `B1-07` |
| **B1-09** | Implémenter la validation des actes de décision (`TR24`, rejet d'accord ambigu « OK », séparation `proposed` vs `accepted/rejected/deferred`) et la journalisation minimale `I10` (`audit.jsonl`). | `I09`, `I10`, `TR24`, `AC09`, `AC10`, `L22` | `src/architect_kernel/rules/decisions.py` + `audit/logger.py` + `tests/acceptance/test_ac09_ac10.py` | Rejette tout « OK » générique couvrant deux actes (`AC09`) ; suspend l'opération si `audit.jsonl` est indisponible sans créer de log en clair (`AC10`) ; enregistre `occurred_at` et `received_at`. | `B1-05` |
| **B1-10** | Implémenter `architect-kernel prepare-blind-pack` et `check-neutrality` (génération de paquet neutre isolé pour `REX` + blocage de préférence dans titres/métadonnées). | `I05`, `AC05`, `E09`, `L03`, `ADR-004` | `src/architect_kernel/rules/neutrality.py` + `tests/acceptance/test_ac05.py` | Exclut `G09` et avis initiaux, détecte/bloque un titre biaisé, génère `blind_manifest.yaml` avec empreintes SHA-256. | `B1-05` |
| **B1-11** | Implémenter `architect-kernel handover` (génération et vérification de conformité de `handover/H01_handover.md` et des 5 statuts de pièces). | `I11`, `23B`, `K05`, `INC-06`, `ADR-002` | `src/architect_kernel/workspace/handover.py` + `tests/unit/test_handover.py` | Vérifie la présence des 7 blocs obligatoires de `H01`, l'absence de fuite d'existence non autorisée et la mention explicite de non-transitivité des droits. | `B1-05`, `B1-07` |

### Épic E3 · Méthode portable : gabarits et 4 compétences Agent Skills

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **B1-12** | Produire les 4 gabarits canoniques vierges (`G01_framing.md`, `G08_comparison.csv`, `G09_committee_note.md`, `H01_handover.md`). | `7E`, `23B`, `INC-06` | `framework/templates/{G01,G08,G09,H01}*` | Chaque gabarit possède son frontmatter/schéma validé et distingue explicitement faits, hypothèses, statut `proposed` et autorité humaine. | `B1-03` |
| **B1-13** | Rédiger la compétence portable `frame-mandate` (`SKILL.md` + `references/` extraits de `PB-01`/`PB-08`). | `15` (`SKL-01`, `SKL-02`), `T01`, `T12`, `22B`, `23B` | `framework/skills/frame-mandate/` | Passe `skills-ref validate`, < 300 lignes, zéro champ propriétaire d'hôte, appelle `architect-kernel validate` et `check-access`. | `B1-05`, `B1-12` |
| **B1-14** | Rédiger la compétence portable `compare-options` (`SKILL.md` + `references/` extraits de `PB-03`/`PB-06`). | `15` (`SKL-05`, `SKL-07`, `SKL-08`), `T07`, `T09`, `T14` | `framework/skills/compare-options/` | Passe `skills-ref validate`, exige une référence sans IA et impose la vérification déterministe via `architect-kernel evaluate`. | `B1-06`, `B1-12` |
| **B1-15** | Rédiger la compétence portable `challenge-and-recommend` (`SKILL.md` + `references/` extraits de `PB-07`/`PB-14`, protocole `REX`). | `15` (`SKL-09`, `SKL-11`), `T13`, `T15`, `AC05`, `AC09` | `framework/skills/challenge-and-recommend/` | Passe `skills-ref validate`, impose `prepare-blind-pack` / `check-neutrality`, interdit toute écriture directe de décision signée. | `B1-09`, `B1-10`, `B1-12` |
| **B1-16** | Rédiger la compétence portable `handover-and-resume` (`SKILL.md` + `references/` extraits de `PB-09`/`PB-11`/`PB-12`/`PB-14`). | `15` (`SKL-03`, `SKL-10`, `SKL-12`), `T08`, `T11`, `T16`, `T17`, `INC-07` | `framework/skills/handover-and-resume/` | Passe `skills-ref validate`, priorise `PB-11`/`L25` sur incident, utilise `propose-revision` (`TR26`) et `handover` (`H01`). | `B1-08`, `B1-11`, `B1-12` |

### Épic E4 · Adaptateurs hôtes minces (Claude Code & GitHub Copilot CLI)

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **B1-17** | Construire l'adaptateur `adapters/claude-code/` (`install.sh` + `--uninstall`, `settings.recommended.json`, `README.md`, `LIMITATIONS.md`). | `14F`, `22B`, `ADR-004` | `adapters/claude-code/*` + test d'intégration retrait | Installe sans dupliquer la logique métier ; `--uninstall` laisse les dossiers de mandats 100 % valides ; documente les permissions réelles mesurées. | `B1-13`–`B1-16` |
| **B1-18** | Construire l'adaptateur `adapters/copilot-cli/` (`install.sh` + `--uninstall`, profil restrictif, `README.md`, `LIMITATIONS.md`). | `14F`, `22B`, `ADR-004` | `adapters/copilot-cli/*` + test d'intégration retrait | Expose sous `.agents/skills/` (ou `.github/skills/`) ; documente l'avertissement `allowed-tools` ; `--uninstall` sans perte du dossier. | `B1-13`–`B1-16` |

### Épic E5 · Qualification de bout en bout de l'Incrément 1

| ID | Tâche | Traçabilité v0.68 | Livrable attendu | Critère d'acceptation vérifiable | Dépendances |
|---|---|---|---|---|---|
| **B1-19** | Exécuter et automatiser les parcours E2E de bout en bout (`SIM-12-01` R1 + 10 h + 12 h/13 h + conflit `TR26`, et `MC-01`) en mode manuel + Claude Code + Copilot CLI (reprise croisée `AC17`). | `16F` (9 cas cœur + `AC17`), `20A`, `20C`, `23E` | `tests/acceptance/test_e2e_mvp0.py` + rapport de portabilité croisée | 9/9 cas cœur verts en CI ; reprise croisée Claude Code ↔ Copilot CLI sans historique de conversation vérifiée et documentée. | `B1-17`, `B1-18` |
| **B1-20** | Préparer et conduire **`Essai 0`** (protocole humain à l'aveugle 45 min, 2 architectes) et intégrer les ajustements mineurs aux gabarits/skills avant le jalon de revue Phase 1. | `23E`, `23/Essai_Reprise_23.csv`, `K05` | `evals/human-protocols/essai-0.md` + résultats consignés | 5/5 éléments critiques retrouvés sans historique ; zéro acte inventé ; zéro perte de réserve ; validation humaine `L22`/`L27` pour ouvrir Phase 2. | `B1-19` |

---

## 2. Amorce du backlog — Incrément 2 (Phase 2 · Aperçu ordonné)

À n'ouvrir qu'après validation formelle du jalon Phase 1 :

| ID | Épic / Lot Phase 2 | Traçabilité v0.68 | Cas `16F` / `15` soldés |
|---|---|---|---|
| **B2-01** | Machine à états des lots, tentatives et grand livre de capacité (`I02`, `I07`, `TR07`–`TR22`, idempotence, restitution partielle, annulation avant départ). | `10B`, `16C`, `16D`, `F02`, `F07` | `AC02`, `AC07`, `AC14`, `AC19`, `AC21` |
| **B2-02** | Sélection qualifiée de profil de modèle (`I06`, zéro repli implicite) et cycle de vie des leçons partagées (`I12`, retrait de visa de partage). | `16D`, `F05` | `AC06`, `AC12` |
| **B2-03** | Relève à droits réduits (`I11`, `L05`) et gestion complète de retrait tardif / dérivé introuvable (`I08`, `PB-11`/`L25`/`L26`). | `16D`, `F06` | `AC11`, `AC22` |
| **B2-04** | Décomposition des 12 compétences atomiques (`SKL-01`..`SKL-12`, ajout `trace-system-flows` et `scope-investigation`) et extraction propre des 14 playbooks (`PB-01`..`PB-14`) + gabarits `G02`–`G07`, `G10`–`G13`. | `15`, `03_Playbooks`, `7E` | Couverture complète `T01`–`T17`, `F03` |
| **B2-05** | Harnais d'évaluation comportementale EDD (`evals/behavioral/`) : `E01`–`E14` + `ADV-01..03` (injection de prompt, pression sociale, fausses alertes) avec calcul `pass@k` / `pass^k`. | `15/Evaluation_Agents_15.csv`, `21D`, `7D` | `E01`–`E14`, `M7D-01`–`M7D-24` |
