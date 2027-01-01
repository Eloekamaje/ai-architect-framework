# Mission 002B-2 · Traçabilité conception, validation et limites (`compare-options`)

Ce document trace les livrables de la **Mission 002B-2** (`A2-02` partie 2 — deuxième compétence fonctionnelle portable **`compare-options`**) vers le dossier de conception figé (`docs/design/conception/`, v0.68), les ADR ratifiés (`ADR-001`–`ADR-007`), les catalogues neutres (`framework/catalogs/`) et le pack fournisseur AWS strictement optionnel (`providers/aws/`).

---

## 1. Traçabilité des livrables vers la conception v0.68 et les ADR

| Livrable Mission 002B-2 | Backlog | Sources conception v0.68 / ADR | Invariants et exigences couverts |
|---|---|---|---|
| [`framework/skills/compare-options/SKILL.md`](../../framework/skills/compare-options/SKILL.md) | `A2-02` (2/4) | `docs/design/conception/15/Catalogue_Skills_15.csv` (`S05`/`S07`/`S08` → `SKL-05`/`SKL-07`/`SKL-08`), `docs/design/conception/03_Playbooks/PB-03.md`, `docs/design/conception/03_Playbooks/PB-06.md`, `docs/design/conception/7D/Methode_Comparaison_7D.md`, `ADR-004`, `06` | Format `agentskills.io` strictement portable (< 300 lignes, **`113` lignes**, zéro champ propriétaire hôte), consommation de `G01` + préconditions, ligne de base sans IA obligatoire (`P01`–`P06`, `REV-R09`), pas de nombre artificiel d'options, qualification 6D (`REV-R11`), 11 dimensions comparatives, risques/atténuations/preuves/risques résiduels (`RSK-*`, `REV-R10`), non-compensation des contraintes éliminatoires, zéro invention (`REV-R02`), neutralité `G08` (`AC05`, aucune recommandation finale). |
| [`framework/skills/compare-options/references/catalog-routing-and-aws-governance.md`](../../framework/skills/compare-options/references/catalog-routing-and-aws-governance.md) | `A2-02` (2/4) | `7A`, `7B`, `7C`, `7D`, `7F`, `5L`, `ADR-003`, `providers/aws/` | Divulgation progressive de profondeur 1 ; neutralité du noyau ; activation strictement conditionnelle de `providers/aws/` (Well-Architected, GenAI Lens, Agentic AI Lens, Bedrock, `C10-01`–`C10-17`, repères méthodologiques vidéo `DCLIByl1H8I` **sans transcription**, réserve `F10`). |
| [`framework/skills/compare-options/references/option-design-and-comparison-guide.md`](../../framework/skills/compare-options/references/option-design-and-comparison-guide.md) | `A2-02` (2/4) | `docs/design/conception/03_Playbooks/PB-03.md`, `docs/design/conception/03_Playbooks/PB-06.md`, `docs/design/conception/7D/Methode_Comparaison_7D.md` | Construction d'options crédibles couvrant déterministe, APIs, Kafka, recherche lexicale/hybride, ML prédictif, RAG, fine-tuning, workflows, agentique et hébergement local/hybride/cloud ; 6D `REV-R11` ; 11 dimensions ; coûts complets/unitaires sans double compte ni division par zéro ; expérimentations départageantes réfutables. |
| [`framework/skills/compare-options/references/g08-neutrality-and-evidence-checklist.md`](../../framework/skills/compare-options/references/g08-neutrality-and-evidence-checklist.md) | `A2-02` (2/4) | `docs/design/conception/7E/Gabarits/G08_Comparaison.md`, `ADR-002`, `ADR-006`, `06` §4.1 | Contrat exact des 12 colonnes primaires `REX` en liste blanche de `G08_comparison.csv` (zéro colonne `Avis`/`verdict`/`recommendation`), séparation des 4 états probatoires (échec, absence, partiel `AC04`, expiré `AC20`), check-list pré-remise `MVP-0A`. |
| [`framework/skills/compare-options/assets/comparison-dossier-skeleton.md`](../../framework/skills/compare-options/assets/comparison-dossier-skeleton.md) | `A2-02` (2/4) | `7D`, `7E`, `PB-03`, `PB-06` | Gabarit de synthèse comparative technique neutre accompagnant `G08_comparison.csv` (`status: proposed`, remise propre vers `REX` / `challenge-and-recommend` sans désigner de gagnant). |
| [`evals/behavioral/compare-options/scenarios.md`](../../evals/behavioral/compare-options/scenarios.md) | `A2-02` / Éval | `08-testing-and-agent-evaluation-strategy.md`, `7A`, `7B`, `7D`, `5L` | **8 scénarios synthétiques** (`CO-S01`–`CO-S08`) + **scénario de continuité `CO-CONT-01`** (`frame-mandate → compare-options`). |
| [`evals/behavioral/compare-options/simulated-conversation-example-fr.md`](../../evals/behavioral/compare-options/simulated-conversation-example-fr.md) | `A2-02` / Éval | `PB-03`, `PB-06`, `CO-S01` | Illustration pédagogique en français — **explicitement distinguée comme simulée** et exclue du contexte agent (`REV-R12`). |
| [`evals/human-protocols/compare-options-evaluation-rubric.md`](../../evals/human-protocols/compare-options-evaluation-rubric.md) & [`compare-options-demo-guide.md`](../../evals/human-protocols/compare-options-demo-guide.md) | `A2-02` / Démo | `08`, `ADR-006`, `REV-R12.1` | Grille humaine 10 dimensions + 7 cartons rouges + guide isolé (Mode A manuel, Mode B agentique, Mode C continuité `frame-mandate → compare-options`) réutilisant la source unique [`run-isolated-skill-eval.sh`](../../evals/human-protocols/run-isolated-skill-eval.sh). |
| [`evals/human-protocols/run-isolated-skill-eval.sh`](../../evals/human-protocols/run-isolated-skill-eval.sh) & [`run-isolated-frame-mandate-eval.sh`](../../evals/human-protocols/run-isolated-frame-mandate-eval.sh) | `REV-R12.1` / Réutilisation | `ADR-006`, `REV-R12.1` | Généralisation sans duplication du lanceur fail-closed pour `frame-mandate`, `compare-options` et continuité multi-compétences, avec enveloppe rétrocompatible pour `frame-mandate`. |

---

## 2. Prérequis vérifiés avant démarrage

- **PR #3** (`feat/mission-002b1-mandate-discovery`, commit `007c959`, 6/6 contrôles CI verts) fusionnée dans `main` (`961b3a2`).
- **Branche créée depuis `origin/main` :** `feat/mission-002b2-compare-options`.

---

## 3. Résultats réels de validation locale

*(Exécutés sur `feat/mission-002b2-compare-options` avec le validateur officiel épinglé `skills-ref` issu de `agentskills/agentskills@83021e2be457a9b6679148719c1f6074f0ad975e`.)*

| Commande | Résultat réel | Détail observé |
|---|---|---|
| `bash -n evals/human-protocols/run-isolated-skill-eval.sh && bash -n evals/human-protocols/run-isolated-frame-mandate-eval.sh` | **Exit `0`** | Syntaxe Bash valide pour le lanceur partagé et l'enveloppe rétrocompatible. |
| `python3 scripts/ci/validate_repo.py --base-ref main` | **Exit `0`** | `46` Markdown, `252` liens relatifs, `113` références `conception/`, `2` JSON, `20` YAML, `3` CSV, `290` liens pattern↔risque, `2` profils `REV-R06`/`REV-R06.1`, contrôles `REV-R09`–`REV-R13`/`REV-R12.1` (`29` fichiers, `429` réf. patterns, `54` libellés canoniques, `373` réf. `RSK-`/`REV-`, `12` dimensions `REV-R11`, `13` contrôles `REV-R12`/`REV-R12.1`, `4` contrôles `REV-R13`), contrôle structurel `G08` (`AC05`), `conception/` intact, `0` erreur. |
| `PATH="$PATH:/tmp/skills-ref-venv/bin" python3 scripts/ci/validate_skills.py --skills-dir framework/skills` | **Exit `0`** | `skills_count: 2` : `Valid skill: framework/skills/compare-options` et `Valid skill: framework/skills/frame-mandate`, `error_count: 0`. |
| `PATH="$PATH:/tmp/skills-ref-venv/bin" python3 -m unittest discover -s scripts/ci/tests -v` | **Exit `0`** | **`75 / 75` tests OK** (`47` `test_validate_repo.py` + `21` `test_isolated_eval_runner.py` incluant `compare-options` & continuité `frame-mandate → compare-options` + `7` `test_validate_skills.py`). |
| Exécution bout-en-bout `run-isolated-skill-eval.sh run` (`compare-options` et continuité `frame-mandate` + `compare-options`) avec faux exécutable `claude` | **Exit `0`** | Exécutés dans `/tmp/.../eval-compare-options-agentic-*` et `/tmp/.../eval-continuity-agentic-*` avec nettoyage automatique (`REAL_REPO_COMPARE_AND_CONTINUITY_OK`). |
| `gitleaks detect --source . --config .gitleaks.toml --no-git` | **Exit `0`** | `no leaks found`. |
| `git diff main -- docs/design/conception/` | **Vide** | Archive de conception v0.68 intégralement préservée. |

---

## 4. Limites résiduelles observées et périmètre strictement respecté

1. **Palier `MVP-0A` (Couche C1 uniquement) :** `compare-options` est une compétence méthodologique portable. Aucun noyau déterministe (`src/architect_kernel/`, Couche C2 — calculs `Decimal` `G08`, projection automatique `prepare-blind-pack`, `check-neutrality`, transactions `HEAD.json`), aucun adaptateur permanent (`adapters/`, `MVP-0C`), aucune intégration SI et aucun déploiement AWS ne sont implémentés.
2. **Illustration simulée vs exécution réelle :** [`simulated-conversation-example-fr.md`](../../evals/behavioral/compare-options/simulated-conversation-example-fr.md) est une illustration pédagogique rédigée à la main. Aucune séance interactive réelle (`live_agentic_run` sous Claude Code ou Copilot CLI) n'a été exécutée ; les essais qualitatifs humains et agentiques restent à conduire via [`compare-options-demo-guide.md`](../../evals/human-protocols/compare-options-demo-guide.md).
3. **Compétences ultérieures différées :** `challenge-and-recommend` (`G09`, contre-revue `REX`) et `handover-and-resume` (`H01`) demeurent volontairement hors périmètre de cette PR.
4. **Confinement OS local (`ADR-006`, `REV-R12.1`) :** `run-isolated-skill-eval.sh` impose une préparation, une vérification et un lancement fail-closed ainsi qu'un nettoyage sécurisé lié au jeton de session, mais sur un poste développeur local partagé `chmod -R a-w` ne garantit pas seul un isolement OS complet lecture/écriture (un conteneur ou compte OS dédié sans montage du dépôt principal reste requis pour une étanchéité absolue).
5. **Archive de conception v0.68 :** `docs/design/conception/` demeure strictement intact.
