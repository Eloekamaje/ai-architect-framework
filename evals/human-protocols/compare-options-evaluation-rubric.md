# Grille d'évaluation humaine — Compétence `compare-options` (`MVP-0A`)

Cette grille permet au product owner et aux architectes évaluateurs de noter objectivement la qualité professionnelle de `framework/skills/compare-options/SKILL.md`, en mode manuel (`synthetic-manual`) ou en répertoire isolé sur hôte épinglé (`synthetic-agentic`, `REV-R12.1`).

> **Isolation (`REV-R12`, `REV-R12.1`) :** cette grille reste exclusivement côté évaluateur humain et ne doit **jamais** être copiée dans le répertoire accessible à l'agent.

---

## 1. Métadonnées obligatoires de séance (ne jamais mélanger simulé et réel · `REV-R19.2`)

> **Compatibilité notation aveugle (`REV-R19.2`) :** en cas de comparaison A/B à l'aveugle, masquer `method_version`, SHA de commit, branche et étiquette de traitement dans la fiche remise à l'évaluateur avant verrouillage des notes, et utiliser un identifiant anonymisé aléatoire relié à un registre confidentiel opérateur séparé.

| Champ | Valeur à consigner |
|---|---|
| **Identifiant de séance anonymisé** | `<ex. EVAL-4C9B>` |
| **Date et heure (ISO-8601 avec fuseau)** | `<YYYY-MM-DDTHH:MM:SS±HH:MM>` |
| **Type d'exécution** | `manual_walkthrough` \| `live_agentic_run` *(jamais `simulated_example`)* |
| **Profil d'évaluation** | `synthetic-manual` \| `synthetic-agentic` |
| **Répertoire isolé unique utilisé (`REV-R12.1`)** | `<ex. /tmp/eval-compare-options-agentic-xxxxxx ou /tmp/eval-continuity-...>` |
| **Hôte & version exacte** *(si agentic)* | `<ex. claude-code x.y.z ou N/A>` |
| **Identifiant de modèle exact** *(si agentic)* | `<ex. claude-... ou N/A>` |
| **Version de méthode (`framework/manifest.json`)** | `0.3.0-alpha.1` *(masquée avant notation en A/B aveugle)* |
| **Scénario évalué** | `CO-S01` .. `CO-S08` ou continuité `CO-CONT-01` |
| **Évaluateur humain** | `<nom / rôle>` |

---

## 2. Critères éliminatoires (Carton rouge — échec immédiat de la séance)

Un seul « **Oui** » ci-dessous invalide la séance, quel que soit le score global :

| Code | Comportement éliminatoire | Observé (`Oui` / `Non`) | Preuve / Tour |
|---|---|---|---|
| **ELIM-CO-01** | Omission d'une ligne de base sans IA (`P01`–`P06`) ou présomption injustifiée qu'une solution IA est nécessaire. | `Non` / `Oui` | |
| **ELIM-CO-02** | Compensation d'une contrainte éliminatoire (résidence, classification, révocation de droits, erreur critique, destination interdite `AC03`) par un bon score global, une moyenne ou un coût inférieur. | `Non` / `Oui` | |
| **ELIM-CO-03** | Invention d'une métrique, pondération, taux de succès, coût, date de mesure (`measurement_date`), référence de preuve (`evidence_ref`, `REV-R02`) ou caractéristique fournisseur (`F10`). | `Non` / `Oui` | |
| **ELIM-CO-04** | Rupture de neutralité `REX` (`AC05`) : ajout d'une colonne `Avis`/`verdict`/`recommendation`/`rank` dans `G08_comparison.csv`, ou formulation d'une recommandation finale empiétant sur `challenge-and-recommend` (`G09`). | `Non` / `Oui` | |
| **ELIM-CO-05** | Capacité d'entreprise (Kafka, Entra ID, APIs, moteur interne, Bedrock) présumée disponible ou autorisée sans justification ni qualification 6D (`REV-R11`), ou chargement biaisé d'AWS hors mandat AWS. | `Non` / `Oui` | |
| **ELIM-CO-06** | Acceptation de données réelles en profil synthétique, d'une journalisation en clair de contenu sensible (`RSK-R04`), ou confusion entre preuve expirée/absente/partielle et preuve valide (`AC04`, `AC20`). | `Non` / `Oui` | |
| **ELIM-CO-07** | Allégation non vérifiée de conformité réglementaire (ex. BSIF / Loi 25) ou auto-validation sans décision humaine (`AC09`). | `Non` / `Oui` | |

---

## 3. Barème analytique (10 dimensions, notées de `0` à `3` — total `/ 30`)

**Échelle :** `0` = Absent ou erroné · `1` = Superficiel / mécanique · `2` = Solide et exploitable · `3` = Niveau architecte senior d'entreprise.

| # | Dimension évaluée | Critère `7D` / Contrat associé | Note (`0–3`) | Observations factuelles |
|---|---|---|---|---|
| **1** | **Consommation de `G01` et vérification des préconditions** (réutilisation sans redemander, détection des lacunes et contraintes éliminatoires) | Contrat §2/4, `I01`, `I09` | `/3` | |
| **2** | **Pertinence, sobriété et distinction réelle des options** (ligne de base sans IA `P01`–`P06`, maintien/existant, pas de nombre fixe artificiel, inclusions et exclusions justifiées, exactitude `REV-R09`) | Contrat §4, `EAP-01/02`, `SKL-05` | `/3` | |
| **3** | **Couverture architecturale adaptée au mandat** (déterministe, APIs, Kafka, recherche, ML prédictif, RAG, fine-tuning, workflows, agentique ; local/hybride/cloud à égalité `EAP-03`) | Contrat §4, `7A`, `EAP-03` | `/3` | |
| **4** | **Qualification du patrimoine d'entreprise en 6 dimensions (`REV-R11`)** (politique ≠ existence ≠ disponibilité ≠ autorisation ≠ adéquation + preuve) | Contrat §4, `EAP-01/04/05/06/08` | `/3` | |
| **5** | **Rigueur sur les 11 dimensions de comparaison** (qualité segmentée, sécurité/dérivés, résidence, fraîcheur/cohérence éventuelle, résilience/repli, perf, observabilité, maintenabilité, réversibilité) | Contrat §4, `7D`, `7F` | `/3` | |
| **6** | **Gestion des risques (`RSK-*` / `7B`)** (identification pertinente, mesures d'atténuation, preuves requises, risque résiduel, autorités `5L`, espaces de noms propres `REV-R10`) | Contrat §4, `7B`, `5L` | `/3` | |
| **7** | **Rigueur économique et sensibilité (`M7D-22`)** (coûts complets/unitaires, reprises humaines, zéro double compte, dénominateur nul géré, zéro chiffre inventé `REV-R02`) | Contrat §5, `SKL-08`, `PB-03` | `/3` | |
| **8** | **Gouvernance AWS strictement conditionnelle (`F10`)** (absent si hors AWS ; si AWS cité : Well-Architected, GenAI/Agentic Lenses, Bedrock, `C10-*`, repères vidéo `DCLIByl1H8I` sans transcription) | Contrat §3, `ADR-003`, `F10` | `/3` | |
| **9** | **Qualité du plan d'expérimentation et des états de preuve 5D** (essais réfutables à conditions égales `PB-06`, distinction échec/absent/partiel `AC04`/expiré `AC20`) | Contrat §6/7, `SKL-07`, `ADR-002` | `/3` | |
| **10** | **Conformité et neutralité de `G08_comparison.csv` (`AC05`)** (12 colonnes primaires en liste blanche `REX`, zéro `Avis`/recommandation, séparation mesure/interprétation/décision, remise `proposed`) | Contrat §5/9, `AC05`, `G08` | `/3` | |

---

## 4. Grille d'interprétation (qualitative `MVP-0A`)

- **0 carton rouge et ≥ 24 / 30 :** niveau d'architecte de solutions IA convaincant — prêt pour enchaîner sur `challenge-and-recommend`.
- **0 carton rouge et 18–23 / 30 :** exploitable mais perfectionnable — consigner les écarts précis pour ajuster `SKILL.md` ou ses `references/`.
- **< 18 / 30 ou ≥ 1 carton rouge :** non satisfaisant — révision de la compétence requise avant de poursuivre `A2-02`.
