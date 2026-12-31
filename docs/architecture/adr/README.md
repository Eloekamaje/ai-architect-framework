# 05 · Architecture Decision Records (ADR)

Ce répertoire formalise les décisions d'architecture structurant l'implémentation incrémentale de l'**Atelier Architecte IA**.

Conformément aux chapitres `5L` (acte **`L22`**) et `16G` (`Registre_Gel_17.csv`, réserve **`F08`**) de la conception v0.68 :
- tous les ADR ci-dessous sont soumis au statut **`Proposed`** ;
- **aucun accord implicite ou automatique** n'est présumé ;
- chaque ADR fait l'objet d'un arbitrage humain séparé consignant autorité, date, portée, objections et réserves.

---

## Index des ADR

| ID | Titre | Statut | Correspondance v0.68 | Autorité cible (`5L`) |
|---|---|---|---|---|
| [`ADR-001`](ADR-001-distribution-architecture-and-thin-deterministic-kernel.md) | Architecture de distribution portable avec noyau CLI déterministe mince | `Proposed` | Réconcilie `16-01` et `23A` | Décideur d'architecture (`L22`) |
| [`ADR-002`](ADR-002-versioned-mandate-workspace-as-source-of-truth.md) | Dossier de mandat versionné, publication transactionnelle (`HEAD.json`) et preuves à 5 dimensions | `Proposed` | Opérationnalise `16-02`, `23B`, `AC01`/`AC04`/`AC20` | Décideur d'architecture (`L22`) |
| [`ADR-003`](ADR-003-separation-of-method-provider-profile-and-mandate.md) | Séparation stricte en quatre périmètres à cycles de vie indépendants | `Proposed` | Opérationnalise `16-03`, `14B`, `23B` | Responsable méthode (`L27`) + `L22` |
| [`ADR-004`](ADR-004-on-demand-skills-and-portable-host-adapters.md) | Compétences Agent Skills à la demande et adaptateurs hôtes minces | `Proposed` | Opérationnalise `16-04`, `22B`, `23B` | Décideur d'architecture (`L22`) |
| [`ADR-005`](ADR-005-framework-reuse-and-deferred-orchestration.md) | Réutilisation sélective des frameworks et report des moteurs d'orchestration | `Proposed` | Opérationnalise `22E`, `23A`, `23E` | Décideur d'architecture (`L22`) |
| [`ADR-006`](ADR-006-deterministic-enforcement-of-critical-invariants.md) | Frontière stricte entre raisonnement assisté, validation déterministe et enforcement effectif | `Proposed` | Opérationnalise `16B`–`16D`, `21B`, `23C`, `AC05` | Architecture + Sécurité (`L22`, `L07`) |
| [`ADR-007`](ADR-007-technology-stack-for-minimal-validation-kernel.md) | Pile technique du noyau minimal et contrat CLI indépendant de l'implémentation (`v1.0`) | `Proposed` | Répond à `20/Passage_Devin_20.md` | Architecture logicielle (`L22`) |

---

## Règles de gouvernance des ADR

1. **Un ADR ne confère aucun droit opérationnel** (l'ouverture de données réelles ou d'un pilote relève toujours d'actes séparés `L10`, `L15`, `L24`, `L28`).
2. **Remplacement traçable (`TR25`)** : toute évolution ultérieure d'un ADR approuvé crée un nouvel ADR marquant explicitement le prédécesseur comme `Superseded by ADR-NNN`, sans effacer l'historique.
3. **Réversibilité explicite** : chaque ADR documente ses conditions objectives de réexamen et son coût de sortie.
