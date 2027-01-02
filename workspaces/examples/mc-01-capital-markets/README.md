# Mandat synthétique de référence — `mc-01-capital-markets` (`MC-01`)

> **Données 100 % synthétiques uniquement.** Ce dossier synthétique couvre le cas pédagogique **Marchés des capitaux (`MC-01`)** : fraîcheur des flux temps réel, exactitude des écarts en points de pourcentage (`102 → 99`, soit `+2 % → -1 %` = `-3` pts) et blocage strict de toute redistribution non autorisée de données de marché sous licence (`AC03`, `RSK-R01`, `RSK-R02`).

## Contenu de la révision `R1`
- `mandate.yaml` : métadonnées du mandat synthétique (`profile_id: synthetic-manual`, `domain: capital_markets`).
- `revisions/R1/G01_framing.md` : cadrage validé pour comparaison (`status: proposed` / `approved_for_comparison`).
- `revisions/R1/G08_comparison.csv` : comparatif neutre (22 colonnes, zéro colonne `Avis`, ligne de base sans IA `A` `non_ai_baseline_flag=true`, variante `B` règles + projection événementielle `P04`).
- `revisions/R1/evidence.csv` : preuves à 5 dimensions (`ADR-002`), incluant la contrainte de non-redistribution de flux de marché sous licence.
