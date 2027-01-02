---
template_id: "G10"
template_version: "1.0.0"
status: "proposed"
human_decision_status: "pending"
mandate_id: ""
revision_id: "R1"
author_role: ""
created_at_iso8601_tz: ""
design_ref: "docs/design/conception/7E/Gabarits/G10_Trajectoire.md"
required_authority_acts: ["L14", "L20", "L25", "L26", "L28"]
---

# `G10` · Trajectoire, mise en service, plan de sortie et retour arrière (`status: proposed`)

> **Distinction canonique (`INC-06`, `ADR-002`) :** `G10` couvre exclusivement la **trajectoire de déploiement, réversibilité et retour au service** ; la relève entre architectes ou sessions utilise **`H01_handover.md`**.

## 1. Étapes de déploiement et portes de passage (`5L`)

| Étape | Périmètre / Population exposée | Précondition / Preuve de sortie | Propriétaire | Acte `5L` requis | Plan de retour arrière |
|---|---|---|---|---|---|
| Évaluation hors ligne | | | | `L11`, `L12` | Arrêt immédiat |
| Pilote borné | | | | `L28` | Bascule `K20` |
| Service régulier | | | | `L14`, `L22` | Bascule `K20` |

## 2. Plan de sortie fournisseur et continuité manuelle (`K20`, `L20`)
- **Parcours réduit sans IA ou sans fournisseur cible :**
- **Preuve testée de bascule et délai maximal de rétablissement :**
- **Effet d'un retrait de modèle (`AC06`) ou d'outil (`AC15`) :**

## 3. Exploitation, surveillance et confinement (`PB-09`, `PB-11`)
- **Journalisation minimale expurgée (`I10`, `AC10`, `L15`) :**
- **Seuils d'alerte et astreinte :**
- **Procédure de confinement (`L25`) et conditions de reprise métier (`L26`) :**

## 4. Réserves bloquantes avant ouverture
- **Preuves manquantes ou non testées :**
