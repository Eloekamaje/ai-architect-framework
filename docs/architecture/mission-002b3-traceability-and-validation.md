# Mission 002B-3 — Traçabilité et validation (`challenge-and-recommend`)

**Palier :** `MVP-0A` (Épic `A2-02`, partie 3/4) · **Branche :** `feat/mission-002b3-challenge-and-recommend` · **Statut :** prêt pour revue architecturale humaine (`L22`, `L27`, Sécurité `L15`).

---

## 1. Traçabilité avec la conception v0.68 et les ADR

| Exigence / Source | Implémentation livrée |
|---|---|
| `15/Catalogue_Skills_15.csv` (`SKL-09`, `SKL-11`), `06-agent-and-skill-implementation-strategy.md` | [`framework/skills/challenge-and-recommend/SKILL.md`](../../framework/skills/challenge-and-recommend/SKILL.md) (deux modes strictement séparés : Mode A `REX` aveugle et Mode B `G09` comité) |
| `AC05`, `06-agent-and-skill-implementation-strategy.md` §4, `I05`, `L03` | [`references/rex-blind-protocol-and-counter-examples.md`](../../framework/skills/challenge-and-recommend/references/rex-blind-protocol-and-counter-examples.md), [`assets/rex-counter-review-skeleton.md`](../../framework/skills/challenge-and-recommend/assets/rex-counter-review-skeleton.md) et drapeau fail-closed `--rex-blind` dans [`run-isolated-skill-eval.sh`](../../evals/human-protocols/run-isolated-skill-eval.sh) |
| `7E/Gabarits/G09_Comite.md`, `PB-07`, `PB-13`, `PB-14`, `TR24`, `AC09`, `5L` | [`references/committee-note-g09-and-governance-checklist.md`](../../framework/skills/challenge-and-recommend/references/committee-note-g09-and-governance-checklist.md) (4 arbitrages honnêtes, critère 1 minute `7E`, séparation `L22`/`L28`, rejet du « OK » ambigu) |
| `ADR-002` (preuves 5D), `AC04`, `AC13`, `AC20`, `REV-R02` | Séparation stricte échec / preuve absente / partielle (`covered`/`uncovered`) / expirée (`[start, end)` TZ), zéro interpolation |
| `ADR-003` & `F10` (neutralité fournisseur & AWS optionnel) | `providers/aws/` jamais chargé par défaut ; contrôles Well-Architected / GenAI & Agentic Lens appliqués uniquement si variante AWS |
| `ADR-004` & `REV-R14`–`REV-R18` (portabilité & politiques communes) | Liens relatifs invariants `../../../framework/policies/...` et `../../../../framework/policies/...` vérifiés en projection isolée (`REV-R14.3`), priorité au sélecteur natif de l'hôte |
| `REV-R12.1`, `REV-R19.1`, `REV-R19.2` (isolation & intégrité d'évaluation) | [`scenarios.md`](../../evals/behavioral/challenge-and-recommend/scenarios.md), [`challenge-and-recommend-evaluation-rubric.md`](../../evals/human-protocols/challenge-and-recommend-evaluation-rubric.md), [`challenge-and-recommend-demo-guide.md`](../../evals/human-protocols/challenge-and-recommend-demo-guide.md) — zéro scénario *holdout* généré |

---

## 2. Retour d'expérience intégré (suite au premier essai réel `frame-mandate → compare-options`)

Lors de l'essai réel sur Claude Code mené juste avant cette implémentation (`frame-mandate` → `G01` → validation humaine → `compare-options` → `G08`), le modèle a honnêtement indiqué n'avoir lu que partiellement les documents de politique les plus denses. `challenge-and-recommend` applique donc une **discipline stricte de concision** (~105 lignes pour `SKILL.md`, 2 références ciblées de ~50 lignes chacune, zéro nouvelle politique abstraite) afin de maximiser la lecture intégrale en contexte réel.

---

## 3. Résultats réels des validations et limites résiduelles

Les résultats exacts d'exécution CI (`validate_repo.py`, `validate_skills.py`, `unittest`, `gitleaks`, intégrité `docs/design/conception/`) sont consignés dans la PR #7 après exécution complète.

- **Non vérifié à ce stade :** aucune exécution réelle sur modèle LLM (`live_agentic_run`) n'a encore été conduite sur `challenge-and-recommend` ; le drapeau `--rex-blind` constitue une aide de préparation d'évaluation (`MVP-0A`) et ne remplace pas `architect-kernel prepare-blind-pack` / `check-neutrality` (Couche C2 prévue en `MVP-0B`).
- **Hors périmètre préservé :** `handover-and-resume` (4/4), noyau `MVP-0B`, adaptateurs `MVP-0C`, connecteurs SI, déploiement AWS et modification de `docs/design/conception/`.
