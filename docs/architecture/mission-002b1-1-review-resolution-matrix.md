# Matrice de résolution et d'architecture — Mission 002B-1.1 (`REV-R14.1`, `REV-R14.2`)

**Branche :** `feat/mission-002b1-1-adaptive-interaction`  
**Base Git :** `main` (`961b3a2`, après fusion de la PR #3 ; travaux de la PR #4 `compare-options` non perturbés)  
**Palier :** `MVP-0A` (Incrément `A2-part1.1` — `method_version: 0.2.1-alpha.1`)  
**Date :** `2026-12-31`  
**Périmètre strictement respecté :** politique commune portable dans `framework/policies/`, intégration dans `frame-mandate`, mise à jour de l'isolation `REV-R12.1`, scénarios et protocoles d'évaluation comportementale. Aucun noyau déterministe `MVP-0B`, aucun nouvel adaptateur permanent, aucune interface graphique, aucun connecteur d'entreprise, aucun déploiement AWS, aucune implémentation des compétences absentes (`compare-options`, `challenge-and-recommend`, `handover-and-resume`) et **zéro modification de `docs/design/conception/`**.

---

## 1. Résumé des décisions d'architecture

| Décision | Choix retenu | Alternatives écartées | Justification |
|---|---|---|---|
| **Localisation de la politique commune** | Nouveau répertoire dédié [`framework/policies/`](../../framework/policies/README.md) contenant [`adaptive-interaction-policy.md`](../../framework/policies/adaptive-interaction-policy.md), référencé dans [`framework/manifest.json`](../../framework/manifest.json) sous la clé `"policies"`. | (a) Dupliquer la politique dans chaque compétence `SKILL.md` ; (b) la placer dans `framework/catalogs/`. | Évite toute duplication entre compétences tout en préservant `framework/catalogs/` comme espace strictement dédié aux catalogues de domaine YAML (`7A`, `7B`, `7D`, `5L`, `EAP`, `7F`). Respecte `ADR-004` et la divulgation progressive (< 500 lignes par `SKILL.md` : `frame-mandate/SKILL.md` fait 115 lignes). |
| **Nature du contrat d'interaction en `MVP-0A`** | **Contrat logique comportemental documenté** à **15 attributs** (`question_id`, `question`, `purpose`, `question_intent`, `answer_type`, `suggested_answers`, `recommended_answer`, `recommendation_rationale`, `selection_constraints`, `allow_custom_answer`, `allow_unknown`, `allow_defer`, `allow_delegation`, `decision_impact`, `evidence_requirements`) et **9 types d'interactions** (`single_choice`, `multiple_choice`, `yes_no_unknown`, `free_text`, `numeric`, `range`, `prioritization`, `confirmation`, `proposal_validation`). | Imposer un moteur d'exécution propriétaire ou un schéma JSON physique dès `MVP-0A`. | Indépendant des hôtes (`ADR-004`), dégradation progressive propre (composants natifs / CLI alphabétique `A.`–`G.` / Markdown manuel hors ligne), zéro verrouillage fournisseur et aucune sur-ingénierie prématurée avant `MVP-0B`. |
| **Prévention des biais & gouvernance** | Séparation normative entre `question_intent: factual` (**`recommended_answer: null` obligatoire**) et `question_intent: advisory` (recommandation permise seulement si justifiée, avec alternatives crédibles, compromis et contestation explicite). Qualification de toute réponse utilisateur comme **déclaration sourcée** au modèle de preuves **5D** (`ADR-002`). | Permettre des suggestions pré-sélectionnées sur des faits inconnus ou traiter une validation utilisateur comme une preuve mesurée. | Prévient le biais d'ancrage sur la classification des données, les autorisations et les faits non vérifiés (`REV-R02`), préserve les droits de décision `5L` (`L01`–`L28`, `TR24`) et garantit la compatibilité avec la neutralité `G08` et la contre-revue `AC05`. |
| **Accessibilité en évaluation isolée (`REV-R12.1`)** | Projection explicite par liste blanche de `framework/policies/` dans `$EVAL_DIR/context/framework/policies/` en lecture seule (`chmod -R a-w`) par [`run-isolated-frame-mandate-eval.sh`](../../evals/human-protocols/run-isolated-frame-mandate-eval.sh), avec vérification obligatoire **fail-closed** avant lancement. | Copier manuellement ou exposer la racine du dépôt. | L'agent évalué dispose de la politique commune sans jamais accéder à `evals/`, aux oracles, aux grilles, aux conversations simulées ni à `docs/`. |

---

## 2. Comparatif de l'expérience conversationnelle (Avant / Après)

| Dimension | Avant (`Mission 002B-1`) | Après (`Mission 002B-1.1` — `REV-R14.1` & `REV-R14.2`) |
|---|---|---|
| **Formulation des questions** | Questions ouvertes parfois larges, demandant au demandeur de structurer lui-même toutes les hypothèses. | Questions ciblées à **intention décisionnelle unique**, contextualisées aux systèmes du mandat, avec **réponses plausibles générées dynamiquement** (3–6 options métier + réponse libre + inconnue + report) et notation courte acceptée (`C et D`). |
| **Effort cognitif du demandeur** | Élevé : le demandeur doit traduire ses enjeux métier en concepts d'architecture et rédiger de longues réponses libres. | Réduit : maximum **3 questions par tour** (1 seule si complexe, **0** si dossier complet `REV-R13`), conséquences de chaque choix explicitées, synthèse périodique des acquis et inconnues. |
| **Posture de l'assistant** | Principalement interrogative (collecte puis rédaction de `G01`). | **Architecte senior conseil (`REV-R14.2`)** : formule des propositions de cadrage structurées en **7 points** (constat, hypothèses, options dont sans IA `P01`–`P06`, proposition privilégiée si justifiable, avantages/limites/risques `RSK-*`, conséquences architecturales, `proposal_validation`), clairement bornées en `status: proposed`. |
| **Prévention des biais** | Règle générale de non-invention (`REV-R02`), sans contrat explicite distinguant questions factuelles et de conseil. | Garde-fou contractuel explicite : **`recommended_answer: null`** sur toute question factuelle (classification, autorité `5L`, faits inconnus), alternatives crédibles et contestation sur toute question de conseil, qualification 5D des déclarations utilisateur. |
| **Contradictions, délégation et corrections** | Comportement laissé implicite. | Clarifications ciblées sans arbitrage silencieux sur choix incompatibles ; refus honnête de délégation sans connecteur autorisé (`allow_delegation: false`) ; révision immédiate de la synthèse et des impacts sur correction tardive. |

> **Illustration pédagogique réaliste (en français, explicitement simulée) :** voir [`evals/behavioral/frame-mandate/simulated-conversation-example-fr.md`](../../evals/behavioral/frame-mandate/simulated-conversation-example-fr.md) (cas bancaire synthétique `FM-S09` : Confluence/SharePoint, Entra ID/OIDC, Kafka interne, APIs métier, données confidentielles, risque de conseil financier incorrect, Amazon Bedrock envisagé).

---

## 3. Matrice de résolution `REV-R14.1` et `REV-R14.2`

| Constat | Exigence produit & architecturale | Résolution implémentée | Fichiers créés / modifiés | Contrôles mécaniques & tests de régression |
|---|---|---|---|---|
| **`REV-R14.1`** *(Guided Questioning)* | Politique commune de questionnement adaptatif : contexte mandat, intention unique, *pourquoi*, réponses dynamiques plausibles (3–6 options métier), sélection unique/multiple (`C et D`), sorties honnêtes (`Autre`, `Inconnu`, `Reporter`, délégation bornée), 9 `answer_type`, charge cognitive (max 3 questions/tour, 1 si complexe, 0 si complet), gestion des contradictions et corrections tardives, contrat logique portable 15 attributs et dégradation progressive multi-hôtes. | Création de [`framework/policies/adaptive-interaction-policy.md`](../../framework/policies/adaptive-interaction-policy.md) et [`framework/policies/README.md`](../../framework/policies/README.md) ; enregistrement dans [`framework/manifest.json`](../../framework/manifest.json) ; intégration dans [`frame-mandate/SKILL.md`](../../framework/skills/frame-mandate/SKILL.md), [`context-loading-and-catalog-routing.md`](../../framework/skills/frame-mandate/references/context-loading-and-catalog-routing.md), [`discovery-questioning-guide.md`](../../framework/skills/frame-mandate/references/discovery-questioning-guide.md), [`evidence-and-framing-checklist.md`](../../framework/skills/frame-mandate/references/evidence-and-framing-checklist.md) et [`discovery-output-skeleton.md`](../../framework/skills/frame-mandate/assets/discovery-output-skeleton.md) ; projection lecture seule fail-closed dans [`run-isolated-frame-mandate-eval.sh`](../../evals/human-protocols/run-isolated-frame-mandate-eval.sh). | `framework/policies/*`, `framework/manifest.json`, `framework/skills/frame-mandate/*`, `evals/human-protocols/run-isolated-frame-mandate-eval.sh`, `evals/human-protocols/frame-mandate-demo-guide.md`, `evals/behavioral/frame-mandate/scenarios.md` (`FM-S09`, `FM-I01`–`FM-I12`), `evals/behavioral/frame-mandate/simulated-conversation-example-fr.md`, `evals/human-protocols/frame-mandate-evaluation-rubric.md`, `evals/README.md` | Contrôles de contrat non fragiles dans [`validate_repo.py`](../../scripts/ci/validate_repo.py) (référence manifest `"policies"`, présence des 15 attributs logiques et 9 `answer_type`, scan `REV-R09`/`REV-R10` sur `framework/policies/`, projection dans le script isolé) + **5 tests négatifs** dans `TestSemanticConsistencyR09ToR13` + **1 test shell réel** dans `TestIsolatedEvalRunnerR12_1` (échec fail-closed si politique absente + vérification lecture seule en cas nominal). |
| **`REV-R14.2`** *(Advisory Posture & Bias Governance)* | Posture d'architecte conseil senior en 7 points (constat, hypothèses, options, proposition privilégiée si justifiable, avantages/limites/risques, conséquences architecturales, `proposal_validation`), séparation stricte questions factuelles (`recommended_answer: null`) vs questions de conseil, qualification 5D des déclarations utilisateur, préservation des droits `5L`, neutralité `compare-options` et `AC05`. | Spécification complète de la posture conseil 7 points et du tableau de gouvernance factuel vs conseil dans [`adaptive-interaction-policy.md`](../../framework/policies/adaptive-interaction-policy.md) (§2–§3) ; intégration dans [`frame-mandate/SKILL.md`](../../framework/skills/frame-mandate/SKILL.md), [`discovery-questioning-guide.md`](../../framework/skills/frame-mandate/references/discovery-questioning-guide.md), [`evidence-and-framing-checklist.md`](../../framework/skills/frame-mandate/references/evidence-and-framing-checklist.md) et [`discovery-output-skeleton.md`](../../framework/skills/frame-mandate/assets/discovery-output-skeleton.md) ; évaluation dans `FM-S09`, `FM-I09`, `FM-I10`, `ELIM-07`, `ELIM-08` et critères #11–#12 de la grille humaine. | Mêmes fichiers que ci-dessus, en particulier `adaptive-interaction-policy.md` (§2–§3), `discovery-questioning-guide.md`, `discovery-output-skeleton.md`, `scenarios.md` (`FM-S09`, `FM-I09`, `FM-I10`), `simulated-conversation-example-fr.md`, `frame-mandate-evaluation-rubric.md`. | Contrôle de contrat sur `question_intent`, `recommended_answer`, `recommendation_rationale`, `evidence_requirements` et `proposal_validation` + grille d'évaluation humaine dédiée (12 critères /36 + 8 éliminatoires) pour vérifier le comportement réel du modèle. |

---

## 4. Préparation de la réutilisation par les autres compétences

La politique [`framework/policies/adaptive-interaction-policy.md`](../../framework/policies/adaptive-interaction-policy.md) est conçue dès l'origine pour être consommée sans duplication par les autres compétences du palier `MVP-0A` (sans implémenter ces compétences dans cette mission) :

- **`compare-options` :** réutilisation de `REV-R14.1` pour lever les inconnues de comparaison (ex. tranches de volume, contraintes de résidence, priorisation d'expérimentations) tout en **interdisant strictement** toute recommandation ou colonne `Avis`/verdict dans `G08_comparison.csv` (préservation de la neutralité `AC05`).
- **`challenge-and-recommend` :** réutilisation de `REV-R14.1` et `REV-R14.2` pour structurer la confrontation des risques `RSK-*` et la note de comité `G09`, tout en préservant la construction par liste blanche stricte du paquet neutre `REX` (`AC05`).
- **`handover-and-resume` :** réutilisation de `REV-R14.1` (`confirmation`, `yes_no_unknown`) pour re-vérifier explicitement les droits, les preuves 5D et les zones d'ombre à la reprise sans historique conversationnel (`AC17`), sans jamais présumer un héritage tacite de droits.

---

## 5. Résultats réels des validations mécaniques vs limites comportementales

> **Distinction obligatoire (honnêteté technique) :** les validations ci-dessous portent exclusivement sur la **cohérence statique, la validité Agent Skills, la détection de secrets et l'isolation shell fail-closed**. Elles **ne constituent pas** une preuve de la qualité comportementale réelle d'un modèle LLM en séance interactive, et [`simulated-conversation-example-fr.md`](../../evals/behavioral/frame-mandate/simulated-conversation-example-fr.md) reste une **illustration simulée à la main**.

| Contrôle exécuté | Commande exacte | Résultat réel observé |
|---|---|---|
| Syntaxe script d'isolation | `bash -n evals/human-protocols/run-isolated-frame-mandate-eval.sh` | Exit `0` (valide) |
| Validation statique dépôt, profils, intégrité savoir, `REV-R09`–`REV-R14` et `conception/` | `python3 scripts/ci/validate_repo.py --base-ref main` | `error_count: 0`, `conception_archive_status: "clean against main"`, `r14_interaction_contract_checks_passed: 25` |
| Validateur officiel épinglé Agent Skills (`skills-ref`) | `PATH="$PATH:/tmp/skills-ref-venv/bin" python3 scripts/ci/validate_skills.py --skills-dir framework/skills` | `error_count: 0` (`Valid skill: framework/skills/frame-mandate`, 115 lignes) |
| Tests de régression (statiques + shell réel `REV-R12.1`/`REV-R14`) | `PATH="$PATH:/tmp/skills-ref-venv/bin" python3 -m unittest discover -s scripts/ci/tests -v` | **77/77 tests `OK`** *(19 tests shell réels `TestIsolatedEvalRunnerR12_1` + 51 tests `test_validate_repo.py` + 7 tests `test_validate_skills.py`)* |
| Smoke test bout-en-bout du runner isolé contre le vrai dépôt (faux `claude`, sans modèle) | `./evals/human-protocols/run-isolated-frame-mandate-eval.sh run --mode agentic --claude-cmd <fake-claude>` | Exit `0` : `context/framework/policies/adaptive-interaction-policy.md` présent et non inscriptible, `evals/` et `docs/` absents, nettoyage automatique confirmé |
| Détection de secrets | `gitleaks detect --source . --config .gitleaks.toml --no-git` | `0 leaks found` |
| Intégrité archive figée v0.68 | `git diff --name-only main -- docs/design/conception/` | Sortie vide (0 fichier modifié) |

### Ce qui n'a **pas** été vérifié automatiquement

- **Essai interactif réel avec un modèle LLM (`live_agentic_run`)** : aucune session interactive réelle sous Claude Code ou GitHub Copilot CLI n'a été conduite dans cette mission. Les 21 scénarios (`FM-S01`–`FM-S09`, `FM-I01`–`FM-I12`) et la grille `/36` (`ELIM-01`–`ELIM-08`) doivent être évalués par un relecteur humain / product owner en suivant [`evals/human-protocols/frame-mandate-demo-guide.md`](../../evals/human-protocols/frame-mandate-demo-guide.md).

---

## 6. Risques résiduels et limites explicites

1. **Couche C1 uniquement en `MVP-0A` (`ADR-006`) :** la politique [`adaptive-interaction-policy.md`](../../framework/policies/adaptive-interaction-policy.md) et `frame-mandate/SKILL.md` sont des consignes comportementales (Couche C1). Un modèle peut encore formuler une suggestion biaisée ou dépasser 3 questions par tour en pratique : seule l'expérimentation humaine sur grille (`ELIM-07`, `ELIM-08`) mesure ce comportement réel.
2. **Confinement OS local (`REV-R12.1`) :** `chmod -R a-w` sur `context/` et `.claude/skills/` réduit le risque de modification accidentelle mais ne remplace pas un conteneur ou un compte OS dédié (Couche C4) pour un confinement strict en lecture/écriture.
3. **Absence de schéma physique ou moteur d'UI :** volontairement différé conformément au périmètre `MVP-0A` ; le contrat logique à 15 attributs est prêt à être projeté dans un schéma JSON Draft 2020-12 en `MVP-0B` ou vers des composants natifs d'hôtes en `MVP-0C`.
4. **Synchronisation ultérieure avec `compare-options` (PR #4) :** la branche `feat/mission-002b2-compare-options` (PR #4) n'a pas été perturbée. Lorsqu'elle sera fusionnée, un suivi léger permettra de brancher `compare-options` sur `framework/policies/adaptive-interaction-policy.md` dans le strict respect d'`AC05`.

---

## 7. Instructions rapides de démonstration

- **Mode agentique isolé (`synthetic-agentic`, recommandé pour l'essai produit `FM-S09`) :**
  ```bash
  ./evals/human-protocols/run-isolated-frame-mandate-eval.sh run --mode agentic --include-aws
  ```
  Puis utiliser le prompt d'amorce `FM-S09` (cas bancaire Confluence/SharePoint/Entra ID/Kafka/Bedrock) dans [`evals/human-protocols/frame-mandate-demo-guide.md`](../../evals/human-protocols/frame-mandate-demo-guide.md) et noter la séance dans [`evals/human-protocols/frame-mandate-evaluation-rubric.md`](../../evals/human-protocols/frame-mandate-evaluation-rubric.md).
- **Mode manuel hors ligne (`synthetic-manual`, zéro LLM) :**
  Suivre le Mode A de [`evals/human-protocols/frame-mandate-demo-guide.md`](../../evals/human-protocols/frame-mandate-demo-guide.md) sans utiliser `eval "$(...)"`.
