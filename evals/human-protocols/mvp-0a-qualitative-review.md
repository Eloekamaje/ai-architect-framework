# Revue qualitative `MVP-0A` — Journal consolidé des essais réels et Gate `MVP-0B` (`A3-02`)

Ce document consolide de manière strictement factuelle l'état des vérifications de **`MVP-0A`** (Épics `A1`, `A2`, `A3`) afin de préparer la décision humaine de passage vers **`MVP-0B`** (`architect-kernel` déterministe en TDD).

> **Honnêteté technique (`ADR-006`) :** aucune garantie technique déterministe (Couche C2) n'est revendiquée en `MVP-0A`. Les essais interactifs ci-dessous constituent des preuves qualitatives de valeur sur un hôte réel (`Claude Code`, `synthetic-agentic`), distinctes de la CI statique et distinctes de l'`Essai 0` à deux architectes humains ([`essai-0.md`](./essai-0.md)).

---

## 1. Synthèse des essais interactifs réels menés sur les 4 compétences `MVP-0A`

| Compétence | Mode testé en espace isolé | Constats réels observés | Ajustement intégré |
|---|---|---|---|
| **`frame-mandate`** | `agentic` (`synthetic-agentic`), mandat synthétique marchés des capitaux | Sélecteur interactif natif fonctionnel ; recadrage des agents IA et d'Amazon Bedrock (`F10`) ; décomposition tâches déterministes vs IA ; point-in-time du consensus ; séparation dialogue clair vs traçabilité complète `G01_framing.md`. | Priorité explicite au sélecteur interactif natif (`103c52d`). |
| **`compare-options`** | `agentic`, session fraîche consommant `G01` validé | Continuité `G01 → G08` sans redondance ; 6 variantes progressives (`A`/`B` sans IA + `C`–`F` isolées) ; `G08_comparison.csv` 22 colonnes strictement neutre (`AC05`, zéro chiffre inventé) ; détection du cumul `L01`/`L22` et du blocage consensus sur `A`/`B`. | Raccourcissement des compétences suivantes (le modèle avait signalé une lecture partielle des politiques les plus denses). |
| **`challenge-and-recommend`** | `agentic`, Mode A `--rex-blind` puis Mode B `G09` en session fraîche | Mode A (`REX`) : 100 % des références lues ; détection des faux « 0 erreur critique » (`covered_scope`), calcul exact du seuil de mix (9,5 %), Wilson 95 % et antériorité des seuils. Mode B (`G09`) : lecture 1 min (`7E`), objection `REX` préservée, nuance pertinente sur `P09`, `Différer en attente de preuve`, `blind_review_excluded: true`. | Aucun défaut bloquant constaté. |
| **`handover-and-resume`** | `agentic`, Mode A `H01` puis Mode B reprise fraîche à droits réduits à `now == end` | Mode A (`H01`) : empreintes SHA-256 calculées, zéro fuite de `EV-104` révoquée, avertissement de ne pas remettre `G09` non expurgé. Mode B (`RESUME`) : expiration exacte `AC20` à `now == end`, re-vérification SHA-256, confidentialité à droits réduits (`AC17-core`), confinement prioritaire `PB-11`, auto-audit C3 signalant les outils Web/MCP encore exposés par l'hôte. | Rappelle l'importance de durcir les profils hôtes C3 (en `MVP-0C`) et les contrôles C2 (en `MVP-0B`). |

---

## 2. Prérequis de clôture `MVP-0A` → ouverture `MVP-0B` (`L22` / `L27`)

- [x] **Épic `A1`** : `AGENTS.md`, CI statique, profils `synthetic-manual`/`synthetic-agentic`, catalogues `7A`/`7B`/`7D`/`5L`/`7F`/principes, pack optionnel `providers/aws/` (`F10`).
- [x] **Épic `A2`** : 4 gabarits (`G01`, `G08`, `G09`, `H01`) + 4 compétences portables validées `skills-ref` (`frame-mandate`, `compare-options`, `challenge-and-recommend`, `handover-and-resume`) + politiques partagées + lanceur isolé fail-closed (`--rex-blind`).
- [x] **Épic `A3-01`** : mandat synthétique `workspaces/examples/sim-12-01-wealth/` physiquement séparé de `evals/fixtures/blind/sim-12-01-wealth/` et `evals/oracles/sim-12-01-wealth/`.
- [ ] **Épic `A3-02` (Gate humain `L22` / `L27`) :** exécution et signature humaine de [`essai-0.md`](./essai-0.md) (ou autorisation humaine explicite d'ouvrir `MVP-0B` sur la base des essais terrain déjà menés).
