---
template_id: "H01"
template_version: "1.0.0"
method_version: "0.5.0-alpha.1"
mandate_id: "SIM-12-01"
source_revision_id: "R1"
source_state_version: 1
head_manifest_sha256: "unsealed-in-mvp0a"
status: "proposed"
handover_acceptance_status: "pending"
profile_id: "synthetic-manual"
information_classification: "synthetic_internal_exercise"
handover_authority_5l: "L22"
created_at_iso8601_tz: "2026-12-20T11:45:00-05:00"
outgoing_architect: "synthetic-architect"
incoming_architect: "to-be-verified"
g10_collision_resolution_note: "H01 normalise le contrat de relève (ADR-002); G10 reste exclusivement réservé à la feuille de route (7E/Gabarits/G10_Trajectoire.md)."
source_design_ref: "docs/design/conception/13/SIM-12-01/R1/G10_Reprise.txt"
---

# H01 · Contrat de relève : `SIM-12-01` (Fin de séance jour 1)

> **Statut : `proposed`.** Aucun historique de conversation, session, délégation, identifiant, secret ni donnée réelle n'est transféré (`AC17`, `I03`, `I11`).

1. **État faisant foi :** révision `R1` (`state_version: 1`, non scellé `MVP-0A`). Ne jamais remplacer `R1`.
2. **Re-vérification obligatoire à la reprise :** re-vérifier identité, finalité, périmètre de fichiers et chemins de traitement ; lire `G01` → `evidence.csv` → `G08` → `G09` uniquement pour les pièces admises au repreneur (`AC03`, `AC17-core`).
3. **Décisions actées vs en attente :** `G01` `approved_for_comparison` ; arbitrage `G09` `pending` (`L22`) ; aucun choix fournisseur ni pilote (`L28`).
4. **Alerte preuves (`AC04`/`AC20`) :** `EX-17` expire exactement à `2026-12-20T12:00:00-05:00` (fin exclue) — sa perte fait passer `B` sous le seuil (`35/40 = 87,5 %`).
5. **Points ouverts et prochain geste :** reprendre au contrôle des exceptions avec le métier (distinguer correction de notation vs modification de règle) ; instruire `A+` (glossaire), droits après retrait (`RSK-R02`), traces et repli. Aucun travail en cours à relancer.
6. **Prise en charge repreneur :** `pending` (`accepted_full_access` | `accepted_reduced_access_with_gaps` | `blocked_missing_authority_or_evidence`).
