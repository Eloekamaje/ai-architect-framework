# Gabarits canoniques du framework (`framework/templates/`)

Ce répertoire contient les **4 gabarits canoniques vierges** du palier `MVP-0A` (`A2-01`), dérivés de la conception v0.68 (`docs/design/conception/7E/Gabarits/`, `docs/design/conception/13/SIM-12-01/R1/`) et alignés sur [`ADR-002`](../../docs/architecture/adr/ADR-002-versioned-mandate-workspace-as-source-of-truth.md) et [`06-agent-and-skill-implementation-strategy.md`](../../docs/architecture/06-agent-and-skill-implementation-strategy.md).

## 1. Inventaire des gabarits (`A2-01`)

| Fichier | Identifiant | Rôle | Emplacement cible dans un dossier de mandat | Exclu du paquet neutre `REX` (`AC05`) ? |
|---|---|---|---|---|
| [`G01_framing.md`](./G01_framing.md) | `G01` | Fiche de cadrage de mandat (problème métier, résultats mesurables, patrimoine existant, classification, adéquation IA, risques préliminaires, preuves 5D, confirmation humaine) | `revisions/R<n>/G01_framing.md` | Non — projeté vers `G01_framing_blind.md` sans préférence ni recommandation |
| [`G08_comparison.csv`](./G08_comparison.csv) | `G08` | Tableau comparatif canonique par variante et segment (incluant obligatoirement une ligne de base sans IA) | `revisions/R<n>/G08_comparison.csv` | Non — les 12 premières colonnes constituent exactement la **liste blanche primaire `REX`** (aucune colonne `Avis`, `verdict` ou `recommendation`) |
| [`G09_committee_note.md`](./G09_committee_note.md) | `G09` | Note exécutive de comité (décision sollicitée `5L`, ligne de base, comparaison, objections `REX`, arbitrage, voie de retour) | `revisions/R<n>/G09_committee_note.md` | **Oui — strictement exclu** (`AC05`) |
| [`H01_handover.md`](./H01_handover.md) | `H01` | Contrat de relève formel (résout définitivement la collision `G10` ; `G10` reste réservé à la trajectoire) | `handover/H01_handover.md` | N/A (artefact de reprise inter-séances / inter-architectes `AC17`) |

---

## 2. Invariants communs à respecter lors du remplissage

1. **Modèle d'état des preuves à 5 dimensions orthogonales (`ADR-002`) :** toute preuve ou affirmation sourcée consigne séparément :
   - `availability` : `present` | `absent` | `source_unavailable`
   - `completeness` : `complete` | `partial` | `unknown` (si `partial`, `covered_scope` et `uncovered_scope` sont **obligatoires** — `AC04`)
   - `temporal_validity` : `valid` | `expired` | `not_yet_valid` | `unbounded` | `unknown` + intervalle ISO-8601 avec fuseau horaire explicite `[start, end)` (`AC20`)
   - `authorization` : `authorized` | `denied` | `revoked` | `unverified` + `redact_existence_for_unauthorized` (`AC03`, `AC08`)
   - `provenance` : `primary_original` | `secondary_extract` | `reconstructed_draft` | `synthetic_exercise`
2. **Séparation stricte Faits / Hypothèses / Inconnues (`REV-R02`) :** ne jamais inventer de `measurement_date`, d'`evidence_ref`, de métrique métier, ni d'autorisation. Une valeur manquante reste explicitement marquée `unknown` ou vide avec impact documenté.
3. **Qualification d'espaces de noms sans ambiguïté (`REV-R10`) :** dans les gabarits, compétences, profils et évaluations, préfixer explicitement les risques `7B` par **`RSK-`** (ex. `RSK-R02` — autorisation non vérifiée / révocation) et les constats de revue par **`REV-`** (ex. `REV-R02` — non-invention de mesure), tout en préservant les identifiants bruts (sans préfixe `RSK-`) dans les champs structurés des catalogues YAML faisant foi pour la rétrocompatibilité.
4. **Statut initial et autorité humaine (`5L`, `AC09`) :** tout document produit par un assistant démarre à `status: proposed` (ou `draft`). Aucun gabarit n'est auto-validé ; toute approbation requiert un acte explicite `L01`–`L28` nommé et attribué à un décideur humain (un simple « OK » ambigu est insuffisant — `TR24`).
5. **Versionnement immuable (`ADR-002`) :** les révisions publiées (`R1`, `R2`, ...) sont immuables et pointées par `HEAD.json`. Une révision ne modifie jamais rétroactivement `R1` ; elle crée `R2` avec référence `parent_revision`.
6. **Rappel d'honnêteté `MVP-0A` :** ces gabarits et consignes constituent la Couche C1 (méthode et conventions). Le noyau déterministe de validation (`architect-kernel`, Couche C2) est planifié en `MVP-0B` et n'est pas encore actif.
