# Schémas JSON canoniques (`framework/schemas/` · `B1-02`, Draft 2020-12)

Ces **7 schémas JSON Draft 2020-12** formalisent les contrats structurels du noyau déterministe **`architect-kernel`** (`MVP-0B`, [`ADR-002`](../../docs/architecture/adr/ADR-002-versioned-mandate-workspace-as-source-of-truth.md), [`ADR-007`](../../docs/architecture/adr/ADR-007-technology-stack-for-minimal-validation-kernel.md)) :

| Schéma | Artefact validé | Invariants clés |
|---|---|---|
| [`mandate.schema.json`](./mandate.schema.json) | `mandate.yaml` | Identité du mandat, profil actif, révision courante `R*`, autorités `5L`. |
| [`head.schema.json`](./head.schema.json) | `HEAD.json` | Pointeur unique de publication atomique (`state_version`, `manifest_sha256`, `published_at` ISO-8601 TZ, `tx_id`, `audit_intent_id`). |
| [`revision_manifest.schema.json`](./revision_manifest.schema.json) | `revisions/R*/revision_manifest.json` | Instantané scellé (`SHA-256` par fichier + `decisions_snapshot_sha256`). |
| [`evidence.schema.json`](./evidence.schema.json) | Enregistrements de preuve 5D (`evidence.csv` / JSON) | 5 dimensions orthogonales (`availability`, `completeness` avec `covered_scope`/`uncovered_scope` obligatoires si `partial` `AC04`, `temporal_validity` + intervalle ISO-8601 TZ `AC20`, `authorization` + `redact_existence_for_unauthorized` `AC08`, `provenance`). |
| [`decision.schema.json`](./decision.schema.json) | Entrées `decisions.jsonl` | Actes `L01`–`L28`, horodatage ISO-8601 TZ, rejet des validations génériques ambiguës (« OK », « go pilote » — `TR24`/`AC09`). |
| [`profile.schema.json`](./profile.schema.json) | `profile.yaml` | Séparation des profils synthétiques et `enterprise-approved` + politique réseau structurée (`R01`, `R06`). |
| [`cli_response_v1.schema.json`](./cli_response_v1.schema.json) | Enveloppe `stdout` JSON du CLI Contract v1.0 | `contract_version: "1.0"`, codes de sortie `0..5`, `workspace_head`, `data`, `findings[]`. |
