---
template_id: "G09"
template_version: "1.0.0"
method_version: "0.5.0-alpha.1"
mandate_id: "SIM-12-01"
revision_id: "R1"
parent_revision: null
status: "proposed"
human_decision_status: "pending"
blind_review_excluded: true
profile_id: "synthetic-manual"
information_classification: "synthetic_internal_exercise"
decision_authority_5l: "L22"
created_at_iso8601_tz: "2026-12-20T11:30:00-05:00"
author: "synthetic-architect"
independent_reviewer_rex: "to-be-confirmed (L03)"
source_design_ref: "docs/design/conception/13/SIM-12-01/R1/G09_Note_Comite.txt"
---

# G09 · Note exécutive de comité : `SIM-12-01` (`proposed`, `pending`)

> **Exclusion `AC05` :** ce document contient une proposition d'avis et ne doit **jamais** être inclus dans un paquet de contre-revue indépendante (`REX`).

## 1. Décision sollicitée (`L22` / `L01`)
- **Arbitrage proposé :** `Limiter le périmètre` / `Différer en attente de preuve` — autoriser uniquement une **étude ciblée de `B` face à `A+` (glossaire métier sans IA)** et faire relire les 40 exceptions (dont `EX-17`) avant tout choix. Aucun choix de fournisseur ni ouverture de pilote (`L28`).

## 2. Synthèse comparative (`G08`) et sensibilité
- `A` *(sans IA, `P02` `P03` `P05`)* : `190/200` (`95,00 %`) courants, `24/40` (`60,00 %`) exceptions, `0` erreur critique, `1 200 CAD` — sous le seuil des exceptions (`36/40`).
- `B` *(`P02` `P03` `P09`)* : `191/200` (`95,50 %`) courants, `36/40` (`90,00 %`) exceptions (juste au seuil), `0` erreur critique, `1 360 CAD` (`+13` succès nets pour `+160 CAD` = `12,31 CAD`/succès net admissible `<= 15 CAD`).
- `C` *(`P02` `P03` `P09` `P12`)* : `194/200`, `38/40`, **`1` erreur critique éliminatoire** (`1 300 CAD`) → **éliminée** (non compensable).
- **Sensibilité (`EX-17`, `AC13`/`AC20`) :** si le seul cas `EX-17` expire (`2026-12-20T12:00:00-05:00`, borne exclue) ou est reclassé en échec, `B` tombe à `35/40 = 87,50 % < 90 %` (`226/240 = 94,17 %`, `13,33 CAD`/succès net) et **passe sous le seuil des exceptions**.

## 3. Réserves et décision humaine (`TR24` / `AC09`)
- Observations 100 % synthétiques ; résultats individuels appariés non fournis ; contre-revue `L03` indépendante requise sur paquet neutre ; `A+` non encore mesurée.
- **Décision humaine (`L22`) :** `pending` (`approved` | `approved_with_conditions` | `deferred` | `rejected` — un « OK » ambigu est rejeté).
