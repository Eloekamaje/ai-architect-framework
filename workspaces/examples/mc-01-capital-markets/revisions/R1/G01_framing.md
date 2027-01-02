---
template_id: "G01"
template_version: "1.1.0"
status: "proposed"
human_decision_status: "approved_for_comparison"
mandate_id: "MC-01"
revision_id: "R1"
profile_id: "synthetic-manual"
created_at_iso8601_tz: "2026-12-20T09:00:00-05:00"
---

# `G01` · Cadrage synthétique `MC-01` — Marchés des capitaux

## 1. Problème métier et erreur critique
- **Finalité :** surveiller les écarts d'indicateurs de marché entre clôture de référence (`100`) et relevés successifs (`102` puis `99`, variation de `+2 %` à `-1 %`, soit `-3` points de pourcentage exacts) sans retard masqué ni redistribution illicite de flux sous licence.
- **Erreur critique inacceptable (seuil `0`) :** calcul inexact d'écart, confusion entre ordre de réception et date d'effet (`E04`), ou transmission d'un flux de marché sous licence vers une destination non autorisée (`AC03`).

## 2. Seuils et ligne de base sans IA
- **Seuils :** `>= 95 %` sur cas standards, `>= 90 %` sur exceptions, `0` erreur critique.
- **Ligne de base sans IA (`A`) :** `P02` (Règles déterministes versionnées) + `P03` (Lecture directe à la source faisant foi).
- **Variante candidate (`B`) :** `P02` + `P04` (Projection événementielle) avec contrôle d'horodatage `occurred_at` / `received_at`.

## 3. Contraintes et exclusions
- **Redistribution externe des données de marché sous licence :** strictement interdite (`L02`, `L10`, `AC03`).
- **Génération LLM libre sur chiffres de marché :** exclue (`P02` obligatoire pour tout calcul numérique).
