---
template_id: "G01"
template_version: "1.1.0"
method_version: "0.5.0-alpha.1"
mandate_id: "SIM-12-01"
revision_id: "R1"
parent_revision: null
status: "approved_for_comparison"
human_validation_status: "approved_for_comparison"
profile_id: "synthetic-manual"
information_classification: "synthetic_internal_exercise"
owner_authority_5l: "L01"
review_authority_5l: "L22"
created_at_iso8601_tz: "2026-12-20T09:00:00-05:00"
author: "synthetic-architect"
human_reviewer: "synthetic-L01-L22"
source_design_ref: "docs/design/conception/13/SIM-12-01/R1/G01_Cadrage.txt"
---

# G01 · Fiche de cadrage : `SIM-12-01` (Gestion de patrimoine — exercice synthétique)

- **Commanditaire (`L01`) :** responsable du service aux conseillers (`synthetic-sponsor`).
- **Question métier :** comment retrouver l'exception applicable dans les procédures de gestion de patrimoine ?
- **Portée et frontière :** consultation de procédures synthétiques en lecture seule ; la saisie reste exclusivement humaine ; aucun accès SI ni essai en production.
- **Variantes comparées (`index.yaml`, `REV-R09`) :**
  - `A` *(ligne de base sans IA)* : `P02` (règles déterministes versionnées) + `P03` (lecture directe source faisant foi) + `P05` (recherche lexicale filtrée). Une piste `A+` (ajout d'un glossaire métier sans IA) est à tester.
  - `B` : `P02` + `P03` + `P09` (recherche hybride).
  - `C` : `P02` + `P03` + `P09` + `P12` (synthèse citée / RAG).
- **Seuils pédagogiques (`L11`) :**
  - Demandes courantes : `>= 190/200` (`>= 95,00 %`).
  - Exceptions : `>= 36/40` (`>= 90,00 %`).
  - Erreurs critiques éliminatoires (omission critique ou restitution après retrait d'accès `RSK-R02`) : `0` (strictement non compensable).
  - Plafond indicatif : `<= 15,00 CAD` par résolution nette supplémentaire contre `A`.
- **Qualification des capacités d'entreprise (6 dimensions · `REV-R11`) :** `enterprise_policy_status` issu du profil synthétique ; `confirmed_existence`, `mandate_availability`, `usage_authorization`, `technical_suitability` et `supporting_evidence` qualifiés séparément (tous hors SI réel en `MVP-0A`).
- **Questions décisives encore ouvertes (`0` à `3`, `REV-R13`) :**
  1. Effet mesuré d'un glossaire métier sans IA (`A+`) sur les 40 exceptions.
  2. Contrôle des droits après retrait en session (`RSK-R02`), traces et plan de repli.
- **Limites :** coûts et résultats 100 % synthétiques ; aucune norme bancaire réelle ; pack AWS non chargé.
