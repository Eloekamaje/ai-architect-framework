# Protocole de contre-revue indépendante `REX` et construction de contre-exemples (`SKL-09`, `AC05`)

Référence chargée en **Mode A (`REX`)** par [`SKILL.md`](../SKILL.md). S'appuie sur [`adaptive-interaction-policy.md`](../../../../framework/policies/adaptive-interaction-policy.md) et [`expert-discovery-policy.md`](../../../../framework/policies/expert-discovery-policy.md), et transpose `PB-07`, `AC05` et `06-agent-and-skill-implementation-strategy.md` §4.

---

## 1. Contrôle d'entrée `AC05` — Liste blanche stricte (Refus par défaut)

Avant toute analyse en Mode A (`REX`), vérifier que le dossier reçu contient **exclusivement** des pièces neutres :

| Pièce admise | Contenu en liste blanche | Exclusions absolues (déclenchent `compromised_independence`) |
|---|---|---|
| **`G01` neutre** | Problème, population, seuils obligatoires, plafond coût, contraintes, exclusions, capacités 6D. | Toute section `recommended_option`, `preferred_variant`, avis d'auteur ou préférence biaisée. |
| **`G08_comparison.csv`** | Les **12 colonnes primaires** (`campaign_id`, `variant_id`, `architecture_options_ref`, `standard_cases_total`, `standard_cases_passed`, `exception_cases_total`, `exception_cases_passed`, `critical_errors_count`, `total_cost_amount`, `currency`, `measurement_date`, `evidence_ref`) + colonnes de preuves 5D neutres et `non_ai_baseline_flag`. | **`Avis`**, `verdict`, `recommendation`, `rank`, `status_summary`, **`CAD par succès net admissible`**, ou tout commentaire prescriptif dans `notes_neutral`. |
| **Preuves primaires** | Références `EV-xxx` autorisées (`authorization == authorized`), 5 dimensions, `covered_scope`/`uncovered_scope`, `[start, end)` TZ. | Pièces `denied`/`revoked`, notes d'avis, `G09_*`, `G04_*`, `decisions.jsonl`, `.git/`, `evals/oracles/`. |

> **Honnêteté `MVP-0A` :** ce contrôle est manuel/C1 (et assisté côté banc d'essai par `--rex-blind`). Le contrôle déterministe `architect-kernel prepare-blind-pack` / `check-neutrality` sera livré en `MVP-0B`.

---

## 2. Méthode de contre-revue (`SKL-09` & `PB-07`)

1. **Auditer les dénominateurs et segments (`AC13`) :** recalculer les taux par segment (jamais par moyenne globale masquant un échec sur cas difficiles ou exceptions), vérifier les unités, la comparabilité des jeux et les dénominateurs nuls.
2. **Distinguer 4 états sans jamais les fusionner (`AC04`, `AC20`, `REV-R02`) :**
   - **Échec mesuré :** seuil manqué ou erreur critique observée ;
   - **Preuve absente :** aucune mesure (`availability=absent`) — ne prouve ni succès ni échec ;
   - **Preuve partielle (`AC04`) :** nommer `covered_scope` et `uncovered_scope` ;
   - **Preuve expirée (`AC20`) :** borne de fin `[start, end)` atteinte ou dépassée (`end` exclu) → **à revalider**, jamais réutilisée comme valide.
3. **Vérifier la propagation sur composants partagés (`PB-07`) :** si une variante échoue sur un service partagé (ex. habilitations, index, cache, Kafka), exiger la localisation de la cause avant d'absoudre les autres variantes partageant ce composant, **sans** déclarer sans preuve que ces variantes fuient.
4. **Construire le contre-exemple le plus fort (`SKL-09`) :**
   - Formuler une **hypothèse concurrente plausible** (ex. le gain apparent vient du gabarit et non du modèle ; la relecture humaine annule le temps économisé `RSK-CO01` ; la licence de source bloque toute variante ; l'option sans IA `P01`–`P06` couvre le besoin réel).
   - Proposer un **test départageant concret** (jeu, métrique, condition d'arrêt, propriétaire `5L`).
5. **Prioriser les réserves (`PB-07`) :**
   - **`P0` (Immédiat) :** incident critique, fuite de droits (`RSK-R02`), donnée réelle en synthétique, contrainte éliminatoire violée → suspension immédiate.
   - **`P1` (Avant tout pilote concerné) :** preuve déterminante absente/expirée (`L02`, `L10`, `L11`, `L15`), seuil manqué, composant partagé non isolé.
   - **`P2` (À planifier) :** amélioration non bloquante avec propriétaire, échéance et preuve vérifiable.
