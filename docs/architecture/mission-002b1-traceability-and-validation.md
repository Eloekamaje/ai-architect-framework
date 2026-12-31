# Mission 002B-1 · Traçabilité conception, résultats de validation et limites

Ce document trace les livrables de la **Mission 002B-1** (`A2-01` et première partie de `A2-02` — 4 gabarits canoniques et première compétence fonctionnelle `frame-mandate`) vers le dossier de conception figé (`docs/design/conception/`, v0.68), la baseline architecturale de Mission 001 / 002A et la remédiation des constats de revue architecturale (**[`mission-002b1-review-resolution-matrix.md`](./mission-002b1-review-resolution-matrix.md)** · `REV-R09`–`REV-R13`, `REV-R12.1`).

---

## 1. Traçabilité des livrables vers la conception v0.68 et les ADR

| Livrable Mission 002B-1 | Backlog | Sources conception v0.68 / ADR | Invariants et exigences couverts |
|---|---|---|---|
| [`framework/templates/G01_framing.md`](../../framework/templates/G01_framing.md) | `A2-01` | `docs/design/conception/7E/Gabarits/G01_Cadrage.md`, `docs/design/conception/13/SIM-12-01/R1/G01_Cadrage.txt`, `ADR-002` | Problème métier, segments + erreur critique, **qualification des capacités d'entreprise en 6 dimensions (`REV-R11`)**, classification & dérivés (`EAP-07`), adéquation IA & ligne de base sans IA (`P01`–`P06` conformes à `index.yaml`, `REV-R09`), risques `RSK-*`, preuves **5D**, autorités `5L`, **0 à 3 questions décisives ouvertes (`REV-R13`)**, statut `proposed` et confirmation humaine explicite (`AC09`). |
| [`framework/templates/G08_comparison.csv`](../../framework/templates/G08_comparison.csv) | `A2-01` | `docs/design/conception/7E/Gabarits/G08_Comparaison.md`, `docs/design/conception/13/SIM-12-01/R1/G08_Comparatif.csv`, `06` §4.1 | UTF-8 sans BOM RFC 4180, **12 colonnes primaires en liste blanche `REX`** (zéro colonne `Avis`/`verdict`/`recommendation` — `AC05`), colonnes 5D, zéro valeur/date inventée (`REV-R02`), ligne de base sans IA obligatoire. |
| [`framework/templates/G09_committee_note.md`](../../framework/templates/G09_committee_note.md) | `A2-01` | `docs/design/conception/7E/Gabarits/G09_Comite.md`, `docs/design/conception/13/SIM-12-01/R1/G09_Note_Comite.txt`, `ADR-002` | Décision sollicitée `5L`, comparaison séparant échec et preuve absente/partielle/expirée (`AC04`, `AC20`, `REV-R02`), objection `REX`, réversibilité, `blind_review_excluded: true` (`AC05`), bloc décision `TR24` rejetant tout « OK » ambigu (`AC09`). |
| [`framework/templates/H01_handover.md`](../../framework/templates/H01_handover.md) | `A2-01` | `docs/design/conception/13/SIM-12-01/R1/G10_Reprise.txt`, `ADR-002` §6 | Résolution définitive de la collision `G10`, pointeur `HEAD.json` / immuabilité `R1`/`R2`, non-héritage des droits à la reprise (`AC17`, `I03`, `I11`), visibilité des lacunes à droits réduits, preuves 5D et expirations (`AC20`). |
| [`framework/skills/frame-mandate/SKILL.md`](../../framework/skills/frame-mandate/SKILL.md) + `references/` + `assets/` | `A2-02` (1/4) | `docs/design/conception/15/Catalogue_Skills_15.csv` (`S01`/`S02` → `SKL-01`/`SKL-02`), `docs/design/conception/03_Playbooks/PB-01.md`, `docs/design/conception/03_Playbooks/PB-08.md`, `ADR-004`, `06` | Format `agentskills.io` strictement portable (< 300 lignes, **`115` lignes**, zéro champ propriétaire hôte), contrat comportemental en 12 sections, divulgation progressive de profondeur 1, neutralité fournisseur, pack AWS optionnel (`F10`) avec repères vidéo Ch. 19/22 sans transcription, qualification 6D (`REV-R11`), complétion adaptative (`REV-R13`). |
| [`evals/behavioral/frame-mandate/scenarios.md`](../../evals/behavioral/frame-mandate/scenarios.md) | `A2-02` / Éval | `08-testing-and-agent-evaluation-strategy.md`, `7A`, `7B`, `5L`, `EAP-01`–`EAP-09` | 8 scénarios synthétiques (`FM-S01`–`FM-S08`) alignés sur `index.yaml` (`REV-R09`), qualification `RSK-`/`REV-` (`REV-R10`), 6D (`REV-R11`) et contre-épreuve mandat complet (`REV-R13`). |
| [`evals/behavioral/frame-mandate/simulated-conversation-example-fr.md`](../../evals/behavioral/frame-mandate/simulated-conversation-example-fr.md) | `A2-02` / Éval | `PB-01`, `SIM-12-01` | Exemple réaliste d'atelier en français — **explicitement distingué comme illustration simulée** et exclu du contexte d'évaluation agent (`REV-R12`). |
| [`evals/human-protocols/frame-mandate-evaluation-rubric.md`](../../evals/human-protocols/frame-mandate-evaluation-rubric.md), [`frame-mandate-demo-guide.md`](../../evals/human-protocols/frame-mandate-demo-guide.md) & [`run-isolated-frame-mandate-eval.sh`](../../evals/human-protocols/run-isolated-frame-mandate-eval.sh) | `A2-02` / Démo | `08`, `ADR-006`, `profiles/README.md` | Grille humaine 10 dimensions + 6 cartons rouges + source unique testable fail-closed (`mktemp -d`, liste blanche, rejet `evals/`/`docs/`/`.git/`/symlinks, `cd` + vérification `pwd -P`, refus `--add-dir`, nettoyage sécurisé lié au jeton de session, séparation honnête C1/C3/C4 — `REV-R12`, `REV-R12.1`). |
| [`mission-002b1-review-resolution-matrix.md`](./mission-002b1-review-resolution-matrix.md) | Revue PR #3 | Revue architecturale PR #3 (`30b833c`, `9c3985a`) | Matrice détaillée de résolution des constats `REV-R09`–`REV-R13` et `REV-R12.1`, couverture de tests et limites résiduelles. |

---

## 2. Prérequis vérifiés avant démarrage

- **PR #1** (`docs/mission-001-architecture-bootstrap`) fusionnée dans `main` (`2026-12-31T15:23:52Z`).
- **PR #2** (`feat/mission-002a-framework-foundations`) ré-ciblée et fusionnée dans `main` (`2026-12-31T15:23:56Z`).
- **Branche de travail :** `feat/mission-002b1-mandate-discovery` (commits revus : `30b833c`, `9c3985a`).

---

## 3. Résultats réels de validation locale (après remédiation `REV-R09`–`REV-R13` et `REV-R12.1`)

*(Exécutés après application complète de `REV-R09`–`REV-R13` et `REV-R12.1`, avec le validateur officiel épinglé `skills-ref` issu de `agentskills/agentskills@83021e2be457a9b6679148719c1f6074f0ad975e`.)*

| Commande | Résultat réel | Détail observé |
|---|---|---|
| `python3 scripts/ci/validate_repo.py --base-ref main` | **Exit `0`** | `40` Markdown, `233` liens relatifs, `105` références `conception/`, `2` JSON, `20` YAML, `3` CSV, `290` liens pattern↔risque, `2` profils `REV-R06`/`REV-R06.1`, contrôles `REV-R09`–`REV-R13`/`REV-R12.1` (`20` fichiers, `177` réf. patterns, `22` libellés canoniques, `213` réf. `RSK-`/`REV-`, `12` dimensions `REV-R11`, `6` contrôles `REV-R12`/`REV-R12.1`, `4` contrôles `REV-R13`), `conception/` intact, `0` erreur. |
| `PATH="$PATH:/tmp/skills-ref-venv/bin" python3 scripts/ci/validate_skills.py --skills-dir framework/skills` | **Exit `0`** | `skills_count: 1`, `frame-mandate` → **`Valid skill: framework/skills/frame-mandate`**, `error_count: 0`. |
| `python3 -m unittest scripts/ci/tests/test_validate_repo.py -v` | **Exit `0`** | **`45 / 45` tests OK** (`11` `REV-R07` + `21` `REV-R06`/`REV-R06.1` + `13` `REV-R09`–`REV-R13`/`REV-R12.1`). |
| `python3 -m unittest scripts/ci/tests/test_isolated_eval_runner.py -v` | **Exit `0`** | **`12 / 12` tests shell réels OK** (`REV-R12.1` : nominal, gabarit manquant/copie échouée, profil manquant, `evals/`, `docs/`, `.git/`, échec `cd`, liens symboliques, `mktemp`/`mkdir`/`chmod`/`--add-dir`, nettoyage sécurisé ; faux exécutable `claude`). |
| `PATH="$PATH:/tmp/skills-ref-venv/bin" python3 -m unittest scripts/ci/tests/test_validate_skills.py -v` | **Exit `0`** | **`7 / 7` tests OK** (`REV-R05`, **`64 / 64` tests de régression au total** via `unittest discover -s scripts/ci/tests -v`). |
| `gitleaks detect --source . --config .gitleaks.toml --no-git` | **Exit `0`** | `no leaks found`. |
| `git diff main -- docs/design/conception/` | **Vide** | Archive de conception v0.68 intégralement préservée. |

---

## 4. Limites résiduelles et périmètre strictement respecté

1. **Palier `MVP-0A` (Couche C1 uniquement) :** `frame-mandate` est une compétence méthodologique portable. Aucun noyau déterministe (`src/architect_kernel/`, Couche C2), aucun adaptateur persistant (`adapters/`, `MVP-0C`), aucune intégration d'entreprise ni provisionnement d'infrastructure n'est implémenté dans cette PR.
2. **Illustration simulée vs essai réel :** [`simulated-conversation-example-fr.md`](../../evals/behavioral/frame-mandate/simulated-conversation-example-fr.md) est une illustration pédagogique rédigée à la main. Aucune évaluation agentique réelle (`live_agentic_run` avec Claude Code sous profil `synthetic-agentic`, en répertoire isolé `REV-R12`) n'est revendiquée ici ; elle reste à conduire par le product owner.
3. **Autres compétences différées :** `compare-options`, `challenge-and-recommend` et `handover-and-resume` ne sont pas implémentées ici et attendent la revue architecturale et l'évaluation produit de `frame-mandate`.
4. **Isolation runtime et portée réelle de `chmod` (`REV-R12.1`) :** `run-isolated-frame-mandate-eval.sh` applique un comportement fail-closed sur la préparation, la vérification, le changement de répertoire et le nettoyage, mais sur un poste utilisateur local partagé `chmod -R a-w` ne garantit pas à lui seul que `mandate/` soit le seul emplacement inscriptible (Couche C4) ; une étanchéité complète lecture/écriture requiert un conteneur ou un compte OS dédié avec montages `:ro` et sans montage du dépôt principal.
