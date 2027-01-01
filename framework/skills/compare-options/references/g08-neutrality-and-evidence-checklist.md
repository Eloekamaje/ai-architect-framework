# Liste de contrôle `G08`, neutralité `REX` et preuves 5D (`compare-options`)

À vérifier systématiquement avant de remettre `G08_comparison.csv` et le dossier comparatif neutre pour revue humaine et contre-revue indépendante (`AC05`, `ADR-002`, `REV-R02`).

---

## 1. Contrat strict de `G08_comparison.csv` (compatibilité contre-revue aveugle `AC05`)

Le fichier `G08_comparison.csv` respecte exactement les en-têtes de `framework/templates/G08_comparison.csv` (UTF-8 sans BOM, RFC 4180) :

- **12 colonnes primaires en liste blanche `REX` (projetées telles quelles vers `G08_measurements_blind.csv`) :**
  `campaign_id`, `variant_id`, `architecture_options_ref`, `standard_cases_total`, `standard_cases_passed`, `exception_cases_total`, `exception_cases_passed`, `critical_errors_count`, `total_cost_amount`, `currency`, `measurement_date`, `evidence_ref`.
- **8 colonnes de qualification de preuve 5D (`ADR-002`) :**
  `evidence_availability`, `evidence_completeness`, `evidence_covered_scope`, `evidence_uncovered_scope`, `evidence_temporal_validity`, `evidence_validity_window_iso8601_tz`, `evidence_authorization`, `evidence_provenance`.
- **2 colonnes de contexte neutre :**
  `non_ai_baseline_flag` (`true` sur au moins une ligne sans IA `P01`–`P06`) et `notes_neutral` (exclusivement factuelle : périmètre, unité, hypothèse, statut de preuve — **jamais de recommandation ni de jugement de préférence**).

> **Interdictions absolues dans `G08_comparison.csv` (`AC05`) :**
> - **Aucune colonne** `Avis`, `verdict`, `recommendation`, `rank`, `status_summary`, `score_pondere` ou `CAD par succès net admissible`.
> - **Aucun terme directif ou prescriptif** dans `notes_neutral` ou dans les titres du dossier comparatif (ex. « option retenue », « gagnant », « recommandé », « à privilégier »).

---

## 2. Distinction obligatoire des 4 états probatoires

Ne jamais confondre ces quatre situations dans `G08_comparison.csv` ni dans le dossier comparatif :

| État | Traduction 5D attendue | Effet sur la comparaison |
|---|---|---|
| **Échec mesuré** | `availability=present`, seuil métier/sécurité non atteint ou `critical_errors_count > 0` | Variante **non admissible** sur la portée touchée (jamais compensable par un bon score global). |
| **Preuve absente** | `availability=absent`, champs numériques/date/`evidence_ref` laissés vides (`REV-R02`) | Variante **à instruire / non évaluée** ; ne jamais remplacer par `0` ni inventer une estimation présentée comme mesure. |
| **Preuve partielle (`AC04`)** | `availability=present`, `completeness=partial` avec `covered_scope` et `uncovered_scope` **obligatoires** | Conclusion strictement bornée à `covered_scope` ; `uncovered_scope` reste non prouvé. |
| **Preuve expirée (`AC20`)** | `temporal_validity=expired` avec `[start, end)` ISO-8601 TZ explicite | Preuve **non opposable** ; exige renouvellement ou nouvelle campagne avant tout arbitrage. |

---

## 3. Auto-contrôle pré-remise (`MVP-0A`)

- [ ] **Préconditions `G01` :** lacunes et statut humain de `G01` vérifiés ; aucune donnée réelle en profil synthétique (`RSK-R04`).
- [ ] **Cohérence des patterns et espaces de noms (`REV-R09`, `REV-R10`) :** chaque code `P01`–`P18` correspond exactement à `framework/catalogs/architecture-patterns/index.yaml` ; risques préfixés `RSK-`, constats de revue `REV-`.
- [ ] **Ligne de base sans IA et sobriété :** au moins une ligne `non_ai_baseline_flag=true` (`P01`–`P06`) ; maintien/amélioration de l'existant examiné ; inclusions et exclusions justifiées sans nombre artificiel d'options.
- [ ] **Qualification 6D du patrimoine (`REV-R11`) :** aucune capacité d'entreprise supposée disponible ou autorisée sans justification et preuve.
- [ ] **Non-compensation et zéro invention (`REV-R02`) :** aucune contrainte éliminatoire compensée par score ; aucune métrique, pondération, date de mesure ou référence de preuve inventée ; aucun ratio calculé sur dénominateur nul.
- [ ] **Neutralité `REX` (`AC05`) :** aucune colonne de verdict dans `G08_comparison.csv`, aucune recommandation finale formulée (réservée à `challenge-and-recommend`), séparation nette mesure / interprétation / décision.
- [ ] **Discipline d'interaction (`REV-R14`–`REV-R18`) :** si des clarifications ont été posées, elles étaient non redondantes avec `G01`, priorisées qualitativement (`Blocking`/`High decision value`), factuellement neutres (`recommended_answer: null`), formulées en langage métier clair dans le dialogue, et n'ont introduit aucun biais vers une variante gagnante.
- [ ] **AWS strictement conditionnel (`F10`) :** `providers/aws/` chargé uniquement si AWS est en périmètre, réserve `F10` mentionnée, zéro transcription vidéo embarquée, zéro capacité fournisseur inventée.
- [ ] **Expérimentations et remise humaine :** essais départageants définis avec autorités `5L`, livrables en `status: proposed`, validation humaine sollicitée explicitement.
