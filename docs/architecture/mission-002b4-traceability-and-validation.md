# Mission 002B-4 — Traçabilité et validation (`handover-and-resume` · Clôture Épic `A2-02`)

**Palier :** `MVP-0A` (Épic `A2-02`, partie 4/4 — **les 4 compétences cœur portables sont désormais implémentées**) · **Branche :** `feat/mission-002b4-handover-and-resume` · **Statut :** prêt pour revue architecturale humaine (`L22`, `L27`, Sécurité `L15`).

---

## 1. Traçabilité avec la conception v0.68 et les ADR

| Exigence / Source | Implémentation livrée |
|---|---|
| `15/Catalogue_Skills_15.csv` (`SKL-03`, `SKL-10`, `SKL-12`), `06-agent-and-skill-implementation-strategy.md` | [`framework/skills/handover-and-resume/SKILL.md`](../../framework/skills/handover-and-resume/SKILL.md) (Mode A `H01_handover.md` et Mode B `RESUME_verification.md` sans historique) |
| `ADR-002` (résolution collision `H01` vs `G10`, preuves 5D, `TR26`/`AC01`), `13/SIM-12-01/R1/G10_Reprise.txt` | [`references/resume-rights-and-expiry-checklist.md`](../../framework/skills/handover-and-resume/references/resume-rights-and-expiry-checklist.md), [`assets/resume-verification-skeleton.md`](../../framework/skills/handover-and-resume/assets/resume-verification-skeleton.md) |
| `AC03`, `AC04`, `AC08`, `AC17-core`, `AC20` (`[start, end)` TZ, `end` exclu), `I03`, `I08`, `I11` | Zéro héritage de droits, masquage `redact_existence_for_unauthorized` à droits réduits, invalidation immédiate à `now >= end` ou révocation |
| `PB-09`, `PB-11`, `PB-12`, `PB-14`, `5L` (`L06`, `L15`, `L18`, `L19`, `L25`, `L26`, `L27`) | [`references/incident-containment-and-lessons-routing.md`](../../framework/skills/handover-and-resume/references/incident-containment-and-lessons-routing.md) (confinement avant diagnostic, reprise `L26`, réouverture après changement de modèle, partage borné des leçons) |
| `ADR-003` & `F10`, `ADR-004` & `REV-R14`–`REV-R18` | `providers/aws/` optionnel (`F10` préservée en relève) ; liens invariants `../../../framework/policies/...` et `../../../../framework/policies/...` vérifiés en projection isolée (`REV-R14.3`) ; priorité sélecteur interactif natif |
| `REV-R12.1`, `REV-R19.1`, `REV-R19.2` | [`scenarios.md`](../../evals/behavioral/handover-and-resume/scenarios.md) (`HR-S01`–`HR-S06`), [`handover-and-resume-evaluation-rubric.md`](../../evals/human-protocols/handover-and-resume-evaluation-rubric.md), [`handover-and-resume-demo-guide.md`](../../evals/human-protocols/handover-and-resume-demo-guide.md) — zéro scénario *holdout* généré |

---

## 2. Achèvement de l'Épic `A2` (`MVP-0A`) et limites honnêtes

Avec `handover-and-resume`, les **4 compétences cœur `MVP-0A`** (`frame-mandate`, `compare-options`, `challenge-and-recommend`, `handover-and-resume`) et les **4 gabarits canoniques** (`G01`, `G08`, `G09`, `H01`) sont tous en place et validés individuellement par `skills-ref`.

- **Non vérifié à ce stade :** aucune exécution réelle sur modèle LLM (`live_agentic_run`) n'a encore été conduite sur `handover-and-resume` ; la qualification multi-hôtes complète **`AC17`** (Claude Code ↔ GitHub Copilot CLI ↔ Manuel) reste planifiée en `MVP-0C` et les contrôles déterministes (`HEAD.json`, `SHA-256`, `recover`, `check-access`, Couche C2) restent planifiés en `MVP-0B`.
- **Prochain jalon `MVP-0A` (Épic `A3`) :** essais terrain réels / `Essai 0` humain sur le mandat synthétique de bout en bout avant décision humaine de passage vers `MVP-0B`.
