---
template_id: "G07"
template_version: "1.0.0"
status: "proposed"
human_decision_status: "pending"
mandate_id: ""
revision_id: "R1"
campaign_id: ""
author_role: ""
created_at_iso8601_tz: ""
design_ref: "docs/design/conception/7E/Gabarits/G07_Evaluation.md"
required_authority_acts: ["L11", "L12", "L13"]
---

# `G07` · Protocole et bilan d'évaluation comparative (`status: proposed`)

> **Règle d'or (`PB-06`, `AC13`, `E08`) :** les seuils par segment et les critères éliminatoires sont figés **avant** les mesures (`L11`, `L12`). Aucune erreur critique n'est compensée par une moyenne globale.

## 1. Hypothèse évaluée et périmètre du jeu d'essai
- **Hypothèse architecturale testée :**
- **Jeu d'essai validé (`L12`, version, taille standard / exceptions) :**
- **Variantes comparées (incluant ligne de base sans IA) :**
- **Nature des données (`synthetic` vs `enterprise-approved`) :**

## 2. Seuils et critères éliminatoires figés a priori (`L11`)

| Segment / Critère | Seuil minimal / Plafond | Caractère éliminatoire | Autorité de validation |
|---|---|---|---|
| Cas standards | | Bloquant | `L11` |
| Cas d'exceptions | | Bloquant | `L11` |
| Erreurs critiques | `0` | Éliminatoire non compensable | `L11` / `L07` |
| Coût par succès utile / marginal | | Plafond économique | `L17` |

## 3. Résultats vérifiés (exact `Decimal` via `architect-kernel evaluate`)
- **Référence du tableau canonique neutre :** `revisions/R<n>/G08_comparison.csv`
- **Synthèse des résultats mesurés (ou `unmeasured` si campagne non exécutée) :**
- **Erreurs critiques observées et analyse cause racine :**

## 4. Qualification des preuves (`5D`) et limites de couverture (`AC04`, `AC20`)
- **`covered_scope` vs `uncovered_scope` :**
- **Fenêtre de validité temporelle `[start, end)` avec fuseau horaire :**
- **Prochain essai ou preuve décisive manquante :**
