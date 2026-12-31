# Mission 002A — Matrice de traçabilité, observations (`R01`–`R04`), validation et risques résiduels

**Branche :** `feat/mission-002a-framework-foundations`  
**Périmètre backlog :** exclusivement **`A1-01`**, **`A1-02`**, **`A1-03`** (`MVP-0A` — Incrément Fondation).  
**Date de vérification :** `2026-12-31`  
**Hors périmètre confirmé :** aucun livrable `A2` (`skills/`, `templates/`), aucun livrable `A3` (mandat synthétique E2E / Essai 0), aucun noyau CLI exécutable (`src/architect_kernel/`), aucun adaptateur hôte (`adapters/`), aucun connecteur SI, aucun déploiement AWS, aucune modification de `docs/design/conception/`.

---

## 1. Matrice de traçabilité vers la conception originale (`v0.68`)

| Source originale (`docs/design/conception/`) | Contenu extrait & normalisé | Artefact(s) Mission 002A | Statut |
|---|---|---|---|
| `docs/architecture/12-proposed-agents-md.md` (PR #1) | Promotion des conventions durables, frontières C1–C5 et règles `R01`–`R04` | [`/AGENTS.md`](../../AGENTS.md) | Promu (`A1-01`) |
| `docs/architecture/03-repository-structure.md` & `11-initial-implementation-backlog.md` | Fondations du dépôt, CI statique, détection de secrets, validation individuelle des skills (`R03`), intégrité `conception/` | [`/README.md`](../../README.md), [`/.github/workflows/ci-static.yml`](../../.github/workflows/ci-static.yml), [`/scripts/ci/validate_repo.py`](../../scripts/ci/validate_repo.py), [`/.gitleaks.toml`](../../.gitleaks.toml), [`/.gitignore`](../../.gitignore) | Livré (`A1-01`) |
| `14/Portabilite_14.md` (`14D`) & `docs/architecture/08-testing-and-agent-evaluation-strategy.md` | Profils synthétiques (`synthetic-manual`, `synthetic-agentic`), 5 statuts de contrainte, matrice réseau fine (`R01`), contrat privé `enterprise-approved` | [`/profiles/README.md`](../../profiles/README.md), [`/profiles/examples/synthetic-manual/profile.yaml`](../../profiles/examples/synthetic-manual/profile.yaml), [`/profiles/examples/synthetic-manual/authorities.csv`](../../profiles/examples/synthetic-manual/authorities.csv), [`/profiles/examples/synthetic-agentic/profile.yaml`](../../profiles/examples/synthetic-agentic/profile.yaml), [`/profiles/examples/synthetic-agentic/authorities.csv`](../../profiles/examples/synthetic-agentic/authorities.csv) | Livré (`A1-02`) |
| `7A/Catalogue_Architectures_7A.md`, `7A/Comparatif_Architectures_7A.csv` & `19/Couverture_Architecte_IA_19.md` | 9 principes d'architecture d'entreprise (`EAP-01`–`EAP-09`) + 18 patterns d'architecture normalisés (`P01`–`P18`, 20 attributs chacun, index de routage + 4 modules par famille) | [`/framework/manifest.json`](../../framework/manifest.json), [`/framework/catalogs/README.md`](../../framework/catalogs/README.md), [`/framework/catalogs/enterprise-principles.yaml`](../../framework/catalogs/enterprise-principles.yaml), [`/framework/catalogs/architecture-patterns/index.yaml`](../../framework/catalogs/architecture-patterns/index.yaml) & 4 modules | Livré (`A1-03`) |
| `7B/Catalogue_Risques_7B.csv`, `7B/Guide_Risques_7B.md` & `7B/Risques_par_architecture_7B.csv` | 36 risques et mesures de maîtrise normalisés + matrice pattern → risques prioritaires/complémentaires | [`/framework/catalogs/risks-and-mitigations/index.yaml`](../../framework/catalogs/risks-and-mitigations/index.yaml), [`risks.yaml`](../../framework/catalogs/risks-and-mitigations/risks.yaml), [`pattern-risk-matrix.yaml`](../../framework/catalogs/risks-and-mitigations/pattern-risk-matrix.yaml) | Livré (`A1-03`) |
| `7D/Criteres_Evaluation_7D.csv` & `7D/Methode_Comparaison_7D.md` | 24 critères de comparaison et décision (`M7D-01`–`M7D-24`), règles d'élimination, garde-fou dénominateur nul et règle `R02` | [`/framework/catalogs/evaluation-criteria/criteria.yaml`](../../framework/catalogs/evaluation-criteria/criteria.yaml) | Livré (`A1-03`) |
| `5L/Matrice_RACI_5L.csv`, `5L/Matrice_RACI_5L.md` & `5L/Gouvernance_Decisions_5L.md` | 28 actes d'autorité et droits de décision (`L01`–`L28`), niveaux d'autonomie `PB-05`, règles de dérogation (`L23`/`L24`) | [`/framework/catalogs/authorities/decision-rights.yaml`](../../framework/catalogs/authorities/decision-rights.yaml) | Livré (`A1-03`) |
| `7F/Gouvernance_Connaissances_7F.md`, `7F/Sources_Veille_7F.csv` & `7F/Dependances_AWS_7F.csv` | Gouvernance du savoir (cycle en 6 étapes, 17 sources `WCH-01`–`WCH-17` résolvant la collision `S*`, règle de non-migration automatique) et guide de maintenance | [`/framework/catalogs/knowledge-governance.yaml`](../../framework/catalogs/knowledge-governance.yaml), [`/framework/KNOWLEDGE_MAINTENANCE.md`](../../framework/KNOWLEDGE_MAINTENANCE.md) | Livré (`A1-03`) |
| `7C/Revue_AWS_7C.md`, `7C/Matrice_AWS_7C.csv` & `10/Controles_AWS_10C.csv` + documentation officielle AWS (`docs.aws.amazon.com`) | Pack optionnel AWS (`loaded_by_default: false`, réserve `F10`) : Well-Architected (`2026-11-16`), GenAI Lens (`2025-11-19`), Agentic AI Lens (`2026-06-10`), 17 contrôles `C10-01`–`C10-17`, Bedrock (cycle de vie, RAG, AgentCore, Guardrails, Cross-Region/Canada, CloudWatch, Prompt Caching, quotas & résilience) | [`/providers/aws/manifest.json`](../../providers/aws/manifest.json), [`README.md`](../../providers/aws/README.md), [`framework-and-lenses.yaml`](../../providers/aws/well-architected/framework-and-lenses.yaml), [`applicability-controls-10c.yaml`](../../providers/aws/well-architected/applicability-controls-10c.yaml), [`model-selection-and-lifecycle.yaml`](../../providers/aws/bedrock/model-selection-and-lifecycle.yaml), [`rag-and-agentic-architectures.yaml`](../../providers/aws/bedrock/rag-and-agentic-architectures.yaml), [`security-eval-cost-resilience.yaml`](../../providers/aws/bedrock/security-eval-cost-resilience.yaml) | Livré (`A1-03`) |
| `19/Couverture_Architecte_IA_19.md`, `19/Matrice_Mandats_19J.csv`, `21/Ingenierie_Agentique_21.md`, `22/Strategie_Reutilisation_22.md` (vidéo `DCLIByl1H8I`) | Préservation structurée des 12 repères méthodologiques (`Ch. 1, 3, 13, 20, 22, 23, 30, 36, 37, 48, 49, 50`) **sans embarquer la transcription originale** | [`/providers/aws/references/methodological-video-guidance.yaml`](../../providers/aws/references/methodological-video-guidance.yaml) | Livré (`A1-03`) |

---

## 2. Traitement explicite des observations de revue (`R01`–`R04`)

| ID | Observation | Traitement dans Mission 002A | Où c'est consigné / appliqué | Statut |
|---|---|---|---|---|
| **`R01`** | Ambiguïté d'accès réseau dans `synthetic-agentic`. | Levée par une politique explicite en **5 axes indépendants** (`local_deterministic_execution`, `approved_model_inference_destinations`, `enterprise_system_connectivity`, `web_access`, `arbitrary_external_tool_execution`). Dans `synthetic-agentic`, `web_access`, `enterprise_system_connectivity` et `arbitrary_external_tool_execution` sont `forbidden` ; seules les destinations d'inférence modèle explicitement épinglées sont autorisées sur données synthétiques. Vérifié automatiquement par `validate_repo.py` (`validate_profiles_r01`). | [`/profiles/README.md`](../../profiles/README.md), [`/profiles/examples/synthetic-agentic/profile.yaml`](../../profiles/examples/synthetic-agentic/profile.yaml), [`/scripts/ci/validate_repo.py`](../../scripts/ci/validate_repo.py), [`/AGENTS.md`](../../AGENTS.md) | **Résolu (`A1-01`/`A1-02`)** |
| **`R02`** | `measurement_date` et `evidence_ref` absents des CSV `G08` historiques ne doivent jamais conduire à inventer des valeurs. | Règle explicite inscrite dans `AGENTS.md` (§2.4) et dans le catalogue `criteria.yaml` (`r02_non_invention_rule`) : tout champ manquant dans une source historique demeure `unknown` ou `absent` ; interdiction stricte d'interpolation ou de reconstruction rétroactive. Sera également encodée dans les gabarits `A2`, la fixture `SIM-12-01` (`A3`) et les schémas `MVP-0B`. | [`/AGENTS.md`](../../AGENTS.md), [`/framework/catalogs/evaluation-criteria/criteria.yaml`](../../framework/catalogs/evaluation-criteria/criteria.yaml) | **Consigné (`A1`) · Contrôle schéma prévu `MVP-0B`** |
| **`R03`** | `skills-ref validate` doit s'exécuter individuellement par répertoire de compétence (et non via un glob unique) tout en gérant proprement l'absence de skills en `A1`. | Implémenté dans `scripts/ci/validate_repo.py` (boucle individuelle par sous-répertoire contenant `SKILL.md` ; retour propre `no_skills_directory` sans erreur en `A1`) et dans le job dédié `validate-agent-skills` de `.github/workflows/ci-static.yml` (`for skill_md in framework/skills/*/SKILL.md; do skills-ref validate "$(dirname "$skill_md")"; done`). | [`/.github/workflows/ci-static.yml`](../../.github/workflows/ci-static.yml), [`/scripts/ci/validate_repo.py`](../../scripts/ci/validate_repo.py), [`/AGENTS.md`](../../AGENTS.md) | **Résolu (`A1-01`) · Test réel avec skills prévu en `A2`** |
| **`R04`** | Les conflits Git distribués ne doivent pas être présumés garantis par le mécanisme de verrou local (`MVP-0B`). | Explicitement consigné dans `AGENTS.md` (§3.3) et dans les risques résiduels ci-dessous pour **`MVP-0B`** : le verrou `.locks/publish.lock` et le CAS local `TR26` ne protègent qu'un dépôt local ; la concurrence Git distribuée exige en `MVP-0B` des branches protégées, l'interdiction d'auto-merge sur `HEAD.json` et une procédure de réconciliation explicite CLI/humaine. | [`/AGENTS.md`](../../AGENTS.md), présent document (§4), [`ADR-002`](adr/ADR-002-versioned-mandate-workspace-as-source-of-truth.md) | **Enregistré pour `MVP-0B`** |

---

## 3. Résultats réels des vérifications statiques locales

### Commandes exécutées localement (environnement Linux, Python 3.12, `PyYAML 6.0.3`, `gitleaks`)

1. **Validation statique du dépôt (`python3 scripts/ci/validate_repo.py --base-ref main`)** :
   - **Code de sortie :** `0`
   - **Fichiers Markdown vérifiés :** `28` (incluant le présent document après réexécution finale)
   - **Liens relatifs cassés :** `0`
   - **Références `docs/design/conception/` manquantes :** `0`
   - **Fichiers structurés valides :** `2` JSON, `20` YAML, `2` CSV UTF-8 sans BOM
   - **Patterns d'architecture vérifiés :** `18 / 18` (`P01`–`P18`) comportant tous les 20 attributs requis
   - **Profils `R01` vérifiés :** `2 / 2` (`synthetic-manual`, `synthetic-agentic`)
   - **Skills `R03` :** `0` répertoire présent (`no_skills_directory (expected in A1 foundation increment)`) — géré proprement sans faux échec
   - **Intégrité `docs/design/conception/` :** `clean against main` (`0` fichier modifié)
2. **Détection de secrets (`gitleaks detect --source . --config .gitleaks.toml --no-git`)** :
   - **Code de sortie :** `0` — `no leaks found`
3. **Vérification croisée de cohérence & neutralité fournisseur (script Python local)** :
   - **Code de sortie :** `0` — `18` patterns (`P01`–`P18`), `36` risques (`7B`), `24` critères (`M7D-01`–`M7D-24`), `28` actes (`L01`–`L28`), `17` contrôles AWS (`C10-01`–`C10-17`), workflow YAML `.github/workflows/ci-static.yml` valide, **`0` fuite de terminologie AWS dans les 11 fichiers YAML neutres de `framework/catalogs/`**.

### Ce qui n'a PAS été exécuté localement (honnêteté technique)
- L'exécution distante du workflow GitHub Actions sur les runners GitHub sera déclenchée à l'ouverture de la Pull Request.
- `skills-ref validate` n'a pas été exécuté contre un vrai répertoire `SKILL.md` car aucun skill n'est encore livré en `A1` (prévu en `A2-02`) et l'outil `skills-ref` n'est pas préinstallé localement (installé dynamiquement par la CI dès que `framework/skills/*/SKILL.md` existe).
- Les requêtes HTTP directes (`webfetch`) vers `docs.aws.amazon.com` ont renvoyé `HTTP 403` dans l'environnement local ; la vérification des documentations officielles AWS a donc été conduite le `2026-12-31` par recherche ciblée sur le domaine officiel `docs.aws.amazon.com` (consigné dans `providers/aws/manifest.json`).

---

## 4. Écarts résiduels, incertitudes et risques ouverts

1. **Aucune garantie déterministe (Couche C2) active en `MVP-0A` :** `scripts/ci/validate_repo.py` contrôle uniquement l'hygiène statique du dépôt. Les contrôles métier sur mandats (`AC01`–`AC22`), schémas JSON Schema 2020-12, modèle d'état des preuves en 5 dimensions, liste blanche `REX` (`AC05`) et publication transactionnelle `HEAD.json` (`TR26`) restent à implémenter en **`MVP-0B`**.
2. **Concurrence Git distribuée (`R04`) :** non garantie par un verrou local ; devra faire l'objet de règles de dépôt (branches protégées, interdiction d'auto-merge sur `HEAD.json`) et d'une procédure de réconciliation explicite en **`MVP-0B`**.
3. **Absence de compétences et gabarits exécutables :** volontairement hors périmètre de Mission 002A ; à livrer en **`A2`** (`framework/skills/`, `framework/templates/`) puis à évaluer qualitativement en **`A3`** (mandat synthétique E2E).
4. **Réserve `F10` sur `providers/aws/` :** les faits AWS vérifiés le `2026-12-31` proviennent de la documentation publique ; ils ne prouvent ni les quotas réels, ni le statut GA définitif de fonctionnalités en Preview (`originIdentity` d'AgentCore), ni la disponibilité exacte d'un modèle dans `ca-central-1` / `ca-west-1` pour un compte client, ni la conformité réglementaire (ex. BSIF).
5. **Profil `enterprise-approved` hors dépôt public :** documenté dans `profiles/README.md`, à instancier exclusivement dans un dépôt privé d'entreprise en **`MVP-1C`** après liaison des délégations réelles `L01`–`L28` et validation Sécurité/Conformité.
