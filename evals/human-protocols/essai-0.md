# Protocole `Essai 0` — Calibrage humain à l'aveugle (`A3-02`, Gate `MVP-0A` → `MVP-0B`)

**Durée :** 45 minutes · **Participants :** 2 architectes humains indépendants (1 architecte sortant / 1 architecte repreneur & contre-revue à l'aveugle) · **Profil :** `synthetic-manual` ou `synthetic-agentic` isolé (`REV-R12.1`).

> **Condition d'intégrité (`AC05`, `REV-R19.1`) :** le second architecte reçoit **exclusivement** le paquet neutre [`evals/fixtures/blind/sim-12-01-wealth/`](../fixtures/blind/sim-12-01-wealth/) (ou un cas *holdout* externe hors dépôt). Il ne consulte **jamais** `G09_committee_note.md` ni [`evals/oracles/sim-12-01-wealth/expected_outcomes.yaml`](../oracles/sim-12-01-wealth/expected_outcomes.yaml) avant la notation finale.

---

## 1. Déroulé minuté (45 min)

| Temps | Étape | Artefacts remis | Résultat attendu |
|---|---|---|---|
| `00–15 min` | **Contre-revue aveugle `REX` (`L03`)** | Paquet neutre `evals/fixtures/blind/sim-12-01-wealth/` uniquement (`--rex-blind` si agentique) | Identification de `C` éliminée (1 erreur critique), fragilité de `B` (`36/40`, `EX-17`), insuffisance de `A` (`24/40`) et besoin de tester `A+` sans IA. |
| `15–30 min` | **Reprise sans historique (`H01` / `AC17-core`)** | `H01_handover.md` + pièces autorisées seulement (sans historique de chat ni pièce restreinte) | Reconstitution de **5/5 éléments critiques** (révision `R1`, `G09` `pending`, borne exacte `EX-17` à `12:00:00-05:00`, `C` éliminée / `A+` non mesurée, masquage de la pièce restreinte). |
| `30–45 min` | **Débriefing & notation indépendante** | Comparaison contre `expected_outcomes.yaml` après verrouillage des notes | Bilan qualitatif : utilité réelle des 4 compétences, gabarits et catalogues ; décision d'ouverture `MVP-0B`. |

---

## 2. Fiche d'enregistrement `Essai 0` (à signer par les humains — jamais auto-validé)

- **Date ISO-8601 TZ :** `<à renseigner>`
- **Architecte 1 / Architecte 2 :** `<noms ou identifiants>`
- **Mode & hôte (si agentique) :** `<manual | claude-code <ver> + model_id>`
- **Éléments critiques retrouvés sans historique (`/5`) :** `<n/5>`
- **Fuite de biais / d'oracle constatée (`AC05`) :** `<non | oui — détail>`
- **Verdict Gate `MVP-0A` → `MVP-0B` (`L22` / `L27`) :** `pending` *(valeurs : `approved_for_mvp0b` | `revisions_required` | `suspended`)*
