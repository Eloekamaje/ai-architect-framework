# Mandat synthétique de référence — `sim-12-01-wealth` (`A3-01`)

> **Données 100 % synthétiques uniquement.** Ce dossier transpose le cas pédagogique `SIM-12-01` (`docs/design/conception/13/SIM-12-01/R1/`) aux gabarits canoniques `MVP-0A` (`G01`, `G08` neutre sans `Avis`, `evidence.csv` 5D, `G09` en `proposed`/`pending`, `H01`).
> **Séparation physique `AC05` (`A3-01`) :** le paquet neutre de contre-revue vit séparément sous [`evals/fixtures/blind/sim-12-01-wealth/`](../../../evals/fixtures/blind/sim-12-01-wealth/) et les corrigés attendus vivent séparément sous [`evals/oracles/sim-12-01-wealth/`](../../../evals/oracles/sim-12-01-wealth/). Ne jamais exposer `evals/` lors d'un essai isolé (`REV-R12.1`).

## Contenu de la révision `R1`
- `mandate.yaml` : métadonnées du mandat synthétique (`profile_id: synthetic-manual`).
- `revisions/R1/G01_framing.md` : cadrage validé pour comparaison (`approved_for_comparison`).
- `revisions/R1/G08_comparison.csv` : comparatif **strictement neutre** (22 colonnes, zéro colonne `Avis`, ligne de base sans IA `A` `non_ai_baseline_flag=true`).
- `revisions/R1/evidence.csv` : registre des preuves à 5 dimensions (`ADR-002`), incluant `EX-17` avec borne d'expiration exacte `[2026-12-20T10:00:00-05:00, 2026-12-20T12:00:00-05:00)` (`AC20`).
- `revisions/R1/G09_committee_note.md` : projet de note de comité (`status: proposed`, `human_decision_status: pending`, `blind_review_excluded: true`).
- `handover/H01_handover.md` : contrat de relève formel canonique (`status: proposed`, `handover_acceptance_status: pending` ; emplacement unique hors `revisions/R1/`).
