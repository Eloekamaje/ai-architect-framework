---
template_id: "G05"
template_version: "1.0.0"
status: "proposed"
mandate_id: ""
revision_id: "R1"
author_role: ""
created_at_iso8601_tz: ""
design_ref: "docs/design/conception/7E/Gabarits/G05_Vues.md"
---

# `G05` · Vues d'architecture logique, flux et frontières de confiance (`status: proposed`)

## 1. Vue logique des composants et responsabilités
- **Composants existants réutilisés :**
- **Composants nouveaux (justifiés par écart mesurable) :**
- **Composants exclus :**

```mermaid
flowchart LR
    A["Utilisateur / Processus metier"] --> B["Controle identite & habilitations"]
    B --> C["Source faisant foi / Regles deterministes"]
```

## 2. Vue des frontières de confiance et de classification (`DA02`)

| Frontière | Zone source (classification) | Zone cible (classification) | Contrôle appliqué (C1–C5) | Dérivés créés |
|---|---|---|---|---|
| | | | | |

## 3. Vue de flux en mode dégradé et de continuité (`K20`)
- **Panne de dépendance IA ou de connecteur :**
- **Révocation d'accès en cours de session (`AC08`, `AC22`) :**
- **Réconciliation après interruption (`TR16`/`TR17`) :**

## 4. Hypothèses et inconnues de représentation (`REV-R02`)
- **Hypothèses :**
- **Éléments non vérifiés sur pièce :**
