---
template_id: "H01"
template_version: "1.0.0"
method_version: "0.2.0-alpha.2"
mandate_id: "<MANDATE-ID>"
source_revision_id: "R1"
source_state_version: 1
head_manifest_sha256: "<to-be-recorded-from-HEAD.json-or-unsealed-in-mvp0a>"
status: "proposed"
handover_acceptance_status: "pending"
profile_id: "<synthetic-manual|synthetic-agentic|enterprise-approved>"
information_classification: "<unknown|synthetic_public|synthetic_internal_exercise|...>"
handover_authority_5l: "L22"
created_at_iso8601_tz: "<YYYY-MM-DDTHH:MM:SS±HH:MM>"
outgoing_architect: "<outgoing-role-or-synthetic-id>"
incoming_architect: "<incoming-role-or-synthetic-id-to-be-verified>"
g10_collision_resolution_note: "H01 normalise le contrat de relève (ADR-002); G10 reste exclusivement réservé à la feuille de route (7E/Gabarits/G10_Trajectoire.md)."
source_design_ref: "docs/design/conception/13/SIM-12-01/R1/G10_Reprise.txt"
---

# H01 · Contrat de relève formel (Handover & Resume)

> **Statut : `proposed` — Prise en charge soumise à vérification indépendante de l'architecte repreneur.**
> **Règle d'isolation (`AC17`, `I03`, `I11`) :** aucune historique de conversation, aucune session active, aucune délégation implicite, aucun identifiant de connexion, aucun secret ni aucune donnée réelle ne sont transférés par cette relève.

---

## 1. État faisant foi du dossier de mandat (`ADR-002`)

| Élément d'état | Valeur faisant foi | Vérification requise à la reprise |
|---|---|---|
| **Révision courante (`HEAD.json`)** | `<ex. R1>` (`state_version: <n>`) | Vérifier l'intégrité et ne **jamais** écraser rétroactivement une révision publiée. |
| **Empreinte `revision_manifest.json`** | `<SHA-256 en MVP-0B+ / non scellé manuellement en MVP-0A>` | Vérifier l'absence de révision incomplète dans `revisions/.staging/`. |
| **Propositions concurrentes ouvertes (`proposals/`)** | `<aucune ou liste des proposal_id>` | Vérifier tout conflit `TR26` avant nouvelle publication. |
| **Ordre canonique de lecture** | `1. mandate.yaml` → `2. revisions/<R>/G01_framing.md` → `3. evidence.csv` → `4. G08_comparison.csv` → `5. G09_committee_note.md` *(si présent et autorisé)* → `6. decisions.jsonl` | Ne lire que les pièces autorisées pour le repreneur courant. |

---

## 2. Re-vérification obligatoire des droits à la reprise (`AC17`, `I03`, `I08`)

> Le repreneur **n'hérite d'aucun droit** de l'architecte sortant. Avant toute lecture ou conclusion, re-valider :
- [ ] **Identité et rôle du repreneur** vérifiés par l'environnement cible.
- [ ] **Finalité et périmètre de fichiers** conformes au mandat et au profil actif (`synthetic-manual` / `synthetic-agentic` / `enterprise-approved`).
- [ ] **Destination et chemins de traitement** autorisés pour la classe d'information du dossier (`AC03`).
- [ ] **Lacunes de droits rendues visibles :** si le repreneur dispose de droits réduits, toute pièce `denied` ou `revoked` est masquée (`redact_existence_for_unauthorized`) et toute conclusion dépendante est explicitement marquée **non vérifiable à droits réduits** (`AC17-core`).

---

## 3. Décisions actées vs décisions en attente (`decisions.jsonl` · `5L`)

| ID Décision / Acte `5L` | Objet | Statut (`proposed` / `approved` / `deferred` / `rejected`) | Autorité humaine | Date ISO-8601 TZ & conditions |
|---|---|---|---|---|
| `<DEC-001 / L01>` | `<objet de la décision>` | `proposed` | `<rôle>` | `<horodatage ou pending>` |

---

## 4. État des preuves clés (Modèle à 5 dimensions · `ADR-002`)

> Signaler en priorité toute preuve à couverture partielle (`AC04`), à validité temporelle bornée (`AC20`) ou dont les droits peuvent être révoqués (`AC08`).

| `evidence_ref` | Pièce / Usage | `availability` | `completeness` (`covered` / `uncovered`) | `temporal_validity` & `[start, end)` ISO-8601 TZ | `authorization` | `provenance` | Alerte reprise |
|---|---|---|---|---|---|---|---|
| `EV-001` | `<description>` | `absent` | `unknown` (`—` / `—`) | `unknown` (`—`) | `unverified` | `synthetic_exercise` | `<ex. expire à 12:00-05:00 — re-vérifier avant usage>` |

---

## 5. Points ouverts, réserves actives et prochain geste précis

- **Points ouverts prioritaires :**
  1. `<point ouvert 1 + responsable>`
  2. `<point ouvert 2 + responsable>`
- **Réserves actives à ne jamais perdre en reprise :** `<ex. réserve F10, données synthétiques, absence de jeu apparié, biais à écarter>`
- **Contradictions non arbitrées :** `<aucune ou références exactes des deux sources>`
- **Travaux délégués ou lots en cours :** `<aucun travail à relancer sans réconciliation / ou état exact>`
- **Prochain geste recommandé pour le repreneur :** `<action concrète immédiate, sans inventer de nouvelle révision tant que les droits et preuves ne sont pas vérifiés>`

---

## 6. Conditions d'arrêt et confirmation de prise en charge humaine

- **Conditions d'arrêt immédiat à la reprise :** destination non autorisée (`AC03`), pièce critique expirée (`AC20`), retrait de droit (`AC08`), conflit de révision `TR26` (`AC01`), ou incident de sécurité actif (`L15`/`L25`).
- **Confirmation de prise en charge (architecte repreneur) :**
  - **Statut :** `pending` *(valeurs explicites : `accepted_full_access` | `accepted_reduced_access_with_gaps` | `blocked_missing_authority_or_evidence`)*
  - **Repreneur, hôte/mode de reprise, date ISO-8601 TZ :** `<à renseigner par l'architecte repreneur>`
