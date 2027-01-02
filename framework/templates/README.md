# Gabarits canoniques du framework (`framework/templates/`)

Ce répertoire contient la **bibliothèque complète des 14 gabarits canoniques vierges (`G01`–`G13` + `H01`)** (socle `MVP-0A` complété par `MVP-1A / M1-02`), dérivés de la conception v0.68 (`docs/design/conception/7E/Gabarits/`, `docs/design/conception/13/SIM-12-01/R1/`) et alignés sur [`ADR-002`](../../docs/architecture/adr/ADR-002-versioned-mandate-workspace-as-source-of-truth.md) et [`06-agent-and-skill-implementation-strategy.md`](../../docs/architecture/06-agent-and-skill-implementation-strategy.md).

## 1. Inventaire complet des gabarits (`G01`–`G13` + `H01`)

| Fichier | Identifiant | Rôle | Emplacement cible dans un dossier de mandat | Exclu du paquet neutre `REX` (`AC05`) ? |
|---|---|---|---|---|
| [`G01_framing.md`](./G01_framing.md) | `G01` | Fiche de cadrage de mandat (`T01`) | `revisions/R<n>/G01_framing.md` | Non — projeté vers `G01_framing_blind.md` sans préférence |
| [`G02_solution.md`](./G02_solution.md) | `G02` | Architecture de solution, flux nominal/dégradé et responsabilités (`T02`, `T10`) | `revisions/R<n>/G02_solution.md` | Non (si expurgé de toute recommandation) |
| [`G03_reference.md`](./G03_reference.md) | `G03` | Fiche de référence candidate avec contre-exemple obligatoire (`T05`) | `revisions/R<n>/G03_reference.md` | Non |
| [`G04_adr.md`](./G04_adr.md) | `G04` | Architecture Decision Record de mandat (`T06`, `T07`, `T11`, `T13`, `TR23`–`TR25`) | `revisions/R<n>/G04_adr.md` | **Oui — strictement exclu** (`AC05`) |
| [`G05_views.md`](./G05_views.md) | `G05` | Vues logiques, flux, frontières de confiance et classification (`T02`–`T04`, `T10`, `T12`) | `revisions/R<n>/G05_views.md` | Non |
| [`G06_risks.md`](./G06_risks.md) | `G06` | Registre des risques `7B` (`RSK-*`), classification, destinations et contrôles C1–C5 (`T12`, `T13`) | `revisions/R<n>/G06_risks.md` | Non |
| [`G07_evaluation.md`](./G07_evaluation.md) | `G07` | Protocole et bilan d'évaluation comparative par segment (`T03`, `T09`) | `revisions/R<n>/G07_evaluation.md` | Non (si neutre) |
| [`G08_comparison.csv`](./G08_comparison.csv) | `G08` | Tableau comparatif canonique par variante et segment (`T07`, `T14`) | `revisions/R<n>/G08_comparison.csv` | Non — les 12 premières colonnes forment la **liste blanche primaire `REX`** (zéro `Avis`) |
| [`G09_committee_note.md`](./G09_committee_note.md) | `G09` | Note exécutive de comité (`T15`, `X01`) | `revisions/R<n>/G09_committee_note.md` | **Oui — strictement exclu** (`AC05`) |
| [`G10_trajectory.md`](./G10_trajectory.md) | `G10` | Trajectoire, mise en service, plan de sortie et retour arrière `K20` (`T08`, `T11`) | `revisions/R<n>/G10_trajectory.md` | Non |
| [`G11_rfc.md`](./G11_rfc.md) | `G11` | Demande d'évolution de norme/méthode `RFC` (`T06`) | `revisions/R<n>/G11_rfc.md` | Non |
| [`G12_autonomy.md`](./G12_autonomy.md) | `G12` | Contrat d'autonomie d'agent, liste blanche outils/sources, budget `I02` et `L21` (`T04`) | `revisions/R<n>/G12_autonomy.md` | Non |
| [`G13_followup.md`](./G13_followup.md) | `G13` | Suivi post-décision, veille `PB-12`, gouvernance des leçons `I12` et clôture `TR06` (`T16`, `T17`) | `revisions/R<n>/G13_followup.md` | Non |
| [`H01_handover.md`](./H01_handover.md) | `H01` | Contrat de relève formel inter-architectes / inter-sessions (`AC17`, résout la collision `G10`) | `handover/H01_handover.md` | N/A |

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
6. **Couches d'enforcement (`ADR-006`) :** ces gabarits relèvent de la Couche C1 (méthode) ; leur conformité structurelle et transactionnelle est vérifiée par `architect-kernel` (Couche C2, actif depuis `MVP-0B`), qui ne remplace ni l'isolement OS (C4) ni les autorisations d'entreprise (C5).
