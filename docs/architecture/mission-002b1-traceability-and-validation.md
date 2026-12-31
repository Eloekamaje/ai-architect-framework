# Mission 002B-1 · Traçabilité conception, résultats de validation et limites

Ce document trace les livrables de la **Mission 002B-1** (`A2-01` et première partie de `A2-02` — 4 gabarits canoniques et première compétence fonctionnelle `frame-mandate`) vers le dossier de conception figé (`docs/design/conception/`, v0.68) et la baseline architecturale de Mission 001 / 002A.

---

## 1. Traçabilité des livrables vers la conception v0.68 et les ADR

| Livrable Mission 002B-1 | Backlog | Sources conception v0.68 / ADR | Invariants et exigences couverts |
|---|---|---|---|
| [`framework/templates/G01_framing.md`](../../framework/templates/G01_framing.md) | `A2-01` | `docs/design/conception/7E/Gabarits/G01_Cadrage.md`, `docs/design/conception/13/SIM-12-01/R1/G01_Cadrage.txt`, `ADR-002` | Problème métier, segments + erreur critique, patrimoine (`5` statuts), classification & dérivés (`EAP-07`), adéquation IA & ligne de base sans IA (`EAP-02`), risques `7B`, preuves **5D**, autorités `5L`, statut `proposed`, confirmation humaine explicite (`AC09`). |
| [`framework/templates/G08_comparison.csv`](../../framework/templates/G08_comparison.csv) | `A2-01` | `docs/design/conception/7E/Gabarits/G08_Comparaison.md`, `docs/design/conception/13/SIM-12-01/R1/G08_Comparatif.csv`, `06` §4.1 | UTF-8 sans BOM RFC 4180, **12 colonnes primaires en liste blanche `REX`** (zéro colonne `Avis`/`verdict`/`recommendation` — `AC05`), colonnes 5D, zéro valeur/date inventée (`R02`), ligne de base sans IA obligatoire. |
| [`framework/templates/G09_committee_note.md`](../../framework/templates/G09_committee_note.md) | `A2-01` | `docs/design/conception/7E/Gabarits/G09_Comite.md`, `docs/design/conception/13/SIM-12-01/R1/G09_Note_Comite.txt`, `ADR-002` | Décision sollicitée `5L`, comparaison séparant échec et preuve absente/partielle/expirée (`AC04`, `AC20`), objection `REX`, réversibilité, `blind_review_excluded: true` (`AC05`), bloc décision `TR24` rejetant tout « OK » ambigu (`AC09`). |
| [`framework/templates/H01_handover.md`](../../framework/templates/H01_handover.md) | `A2-01` | `docs/design/conception/13/SIM-12-01/R1/G10_Reprise.txt`, `ADR-002` §6 | Résolution définitive de la collision `G10`, pointeur `HEAD.json` / immuabilité `R1`/`R2`, non-héritage des droits à la reprise (`AC17`, `I03`, `I11`), visibilité des lacunes à droits réduits, preuves 5D et expirations (`AC20`). |
| [`framework/skills/frame-mandate/SKILL.md`](../../framework/skills/frame-mandate/SKILL.md) + `references/` + `assets/` | `A2-02` (1/4) | `docs/design/conception/15/Catalogue_Skills_15.csv` (`S01`/`S02` → `SKL-01`/`SKL-02`), `docs/design/conception/03_Playbooks/PB-01.md`, `docs/design/conception/03_Playbooks/PB-08.md`, `ADR-004`, `06` | Format `agentskills.io` strictement portable (< 300 lignes, `123` lignes, zéro champ propriétaire hôte), contrat comportemental en 12 sections, divulgation progressive de profondeur 1, neutralité fournisseur, pack AWS optionnel (`F10`) avec repères vidéo Ch. 19/22 sans transcription. |
| [`evals/behavioral/frame-mandate/scenarios.md`](../../evals/behavioral/frame-mandate/scenarios.md) | `A2-02` / Éval | `08-testing-and-agent-evaluation-strategy.md`, `7A`, `7B`, `5L`, `EAP-01`–`EAP-09` | 8 scénarios synthétiques couvrant gestion de patrimoine, marchés des capitaux, règles déterministes, recherche existante, hybride Kafka/Entra ID, mandat ambigu, contraintes contradictoires et information restreinte. |
| [`evals/behavioral/frame-mandate/simulated-conversation-example-fr.md`](../../evals/behavioral/frame-mandate/simulated-conversation-example-fr.md) | `A2-02` / Éval | `PB-01`, `SIM-12-01` | Exemple réaliste d'atelier en français — **explicitement distingué comme illustration simulée** (non issu d'une exécution réelle d'agent). |
| [`evals/human-protocols/frame-mandate-evaluation-rubric.md`](../../evals/human-protocols/frame-mandate-evaluation-rubric.md) & [`frame-mandate-demo-guide.md`](../../evals/human-protocols/frame-mandate-demo-guide.md) | `A2-02` / Démo | `08`, `profiles/README.md` | Grille humaine 10 dimensions + 6 cartons rouges + guide pas à pas pour évaluation manuelle (`synthetic-manual`) et Claude Code (`synthetic-agentic`). |

---

## 2. Prérequis vérifiés avant démarrage

- **PR #1** (`docs/mission-001-architecture-bootstrap`) fusionnée dans `main` (`2026-12-31T15:23:52Z`).
- **PR #2** (`feat/mission-002a-framework-foundations`) ré-ciblée et fusionnée dans `main` (`2026-12-31T15:23:56Z`).
- **CI sur `main`** (`Static Repository Validation (MVP-0A)`, run `#52990053595` sur `7b6e43e`) : **3/3 jobs verts (`success`)**.
- **Branche créée depuis `origin/main` :** `feat/mission-002b1-mandate-discovery`.

---

## 3. Résultats réels de validation locale

*(Exécutés sur le dépôt mis à jour avec le validateur officiel épinglé `skills-ref` issu de `agentskills/agentskills@83021e2be457a9b6679148719c1f6074f0ad975e`.)*

| Commande | Résultat réel | Détail |
|---|---|---|
| `python3 scripts/ci/validate_repo.py --base-ref main` | **Exit `0`** | `39` Markdown, `180` liens relatifs, `105` références `conception/`, `2` JSON, `20` YAML, `3` CSV, `18` patterns, `36` risques, `24` critères, `28` autorités, `9` principes, `290` liens pattern↔risque, `17` contrôles AWS, `2` profils `R06`/`R06.1`, `conception/` intact, `0` erreur. |
| `skills-ref validate` via `python3 scripts/ci/validate_skills.py --skills-dir framework/skills` | **Exit `0`** | `skills_count: 1`, `frame-mandate` → **`Valid skill: framework/skills/frame-mandate`**, `error_count: 0`. |
| `python3 -m unittest scripts/ci/tests/test_validate_repo.py -v` | **Exit `0`** | **`32 / 32` tests OK** (`21` `R06`/`R06.1` + `11` `R07`). |
| `python3 -m unittest scripts/ci/tests/test_validate_skills.py -v` *(avec `skills-ref` officiel épinglé sur `PATH`)* | **Exit `0`** | **`7 / 7` tests OK** (`R05`, contre le binaire officiel `skills-ref`). |
| `gitleaks detect --source . --config .gitleaks.toml --no-git` | **Exit `0`** | `no leaks found`. |
| `git diff main -- docs/design/conception/` | **Vide** | Archive de conception v0.68 intégralement préservée. |

---

## 4. Limites résiduelles et périmètre strictement respecté

1. **Palier `MVP-0A` (Couche C1 uniquement) :** `frame-mandate` est une compétence méthodologique portable. Aucun noyau déterministe (`src/architect_kernel/`, Couche C2), aucun adaptateur persistant (`adapters/`, `MVP-0C`), aucune intégration d'entreprise ni provisionnement d'infrastructure n'est implémenté dans cette PR.
2. **Illustration simulée vs essai live :** [`simulated-conversation-example-fr.md`](../../evals/behavioral/frame-mandate/simulated-conversation-example-fr.md) est une illustration pédagogique rédigée à la main. L'évaluation qualitative en conditions réelles avec Claude Code (sous profil `synthetic-agentic`) reste à conduire par le product owner à l'aide du guide [`frame-mandate-demo-guide.md`](../../evals/human-protocols/frame-mandate-demo-guide.md) et de la grille [`frame-mandate-evaluation-rubric.md`](../../evals/human-protocols/frame-mandate-evaluation-rubric.md).
3. **Autres compétences différées :** `compare-options`, `challenge-and-recommend` et `handover-and-resume` ne sont volontairement pas implémentées ici et attendent la revue architecturale et produit de `frame-mandate`.
4. **Isolation runtime :** comme établi en `R06`/`R06.1`, les validations statiques de CI ne bloquent pas physiquement le réseau, le Web ou le disque lors d'une exécution d'assistant ; l'application effective relève des Couches C3 (permissions d'outils hôte) et C4 (OS / pare-feu local).
