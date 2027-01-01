# Évaluation architecturale, analyse d'écarts et résolution — Mission 002B-1.2 (`REV-R15` à `REV-R18`, `REV-R19.1`, `REV-R19.2`)

**Branche d'implémentation :** `feat/mission-002b1-2-expert-discovery`  
**Branche de base retenue :** `feat/mission-002b1-1-adaptive-interaction` (**PR #5**, commit `092d91d`, CI 6/6 verte)  
**Commit revu pour `REV-R19.1`–`REV-R19.2` :** `385ed8e` (PR #6)  
**Dépendances et coordination :**
- **Dépend de la PR #5 (`REV-R14.1`, `REV-R14.2`, `REV-R14.3`) :** réutilise directement `framework/policies/adaptive-interaction-policy.md`, la projection racine canonique de `run-isolated-frame-mandate-eval.sh` et le garde-fou `[BROKEN_PROJECTED_SKILL_LINK_R14_3]` sans dupliquer aucune règle d'interaction.
- **Coordination avec la PR #4 (`feat/mission-002b2-compare-options`, commit `309de9b`, ouverte et CI 6/6 verte) :** la PR #4 n'est ni modifiée ni écrasée. Les directives d'intégration dans [`framework/policies/expert-discovery-policy.md`](../../framework/policies/expert-discovery-policy.md) (§8) préparent le raccordement ultérieur de `compare-options` dans le strict respect de la neutralité `G08_comparison.csv` (`AC05`).
- **Palier :** `MVP-0A` (`MVP-0A-A2-part1.2`, `method_version: 0.2.2-alpha.1`) — aucun noyau déterministe `MVP-0B`, aucun moteur d'orchestration, aucune dépendance runtime nouvelle, aucune fusion automatique, et **zéro modification de `docs/design/conception/`**.

---

## 1. Évaluation architecturale préalable et analyse d'écarts (§3)

### 1.1 Ce qui soutient déjà la mission (composants réutilisés sans duplication)

| Composant existant | Apport réutilisé directement |
|---|---|
| [`framework/policies/adaptive-interaction-policy.md`](../../framework/policies/adaptive-interaction-policy.md) (`REV-R14.1`–`REV-R14.3`) | Contrat logique portable (15 attributs, 9 `answer_type`), posture conseil en 7 points, prévention stricte des biais (`factual` vs `advisory`), langage métier naturel vs traçabilité technique, dégradation progressive multi-hôtes. |
| [`framework/catalogs/`](../../framework/catalogs/README.md) (`7A`, `7B`, `7D`, `5L`, `7F`, `EAP-01`–`EAP-09`) | 18 patterns canoniques `P01`–`P18` (ligne de base sans IA `P01`–`P06`), 36 risques `RSK-*`, 24 critères `M7D-*`, 28 autorités `L01`–`L28`, 9 principes d'entreprise. |
| [`providers/aws/`](../../providers/aws/manifest.json) (`loaded_by_default: false`) | Pack AWS strictement optionnel : Well-Architected, GenAI/Agentic Lens, contrôles `C10-01`–`C10-17`, repères méthodologiques vidéo `DCLIByl1H8I` (sans transcription) et réserve `F10`. |
| [`framework/templates/G01_framing.md`](../../framework/templates/G01_framing.md) & `ADR-002` | Modèle de mandat existant (Faits/Hypothèses/Inconnues, preuves 5D, capacités 6D `REV-R11`, contradictions, `0`–`3` questions ouvertes `REV-R13`, décisions humaines `pending` / `approved_for_comparison` / `keep_existing_no_ai` / `needs_clarification` / `suspended`). |
| [`evals/human-protocols/run-isolated-frame-mandate-eval.sh`](../../evals/human-protocols/run-isolated-frame-mandate-eval.sh) (`REV-R12.1`, `REV-R14.3`) | Isolation fail-closed hors dépôt, projection racine canonique sans lien symbolique ni duplication, vérification relative depuis `SKILL.md` et `references/`. |
| Conception originale v0.68 (`docs/design/conception/`, lecture seule) | `01_Cadrage/Metier.md` (`Offre nº 36706`, 6 missions `M1`–`M6`, *Commencer par la décision*), `03_Playbooks/PB-01.md` & `PB-08.md`, `8B/Dialogue_Progressif_8B.md` (règle « Si A vs Si B », 5 niveaux de priorité, 4 indicateurs de dialogue), `16/Transitions_16C.csv` (`TR01`–`TR26`), `19/Couverture_Architecte_IA_19.md` & `Cas_Bancaires_19EF.csv` (`MC01`–`MC06`, `GP01`–`GP06`). |

### 1.2 Écarts réellement manquants comblés par la Mission 002B-1.2

1. **Raisonnement décisionnel amont (`REV-R15`) :** `REV-R14` encadrait la *forme* des questions, mais ne formalisait pas la grille d'analyse décisionnelle préalable en 8 questions ni la vue de travail unifiée sur les concepts `G01` existants.
2. **Priorisation qualitative explicite (`REV-R16`) :** manquait une discipline qualitative à 7 principes, 8 critères d'évaluation et 5 classes (`Blocking`, `High decision value`, `Useful`, `Deferrable`, `Unnecessary`) interdisant les formules numériques arbitraires et l'exposition de *chain-of-thought*.
3. **Construction experte d'options de réponse (`REV-R17`) :** manquait un guide de synthèse d'options contextualisées en marchés des capitaux et gestion de patrimoine, explicitant les conséquences architecturales sans jamais violer la neutralité factuelle.
4. **Interaction progressive, préférences interlocuteur et arrêt maîtrisé (`REV-R18` + §8–§11) :** manquaient les 3 préférences ajustables (`Guided`, `Collaborative` par défaut, `Expert`), le référentiel dynamique des 16 dimensions de découverte et les 5 statuts de maturité mappés exactement sur `TR01`–`TR26` et `G01`.
5. **Évaluation comportementale sectorielle, contrefactuelle et comparative A/B (§12–§15) :** manquaient les 15 scénarios spécialisés marchés des capitaux / gestion de patrimoine, les 8 scénarios contrefactuels à contrainte unique, l'extension pondérée expérimentale de la grille d'expérience de découverte et le protocole d'expérimentation A/B répétable.

---

## 2. Décisions d'architecture et matrice de résolution (`REV-R15` à `REV-R18`)

| Constat / Exigence | Décision architecturale | Fichiers créés / modifiés | Garde-fous mécaniques & tests |
|---|---|---|---|
| **`REV-R15`** *(Decision-driven discovery)* | Création d'une seconde politique transverse complémentaire [`framework/policies/expert-discovery-policy.md`](../../framework/policies/expert-discovery-policy.md) (zéro duplication avec `adaptive-interaction-policy.md`, zéro modèle d'état parallèle — réutilisation directe de `G01` et 5D). | `framework/policies/expert-discovery-policy.md`, `framework/policies/README.md`, `framework/manifest.json`, `framework/skills/frame-mandate/SKILL.md`, `context-loading-and-catalog-routing.md`, `discovery-output-skeleton.md` | Référence manifest `"policies.items.expert_discovery"`, vérification fail-closed et résolution relative dans `run-isolated-frame-mandate-eval.sh`, contrôle contractuel `REV-R15`–`REV-R18` dans `validate_repo.py`. |
| **`REV-R16`** *(Qualitative question prioritization)* | Guide dédié à divulgation progressive [`expert-prioritization-and-option-generation.md`](../../framework/skills/frame-mandate/references/expert-prioritization-and-option-generation.md) : 7 principes, 8 axes d'évaluation, 5 classes (`Blocking`, `High decision value`, `Useful`, `Deferrable`, `Unnecessary`), interdiction de formules numériques arbitraires et de *chain-of-thought* brut. | `expert-discovery-policy.md` (§2), `framework/skills/frame-mandate/references/expert-prioritization-and-option-generation.md`, `discovery-questioning-guide.md`, `SKILL.md` | Contrôle contractuel des 5 classes dans `validate_repo.py` + vérification projection-safe `[BROKEN_PROJECTED_SKILL_LINK_R14_3]` sur tous les liens relatifs de la nouvelle référence. |
| **`REV-R17`** *(Expert contextual answer options)* | Méthode de génération d'options expertes ancrées sur contexte métier, `7A`/`7B`/`EAP`, capacités 6D, données/licences/classification, AWS Lens (uniquement si justifié, réserve `F10`), conséquences architecturales concises, neutralité factuelle stricte. | `expert-discovery-policy.md` (§3), `expert-prioritization-and-option-generation.md`, `discovery-questioning-guide.md`, `evidence-and-framing-checklist.md` | Contrôles de neutralité factuelle existants (`REV-R14.1`) + évaluation humaine (`ELIM-07`, défauts de suggestions trompeuses) + scénarios contrefactuels `CF-01`–`CF-08`. |
| **`REV-R18`, Préférences, 16 dimensions & Achèvement** | Valeur progressive à chaque tour sans répétition mécanique ; 3 préférences ajustables (`Guided`, `Collaborative` défaut, `Expert`) sans inférer d'autorité ; 16 dimensions dynamiques non séquentielles ; 5 statuts de maturité mappés exactement sur `TR01`/`TR02`/`TR12`/`TR23`/`TR24` et `G01` §10.4. | `expert-discovery-policy.md` (§4–§7), `SKILL.md`, `discovery-questioning-guide.md`, `discovery-output-skeleton.md`, `evidence-and-framing-checklist.md` | Contrôle des 3 préférences et des 5 statuts de maturité dans `validate_repo.py` + tests négatifs dans `test_validate_repo.py`. |
| **Évaluation sectorielle, contrefactuelle, grille & protocole A/B (`REV-R19.1`, `REV-R19.2`)** | 15 scénarios synthétiques marchés des capitaux & gestion de patrimoine (`FM-CMW-01`–`FM-CMW-15` : exemples de développement + scénarios de régression en dépôt incluant `FM-CMW-11`/`FM-CMW-12` ; cas *holdout* indépendants du développement strictement externes au dépôt), 8 contrefactuels (`CF-01`–`CF-08`), extension de la grille humaine avec fiche aveugle séparée du registre confidentiel (7 dimensions pondérées expérimentalement + 8 défauts négatifs + 8 `ELIM-*` préservés), protocole A/B à l'aveugle (ordre randomisé/contrebalancé, IDs anonymisés aléatoires, registre de correspondance séparé, notation avant levée d'anonymat, séparation compétence vs modèle) et exemple simulé Avant/Après. | `evals/behavioral/frame-mandate/capital-markets-wealth-scenarios.md`, `evals/behavioral/frame-mandate/counterfactual-scenarios.md`, `evals/human-protocols/frame-mandate-evaluation-rubric.md`, `evals/human-protocols/discovery-ab-experiment-protocol.md`, `evals/behavioral/frame-mandate/simulated-conversation-example-fr.md`, `evals/human-protocols/frame-mandate-demo-guide.md`, `evals/README.md` | `evals/` demeure physiquement absent de l'espace isolé (vérifié par `TestProjectedResourceResolutionR14_3` contre le vrai dépôt) ; cohérence `REV-R09`/`REV-R10` vérifiée par `validate_repo.py`. |
| **`REV-R19.1`** *(Independent evaluation integrity)* | Reclassification de `FM-CMW-11` et `FM-CMW-12` en **scénarios de régression** (car leurs amorces et attendus figurent dans le dépôt de développement) ; distinction explicite en **4 niveaux** (exemples de développement, scénarios de régression, isolation au moment de l'évaluation, cas *holdout* indépendants maintenus exclusivement hors dépôt par des évaluateurs humains — jamais générés ici). | `capital-markets-wealth-scenarios.md`, `discovery-ab-experiment-protocol.md`, `frame-mandate-evaluation-rubric.md`, `evals/README.md`, `mission-002b1-2-assessment-and-resolution.md` | Validation statique (`validate_repo.py`), absence de génération de cas *holdout* externes dans le dépôt. |
| **`REV-R19.2`** *(Blind A/B evaluation integrity)* | Suppression de toute association systématique `A→Session-X` / `B→Session-Y` ; exigence d'ordre randomisé/contrebalancé, identifiants anonymisés aléatoires indépendants, registre confidentiel de correspondance séparé, assainissement des métadonnées révélatrices (`method_version`, SHA, branche, étiquettes `A`/`B`) avant notation, verrouillage des notes avant levée d'anonymat, contrôle strict des variables, déclaration des limites et séparation comportement compétence vs modèle. | `discovery-ab-experiment-protocol.md`, `frame-mandate-evaluation-rubric.md`, `evals/README.md`, `mission-002b1-2-assessment-and-resolution.md` | Validation statique (`validate_repo.py`), grille scindée en fiche aveugle §1.1 et registre opérateur §1.2. |

---

## 3. Traçabilité vers le poste initial d'architecte IA et la conception v0.68 (§10, §17.10)

| Source de référence | Élément couvert dans la Mission 002B-1.2 |
|---|---|
| `01_Cadrage/Metier.md` (`Offre nº 36706`, `M1`–`M6`) | *Commencer par la décision* (`REV-R15`), *Contrat de départ* (`G01`), arbitrage déterministe vs IA (`M1`, `M3`), contrôles et suspension sur défaut critique (`M5`), réutilisation et standards (`M2`, `M6`), accompagnement de la livraison (`M4`). |
| `03_Playbooks/PB-01.md` & `PB-08.md` | « Dernier dossier difficile », décomposition par tâche, ligne de base sans IA, frontières de confiance, révocation de droits et arrêt sur incident. |
| `8B/Dialogue_Progressif_8B.md` | Test décisionnel « Si A vs Si B » (`REV-R15`/`REV-R16`), hiérarchie qualitative des priorités, distinction déclaration vs preuve, correction tardive, arrêt dès qu'un cadrage proportionné est possible. |
| `16/Transitions_16C.csv` (`TR01`–`TR26`) | Correspondance exacte des 5 maturités de découverte vers `TR01`, `TR02`, `TR12`, `TR23`, `TR24` (zéro cycle de vie concurrent). |
| `19/Couverture_Architecte_IA_19.md` & `19/Cas_Bancaires_19EF.csv` | Ancrage strict marchés des capitaux (`MC01`–`MC06`, chronologie, licences de rediffusion, zéro passage d'ordre) et gestion de patrimoine (`GP01`–`GP06`, homonymes, profils contradictoires, zéro conseil de placement non validé), repères BSIF `B-10`/`B-13`/`E-23` en questions à instruire auprès de `L15` (jamais revendiqués comme conformité). |
| `providers/aws/references/methodological-video-guidance.yaml` (`DCLIByl1H8I`) | Ch. 1 (valeur avant généralisation), Ch. 3 (architecture sobre), Ch. 13 (conditions d'arrêt), Ch. 20 (séparation retrieval/génération), Ch. 22–23 (sélection et versionnement conjoint), Ch. 30/36 (validation déterministe aux frontières d'outils et traçabilité) — uniquement lorsque AWS est pertinent, sans transcription embarquée et avec réserve `F10`. |

---

## 4. Résultats réels des validations mécaniques et limites honnêtes

> **Règle d'honnêteté absolue (§15) :** les validations ci-dessous prouvent l'intégrité statique, la portabilité Agent Skills, l'isolation fail-closed et la résolution filesystem réelle des ressources. Elles ne prouvent **pas** une amélioration comportementale d'un LLM en séance réelle ; toute affirmation de gain comportemental exige l'exécution réelle du protocole comparatif A/B ([`discovery-ab-experiment-protocol.md`](../../evals/human-protocols/discovery-ab-experiment-protocol.md)).

| Vérification | Commande exacte | Résultat réel observé |
|---|---|---|
| Syntaxe script d'isolation | `bash -n evals/human-protocols/run-isolated-frame-mandate-eval.sh` | Exit `0` (valide) |
| Validation statique dépôt (`R06`, `R07`, `REV-R09`–`REV-R18`, `conception/`) | `python3 scripts/ci/validate_repo.py --base-ref main` | `error_count: 0`, `r14_interaction_contract_checks_passed: 37`, `r15_to_r18_expert_discovery_checks_passed: 14`, `conception_archive_status: "clean against main"` |
| Validateur officiel épinglé `skills-ref` | `PATH="$PATH:/tmp/skills-ref-venv/bin" python3 scripts/ci/validate_skills.py --skills-dir framework/skills` | `error_count: 0` (`Valid skill: framework/skills/frame-mandate`, 117 lignes) |
| Suite de tests de régression (`unittest`) | `PATH="$PATH:/tmp/skills-ref-venv/bin" python3 -m unittest discover -s scripts/ci/tests -v` | **`Ran 86 tests` — `OK`** *(20 tests `TestIsolatedEvalRunnerR12_1` + 2 tests filesystem réels `TestProjectedResourceResolutionR14_3` + 57 tests `test_validate_repo.py` + 7 tests `test_validate_skills.py`)* |
| Détection de secrets (`gitleaks`) | `gitleaks detect --source . --config .gitleaks.toml --no-git` | `0 leaks found` |
| Archive figée v0.68 | `git diff --name-only main -- docs/design/conception/` | Vide (`0` fichier modifié) |

### Incertitudes et limites résiduelles

1. **Aucune exécution LLM en direct (A/B) effectuée dans cette PR :** l'expérience comparative `A` (`REV-R14`) vs `B` (`REV-R15`–`REV-R18`) et la calibration des pondérations expérimentales (`20/15/20/15/10/10/10 %`) restent à conduire par des architectes évaluateurs indépendants sur des hôtes/modèles épinglés.
2. **Couche C1 uniquement en `MVP-0A` (`ADR-006`) :** les politiques `adaptive-interaction-policy.md` et `expert-discovery-policy.md` sont des consignes méthodologiques portables ; les contrôles déterministes d'invariants (`src/architect_kernel/`) restent prévus en `MVP-0B`.
3. **Coordination PR #4 (`compare-options`) :** le branchement effectif de `compare-options` sur `adaptive-interaction-policy.md` et `expert-discovery-policy.md` (dans le respect strict d'`AC05`) interviendra en suivi coordonné après revue et fusion des PR #4 et #5.
