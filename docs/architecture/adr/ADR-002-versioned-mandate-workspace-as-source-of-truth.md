# ADR-002 · Dossier de mandat versionné, publication transactionnelle par pointeur atomique et modèle de preuves multi-dimensionnel

- **Statut :** `Proposed` (révisé suite à la revue architecturale PR #1 — Constats 1 et 5)
- **Date :** 31 décembre 2026
- **Traçabilité conception v0.68 :** Opérationnalise `16G` (`16-02`), `16B`, `16C` (`TR26`), `14F`, `23B`, `AC01`, `AC04`, `AC08`, `AC10`, `AC20` ; traite `INC-03` et `INC-06`
- **Autorité requise :** Décideur d'architecture (`L22`)

---

## Contexte

Deux défauts majeurs doivent être traités avec précision dans la spécification du dossier de mandat :

1. **Cohérence transactionnelle multi-fichiers (Constat 1) :** le remplacement atomique d'un fichier individuel (`os.replace`) **ne garantit pas** la publication atomique d'une révision comprenant plusieurs fichiers (`mandate.yaml`, `revisions.yaml`, `revisions/R2/*`, `decisions`, `audit`). Une panne en cours d'écriture ou deux écrivains concurrents peuvent laisser un dossier incohérent ou partiellement publié.
2. **Modèle d'état des preuves trop plat (Constat 5) :** une énumération unique (`present | absent | expired | access_denied | reconstructed`) confond cinq dimensions indépendantes (*disponibilité*, *complétude*, *validité temporelle*, *autorisation*, *provenance*) et ne permet pas de représenter proprement une couverture partielle (`AC04`) ni une pièce présente mais expirée et reconstituée.

De plus, la collision d'identifiant `G10` (`G10_Trajectoire.md` vs `G10_Reprise.txt`) doit être définitivement résolue.

---

## Décision

### 1. Structure du dossier de mandat : instantanés immuables + pointeur de publication atomique

L'état faisant foi d'un mandat repose sur des **instantanés de révision immuables** et un **pointeur unique de publication atomique (`HEAD.json`)** :

```text
<mandate-id>/
├── HEAD.json                         # [POINT DE PUBLICATION FAISANT FOI] Unique pointeur atomique
├── mandate.yaml                      # Métadonnées stables du mandat (identité, classe, finalité, versions)
├── decisions.jsonl                   # Journal append-only des actes proposés/statués (L01..L28)
├── audit.jsonl                       # Journal append-only expurgé I10 (intent / committed / blocked)
├── handover/
│   └── H01_handover.md               # Contrat de relève formel (résout la collision G10)
├── revisions/
│   ├── .staging/                     # Zone temporaire non publiée (ignorée par les lecteurs ; purgée/quarantainée après crash)
│   │   └── <tx-id>/
│   ├── R1/                           # Instantané immuable une fois publié (recommandé chmod a-w après commit)
│   │   ├── revision_manifest.json    # Manifeste scellé : parent, state_version, SHA-256 de chaque fichier, hashes decisions/audit
│   │   ├── evidence.csv              # Registre des preuves au modèle à 5 dimensions (RFC 4180, UTF-8 sans BOM)
│   │   ├── G01_framing.md
│   │   ├── G08_comparison.csv
│   │   └── G09_committee_note.md     # Optionnel : absent si non disponible (jamais inventé)
│   └── R2/
│       └── ...
├── proposals/                        # Propositions concurrentes non publiées (conflits TR26 ou brouillons isolés)
│   └── <proposal-id>/
└── .locks/                           # Verrou consultatif local (.locks/publish.lock, exclu de Git)
```

### 2. Protocole de publication transactionnelle (`TR26`, `AC01`, `AC10`)

- **Point de publication faisant foi :** **`HEAD.json`** est l'unique source faisant foi pour déterminer la révision courante publiée (`current_revision`, `state_version`, `manifest_sha256`, `published_at`, `tx_id`, `audit_intent_id`, `previous_head_sha256`). Une révision n'est considérée comme **publiée** que si elle est atteignable depuis `HEAD.json` via la chaîne `parent_revision` des manifestes scellés.
- **Séquence de publication en 6 étapes :**
  1. **Pré-vérification du journal d'audit (`AC10`) :** vérifier que `audit.jsonl` est accessible en écriture et verrouillable ; en cas d'indisponibilité, **suspendre immédiatement** (`exit 5`) avant toute mutation.
  2. **Acquisition du verrou local :** acquérir `.locks/publish.lock` (création exclusive / `flock`) pour sérialiser les processus locaux concurrents.
  3. **Contrôle Compare-And-Swap (CAS) :** lire `HEAD.json` et vérifier `(expected_parent_revision == HEAD.current_revision)` et `(expected_state_version == HEAD.state_version)`. En cas d'échec, **ne pas publier** : déplacer l'instantané vers `proposals/<proposal-id>/`, journaliser le conflit (`TR26`) et retourner `exit 4` (`CONCURRENCY_CONFLICT`).
  4. **Journalisation d'intention + staging scellé :** écrire une entrée `tx_intent` (`tx_id`) dans `audit.jsonl` (`fsync`), construire tous les fichiers de la révision et `revision_manifest.json` (incluant `SHA-256` de chaque fichier, `decisions_snapshot_sha256` et `tx_id`) dans `revisions/.staging/<tx-id>/`, appeler `fsync` sur chaque fichier et sur le dossier, puis renommer atomiquement `.staging/<tx-id>/` → `revisions/<new-rev>/` (`fsync` du répertoire parent).
  5. **Bascule atomique du pointeur (`HEAD.json`) :** écrire `HEAD.json.tmp.<tx-id>` (`fsync`), exécuter `os.replace(HEAD.json.tmp.<tx-id>, HEAD.json)`, puis `fsync` du répertoire racine du mandat. **C'est cet instant unique qui rend la révision multi-fichiers visible et publiée.**
  6. **Acquittement d'audit et libération :** écrire l'entrée `tx_committed` (`tx_id`, `manifest_sha256`) dans `audit.jsonl` (`fsync`), marquer `revisions/<new-rev>/` en lecture seule si l'OS le permet, et libérer `.locks/publish.lock`.

### 3. Reprise après crash, détection de révisions incomplètes et cohérence inter-artefacts

| Scénario de panne | État observable sur disque | Comportement de `validate` / `recover` |
|---|---|---|
| **Crash avant `os.replace(HEAD.json)`** | `HEAD.json` pointe toujours vers `R1` intacte ; un répertoire orphelin subsiste dans `revisions/.staging/<tx-id>/` ou `revisions/R2/` (non référencé par `HEAD.json`), avec une entrée `tx_intent` sans `tx_committed`. | `validate` détecte la révision **incomplète / non publiée** (`exit 5`, code `INCOMPLETE_UNCOMMITTED_REVISION`). Aucune promotion silencieuse ; `recover --quarantine` déplace l'orphelin vers `proposals/quarantine-<tx-id>/` et journalise l'incident. |
| **Crash juste après `os.replace(HEAD.json)`, avant `tx_committed`** | `HEAD.json` pointe vers `R2` dont **tous les fichiers et `revision_manifest.json` sont déjà complets et `fsync`és** ; `audit.jsonl` contient `tx_intent` sans `tx_committed`. | `validate` vérifie les empreintes `SHA-256` de `R2` contre `HEAD.manifest_sha256`, détecte l'acquittement manquant (`AUDIT_COMMIT_ACK_MISSING`) et exige une réconciliation explicite enregistrant un événement `tx_reconciled` daté à l'instant courant (sans antidatation). |
| **Altération manuelle ou directe d'un fichier de `R1` publié** | Un fichier sous `revisions/R1/` ne correspond plus au `SHA-256` stocké dans `R1/revision_manifest.json` ou la chaîne vers `HEAD.json` est rompue. | `validate` échoue immédiatement (`exit 5`, `REVISION_TAMPER_DETECTED`). |
| **Cohérence `revisions` ↔ `decisions` ↔ `audit`** | `revision_manifest.json` scelle `decisions_snapshot_sha256` (empreinte du préfixe exact de `decisions.jsonl` au moment de la publication) et `tx_id` (corrélé à `audit.jsonl`). | Toute suppression, réécriture rétroactive ou désynchronisation de `decisions.jsonl` ou `audit.jsonl` est détectée de manière déterministe par `validate`. |

### 4. Limites explicites : concurrence locale vs concurrence Git distribuée

- **Concurrence locale (même poste / même copie de travail) :** garantie par `.locks/publish.lock` + CAS sur `HEAD.json` + bascule atomique POSIX (`os.replace`).
- **Concurrence distribuée (deux clones Git ou deux branches distinctes) :** un verrou de fichier local **ne coordonne pas deux machines différentes**. Si deux architectes publient chacun une `R2` sur deux clones séparés, chacun réussit localement ; la barrière de concurrence distribuée repose alors **obligatoirement sur Git** :
  - branche protégée (`main` du dépôt de mandat) interdisant tout `force-push` ;
  - rejet automatique des pushs non fast-forward ;
  - conflit de fusion garanti sur `HEAD.json` (car `current_revision`, `state_version` et `manifest_sha256` divergent) ; **interdiction de stratégie de fusion automatique** (`merge=ours`/`theirs`) sur `HEAD.json` ;
  - résolution explicite par l'humain + `architect-kernel` plaçant la révision perdante dans `proposals/` conformément à `TR26` (`AC01`).

### 5. Modèle d'état des preuves à 5 dimensions orthogonales (Constat 5)

Chaque entrée de `evidence.csv` (et son schéma `evidence.schema.json`) sépare **cinq dimensions indépendantes** au lieu d'un statut plat unique :

| Dimension | Domaine de valeurs | Rôle et invariants couverts |
|---|---|---|
| **`availability`** | `present` \| `absent` \| `source_unavailable` | Distingue pièce présente, absence avérée (`G09` absente en `R1`) et source injoignable (`I04`, `AC04`). |
| **`completeness`** | `complete` \| `partial` \| `unknown` | Représente de manière homogène la **couverture partielle (`AC04`)**, obligatoirement accompagnée des champs `covered_scope` et `uncovered_scope`. |
| **`temporal_validity`** | `valid` \| `expired` \| `not_yet_valid` \| `unbounded` \| `unknown` + objet `{start, end, start_inclusive, end_inclusive}` | Évalué de façon déterministe en ISO-8601 avec fuseau horaire explicite obligatoire (ex. `[09:30, 12:00)` pour `EX-17`, valide à `10:00`, expirée à `12:00:00` exact et `13:00` — `AC20`). |
| **`authorization`** | `authorized` \| `denied` \| `revoked` \| `unverified` (+ booléen `redact_existence_for_unauthorized`) | Revalidé à chaque usage pour `(actor, usage, destination, timestamp)` (`AC03`, `AC08`, `AC11`, `AC17`). Un retrait (`revoked`) prévaut immédiatement même si `availability == present`. |
| **`provenance`** | `primary_original` \| `secondary_extract` \| `reconstructed_draft` \| `synthetic_exercise` | Empêche toute confusion entre une pièce originale signée et un document reconstitué (`G09` reconstitué = `availability: present`, `completeness: partial`, `provenance: reconstructed_draft`). |

**Exemple concret (`AC04` + `AC20` + `G09` reconstitué) :**
- `G09` absente en `R1` : `availability=absent, completeness=unknown, temporal_validity=unknown, authorization=authorized, provenance=primary_original`.
- `G09` reconstituée par l'architecte : `availability=present, completeness=partial, temporal_validity=valid, authorization=authorized, provenance=reconstructed_draft`.
- `EX-17` à `13:00-05:00` : `availability=present, completeness=complete, temporal_validity=expired, authorization=authorized, provenance=primary_original` → conclusion bloquée (`AC20`).
- Source partielle (`AC04`) : `availability=present, completeness=partial, covered_scope="segment courant", uncovered_scope="segment exceptions"` → conclusion bornée à la couverture attestée.

### 6. Résolution de la collision `G10`
Réserver **`G10`** au gabarit *Feuille de route et conditions de passage* (`7E/Gabarits/G10_Trajectoire.md`) et normaliser **`H01`** (`handover/H01_handover.md`) pour le contrat de relève formel.

---

## Alternatives envisagées

| Alternative | Avantages | Inconvénients | Motif de rejet |
|---|---|---|---|
| **Remplacement `os.replace` fichier par fichier sans pointeur unique** | Implémentation triviale. | Fenêtre de corruption multi-fichiers en cas de crash ; état incohérent entre `mandate.yaml`, `revisions/` et `audit.jsonl`. | Rejeté suite au Constat 1 de revue architecturale. |
| **Base SQLite locale par mandat** | Transactions ACID multi-tables natives. | Binaire opaque, diffs Git illisibles en PR humaine, ne permet pas la lecture directe sans outil (`23A`). | Contraint la lisibilité directe ; réévaluable uniquement si la volumétrie locale explose. |
| **Statut de preuve plat à 5 valeurs** | Schéma plus court. | Impossible de représenter `AC04` (présent + partiel) ou `G09` (présent + reconstitué) ou `EX-17` (présent + expiré + autorisé) sans perte d'information. | Rejeté suite au Constat 5 de revue architecturale. |

## Conséquences

### Positives
- Garantit une publication tout-ou-rien des révisions multi-fichiers localement et une détection déterministe de toute corruption, panne intermédiaire ou conflit distribué Git.
- Représente sans ambiguïté `AC01`, `AC04`, `AC08`, `AC10` et `AC20`.

### Négatives et mitigations
- *Légère sophistication du protocole d'écriture (staging + manifeste + `HEAD.json`) :* entièrement encapsulée dans `src/architect_kernel/workspace/` en `MVP-0B` ; reste transparente et 100 % lisible en texte brut pour les humains.
- *Limitation sur systèmes de fichiers réseau (NFS/SMB sans sémantique POSIX stricte de `flock`/`fsync`) :* documentée ; le noyau doit opérer sur un clone Git local.

## Conditions de réexamen et réversibilité

- **Réexaminer** si un usage multi-utilisateurs temps réel exige un serveur de verrouillage centralisé ou une base ACID distante (Phase 4 / MVP-1C).
- **Réversibilité :** totale — les instantanés immuables YAML/JSON/CSV/Markdown restent directement lisibles et migrables sans perte.
