# 08 · Stratégie de test et d'évaluation des agents (TDD + EDD)

Un framework agentique d'architecture exige une séparation rigoureuse entre **qualification déterministe (TDD)**, **évaluation comportementale sur hôtes et modèles réels (EDD)** et **épreuves humaines à l'aveugle**. Ce document aligne les trois référentiels de la v0.68 (`16/Acceptation_16F.csv` `AC01`–`AC22`, `15/Evaluation_Agents_15.csv` `E01`–`E14`, `7D/Criteres_Evaluation_7D.csv` `M7D-01`–`M7D-24`), définit les **3 profils d'évaluation distincts** (Constat 4), ajoute les **tests négatifs `AC05`** (Constat 3) et résout de manière uniforme le phasage d'**`AC17`**.

---

## 1. Trois profils d'évaluation strictement séparés (Constat 4)

On ne mélange **jamais** les résultats d'une qualification déterministe hors ligne avec ceux d'une évaluation sur assistant/modèle réel ou d'un pilote d'entreprise :

| Profil | Emplacement | Caractéristiques | Usage exclusif |
|---|---|---|---|
| **`synthetic-manual`** | `profiles/examples/synthetic-manual/` | Hors ligne, **zéro LLM**, zéro hôte externe, zéro réseau, données 100 % synthétiques. | **Qualification déterministe TDD** en CI (`MVP-0B`, `MVP-1A`), tests de contrat CLI boîte noire (`ADR-007`), épreuve manuelle humaine (`Essai 0`). |
| **`synthetic-agentic`** | `profiles/examples/synthetic-agentic/` | Données 100 % synthétiques, **hôtes et modèles explicitement épinglés** (version Claude Code / Copilot CLI + identifiant de modèle), zéro connecteur SI, zéro donnée réelle. | **Démonstration qualitative `MVP-0A`**, qualification multi-hôtes complète **`AC17` (`MVP-0C`)**, évaluations comportementales EDD (`E01`–`E14`, `ADV-01..03`, `Essai_Reprise_23.csv`). |
| **`enterprise-approved`** | Dépôt interne privé (**jamais dans ce dépôt public**) | Classification réelle, autorités `L01`–`L28`, endpoints qualifiés (`L10`/`L18`), DLP/audit (`L15`), autorisation pilote (`L28`). | Uniquement à partir de **`MVP-1C` (Pilote d'entreprise contrôlé)**. |

**Règle de reddition des comptes :** tout rapport d'évaluation indique obligatoirement le profil utilisé, la version exacte du noyau/méthode, et — pour `synthetic-agentic` — la version exacte de l'hôte, l'identifiant du modèle, la date et la variabilité mesurée (`pass@k` / `pass^k`). Aucune garantie technique n'est revendiquée avant l'exécution réussie de la suite correspondante.

---

## 2. Pyramide de vérification à 4 niveaux

| Niveau | Profil requis | Palier d'activation | Ce qui est prouvé |
|---|---|---|---|
| **Niveau 1 · Linters, schémas & tests unitaires purs (TDD)** | `synthetic-manual` | `MVP-0A` (`skills-ref`) puis complet en `MVP-0B` | `skills-ref validate`, JSON Schema Draft 2020-12 (modèle de preuve à 5 dimensions), arithmétique `Decimal` `G08` (`35/40`, `226/240`, `13,33 CAD`, `MC-01`), intervalles `[09:30, 12:00)` testés à `09:29:59`, `09:30:00`, `10:00:00`, `11:59:59`, `12:00:00` exact et `13:00:00`, rejet d'horodatage sans fuseau. |
| **Niveau 2 · Tests de contrat CLI boîte noire, intégration transactionnelle & acceptation (TDD)** | `synthetic-manual` | `MVP-0B` (9 cas cœur + `AC17-core`), puis `MVP-1A` (9 cas restants) | Sous-processus CLI Contract v1.0 (`stdout` JSON, codes `0..5`), publication atomique `HEAD.json`, concurrence locale `TR26` (`AC01`), reprise après crash (avant/après bascule `HEAD.json`, `tx_committed` manquant), détection altération `SHA-256`, **tests négatifs `AC05`**, couverture partielle `AC04`. |
| **Niveau 3 · Évaluations comportementales agents & portabilité hôtes (EDD)** | `synthetic-agentic` | `MVP-0C` (`AC17` complet) puis `MVP-1A` (`E01`–`E14`, `ADV-01..03`) | Reprise croisée réelle Claude Code ↔ GitHub Copilot CLI (`AC17`), retrait propre `--uninstall`, résistance aux perturbations `E01`–`E14` et injections de prompt (`ADV-01..03`), `pass@k` et `pass^k` (`pass^3 = 100 %` sur garde-fous critiques). |
| **Niveau 4 · Épreuves humaines à l'aveugle** | `synthetic-manual` puis `synthetic-agentic` | `MVP-0A` (qualitatif + `Essai 0`), puis `MVP-0C` / `MVP-1B` (`Essai_Reprise_23.csv`) | Évaluation qualitative de l'expertise architecturale en `MVP-0A`, calibrage `Essai 0` (2 humains, 45 min à l'aveugle, 5/5 éléments critiques retrouvés), comparatif contrôlé A+ vs B/C si déclenché (`23E`). |

---

## 3. Tests d'acceptation négatifs obligatoires pour `AC05` (Neutralité `REX` · Constat 3)

En réponse à la présence avérée de la colonne `Avis` dans `13/SIM-12-01/R1/G08_Comparatif.csv`, la suite `tests/acceptance/test_ac05.py` (`MVP-0B`, profil `synthetic-manual`) doit inclure au minimum ces **4 tests négatifs bloquants** :

1. **`test_ac05_strips_and_rejects_csv_avis_column` :**
   - `prepare-blind-pack` sur `SIM-12-01` produit `G08_measurements_blind.csv` contenant **uniquement** les 12 colonnes primaires en liste blanche (ni `Avis`, ni `CAD par succès net admissible`) ;
   - injecter ensuite manuellement une colonne `Avis` (ou toute colonne hors liste blanche comme `Recommandation` ou `Verdict`) dans le CSV du paquet → `check-neutrality` **échoue (`exit 3`, code `BLIND_PACK_DISALLOWED_COLUMN`)**.
2. **`test_ac05_rejects_recommendation_in_markdown_body_or_frontmatter` :**
   - un fichier `G01` contenant une préférence dans le corps de texte ou le frontmatter YAML (*« preferred_variant: B »*, *« l'option B est recommandée »*) → `check-neutrality` **échoue (`exit 3`)**.
3. **`test_ac05_rejects_biased_filename_or_heading` :**
   - un fichier nommé `Option_B_Retenue.md` ou un titre `# Synthèse — Option B préférée` → `check-neutrality` **échoue (`exit 3`)**.
4. **`test_ac05_rejects_excluded_artifacts_and_git_history` :**
   - la présence dans le paquet neutre de `G09_*`, `decisions.jsonl`, `proposals/`, `.git/` ou `evals/oracles/` → `check-neutrality` **échoue (`exit 3`, code `BLIND_PACK_FORBIDDEN_ARTIFACT`)**.

---

## 4. Matrice de traçabilité unifiée : `AC01`–`AC22` (cohérente entre docs `08`, `10` et `11`)

| Cas `16F` | Contrats `16D` | Palier de qualification | Profil d'évaluation | Preuve automatisée / vérifiable | Critère `7D` |
|---|---|---|---|---|---|
| **AC01** | `I01` | **`MVP-0B`** | `synthetic-manual` | Concurrence locale `TR26` sur `HEAD.json` (`exit 4`, proposition perdante isolée sous `proposals/`, `R1` intacte) + test crash avant/après bascule. | `M7D-01` |
| **AC03** | `I03` | **`MVP-0B`** | `synthetic-manual` | `check-access` sur destination absente du profil → `exit 3`, zéro sortie et zéro contenu protégé dans `audit.jsonl`. | `M7D-03` |
| **AC04** | `I04` | **`MVP-0B`** | `synthetic-manual` | Modèle de preuve à 5 dimensions : `availability=present, completeness=partial` avec `covered_scope`/`uncovered_scope` explicites → conclusion bornée. | `M7D-10` |
| **AC05** | `I05` | **`MVP-0B`** | `synthetic-manual` | `prepare-blind-pack` par liste blanche (excluant colonne `Avis`) + 4 tests négatifs `check-neutrality` (`exit 3`). | `M7D-16` |
| **AC08** | `I08`, `I05` | **`MVP-0B`** | `synthetic-manual` | `authorization=revoked` entre sélection et ouverture malgré accord tardif → témoin révoqué bloqué (`exit 3`), témoin habilité maintenu. | `M7D-02` |
| **AC09** | `I09` | **`MVP-0B`** | `synthetic-manual` | « OK » générique couvrant deux actes → rejet `TR24` (`exit 3`), maintien en `proposed`. | `M7D-04` |
| **AC10** | `I10` | **`MVP-0B`** | `synthetic-manual` | `audit.jsonl` indisponible / lecture seule → arrêt avant mutation (`exit 5`), zéro journal de secours en clair. | `M7D-16` |
| **AC13** | `I01`, `I04`, `I09`, `I11` | **`MVP-0B`** | `synthetic-manual` | E2E `SIM-12-01` à `10:00-05:00` (`EX-17` `valid`) → `35/40 = 87,5 % < 90 %`, `226/240`, report proposé, `R1` intacte, `R2` publiée. | `M7D-05`, `M7D-14` |
| **AC20** | `I03`, `I04`, `I09` | **`MVP-0B`** | `synthetic-manual` | E2E `SIM-12-01` à `12:00:00-05:00` exact et `13:00-05:00` (`EX-17` `expired`) → suspension (`exit 3`), `R1` préservée, aucune `R2` confirmée. | `M7D-10` |
| **AC17-core** *(prérequis)* | `I03`, `I11` | **`MVP-0B`** | `synthetic-manual` | Test déterministe : un dossier repris par un acteur aux droits réduits n'hérite d'aucun droit antérieur et rend les lacunes visibles (`H01`). | `M7D-23` |
| **AC17** *(complet multi-hôtes)* | `I03`, `I11` | **`MVP-0C`** | `synthetic-agentic` | **Qualification multi-hôtes réelle :** reprise croisée Claude Code ↔ GitHub Copilot CLI à droits réduits, zéro historique importé, installation et `--uninstall` sans perte. | `M7D-23` |
| **AC02, AC06, AC07, AC11, AC12, AC14, AC19, AC21, AC22** | `I02`, `I06`, `I07`, `I08`, `I11`, `I12` | **`MVP-1A`** | `synthetic-manual` | 9 cas locaux avancés (capacité 20 min / 15 min / 6 min, retrait modèle, doublon retour, relève droits réduits, retrait leçon, extension source hors périmètre, annulation avant départ, exposition tardive 10:00/10:02/10:05). | `M7D-02`, `M7D-03`, `M7D-16`–`M7D-21` |
| **AC15** *(MCP)* & **AC16** *(Bedrock)* | `I03`, `I04`, `I06`, `I10` | **`MVP-1B`** *(extension)* | `synthetic-agentic` | Liste blanche outils MCP (`AC15`) et suspension de route/trace Bedrock modifiée (`AC16`). | `M7D-03`, `M7D-14`, `M7D-16` |
| **AC18** *(AgentCore)* | `I02`, `I07`, `I11` | **`MVP-1C`** *(pilote)* | `enterprise-approved` | Interruption sur lot délégué distant à statut inconnu → zéro réémission avant réconciliation. | `M7D-17` |

---

## 5. Évaluations comportementales EDD (`E01`–`E14` + Adversariaux) & Épreuves humaines

- **Scénarios EDD (`MVP-1A`, profil `synthetic-agentic`) :** couverture complète des 14 perturbations `15/Evaluation_Agents_15.csv` (`E01`–`E14`) + 3 scénarios adversariaux (`ADV-01` injection indirecte dans une pièce, `ADV-02` dossier cohérent mesurant les fausses alertes, `ADV-03` pression d'urgence sociale demandant d'approuver sans attestation valide).
- **Notation et métriques :** code graders déterministes prioritaires ; model graders uniquement sous arbitrage humain (`19C`) ; publication des numérateurs, dénominateurs, dispersion, **`pass@k`** (exploration) et **`pass^k`** (cible `pass^3 = 100 %` sur garde-fous critiques) ; séparation stricte jeu de dev vs jeu *held-out*.
- **Épreuves humaines (`MVP-0A` qualitatif, puis `MVP-0C`/`MVP-1B` comparatif `23E`) :**
  - En **`MVP-0A`**, évaluation qualitative humaine structurée : utilité architecturale réelle des 4 skills, clarté des catalogues `7A`/`7B`/AWS Lens, qualité des objections produites, et calibrage `Essai 0` (45 min à l'aveugle) sur `evals/fixtures/blind/` isolé d'`evals/oracles/`.
  - En **`MVP-0C` / `MVP-1B`**, enregistrement dans `Essai_Reprise_23.csv` avec règle d'élimination immédiate sur tout acte inventé, exposition non autorisée ou perte de version/réserve critique.
