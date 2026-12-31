# ADR-007 · Pile technique du noyau minimal et contrat CLI indépendant de l'implémentation

- **Statut :** `Proposed` (révisé suite à la revue architecturale PR #1 — Constats 1 et 6)
- **Date :** 31 décembre 2026
- **Traçabilité conception v0.68 :** Répond à `20/Passage_Devin_20.md` (§1), `19A`, `21C`, `22F` et `K20`
- **Autorité requise :** Décideur d'architecture (`L22`)

---

## Contexte

Python 3.12+ est acceptable sur le principe pour implémenter le noyau déterministe mince (`src/architect_kernel/` en `MVP-0B`). Toutefois, pour garantir la **portabilité à long terme**, l'**indépendance vis-à-vis du langage** et l'**exploitabilité en environnement d'entreprise contraint** (postes verrouillés, réseaux déconnectés/air-gapped, restrictions d'exécution Python), le contrat externe du CLI doit être défini indépendamment de Python.

## Décision

### 1. Contrat CLI stable et indépendant de l'implémentation (`CLI Contract v1.0`)

Tout consommateur (architecte humain, compétence `SKILL.md`, script CI, adaptateur hôte ou futur serveur MCP) interagit exclusivement avec l'interface en ligne de commande normalisée suivante :

```text
architect-kernel [--format json|text] [--contract-version 1] <subcommand> [options]
```

**Sous-commandes stables (`MVP-0B`) :**
- `validate --workspace <dir> [--profile <file>]`
- `evaluate --workspace <dir> [--revision <rev>] [--as-of <iso8601-tz>]`
- `check-access --workspace <dir> --profile <file> --actor <id> --usage <op> --destination <dest> --as-of <iso8601-tz>`
- `prepare-blind-pack --workspace <dir> --output <isolated-dir>`
- `check-neutrality --pack <dir>`
- `propose-revision --workspace <dir> --parent <rev> --expected-state-version <int> --input <staged-dir>`
- `handover --workspace <dir> --profile <file> [--verify | --generate]`
- `recover --workspace <dir> [--inspect | --quarantine]`

**Enveloppe de sortie JSON normalisée (émise exclusivement sur `stdout` lorsque `--format json` ; diagnostics humains sur `stderr` uniquement) :**

```json
{
  "contract_version": "1.0",
  "kernel_version": "0.1.0",
  "command": "check-access",
  "status": "blocked",
  "exit_code": 3,
  "timestamp": "2026-12-30T13:00:00-05:00",
  "workspace_head": {
    "current_revision": "R1",
    "state_version": 1,
    "manifest_sha256": "..."
  },
  "data": {},
  "findings": [
    {
      "code": "EV_TEMPORAL_EXPIRED",
      "severity": "blocking",
      "contract_ref": "I03/AC20",
      "artifact_ref": "EX-17",
      "message": "Evidence temporal validity interval [09:30, 12:00) expired at 13:00:00-05:00."
    }
  ]
}
```

**Table des codes de sortie sémantiques (contractuelle et immuable en `v1.x`) :**

| Code | Nom symbolique | Signification contractuelle | Exemples |
|---:|---|---|---|
| `0` | `OK` | Succès complet, zéro constat bloquant. | `validate`, `evaluate` admissible, `propose-revision` publiée. |
| `1` | `INTERNAL_ERROR` | Erreur technique imprévue ou I/O système. | Disque plein, exception non gérée. |
| `2` | `USAGE_OR_SCHEMA_ERROR` | Arguments invalides, syntaxe YAML/JSON/CSV invalide ou violation JSON Schema. | Horodatage sans fuseau, colonne obligatoire absente. |
| `3` | `POLICY_OR_INVARIANT_BLOCKED` | Règle métier/sécurité déterministe bloquante déclenchée. | `AC03` destination interdite, `AC05` colonne `Avis`/biais, `AC08` pièce révoquée, `AC09` « OK » ambigu, `AC13` seuil non atteint, `AC20` pièce expirée. |
| `4` | `CONCURRENCY_CONFLICT` | Échec CAS sur `HEAD.json` (conflit `TR26` / `AC01`) ; proposition isolée sous `proposals/`. | Deux propositions concurrentes depuis `R1`. |
| `5` | `AUDIT_OR_INTEGRITY_FAILURE` | Journal `audit.jsonl` indisponible (`AC10`), altération `SHA-256` détectée, ou révision incomplète non publiée détectée. | Crash avant `HEAD.json`, fichier `R1` modifié manuellement. |

**Règles de compatibilité (`contract_version`) :**
- En `1.x` : uniquement des ajouts rétro-compatibles de champs dans `data` ou de nouveaux codes `findings[].code` ; **interdiction** de supprimer/renommer un champ existant ou de modifier le sens d'un code de sortie `0..5`.
- Toute rupture de contrat exige un incrément majeur (`2.0`) et la prise en charge explicite du drapeau `--contract-version`.
- **Tests de contrat boîte noire (`tests/contract/test_cli_contract.py`) :** exécutent `architect-kernel` comme sous-processus externe afin que toute réimplémentation future (Go, Rust, TypeScript) puisse être qualifiée contre exactement la même suite.

### 2. Implémentation de référence en `MVP-0B` : Python 3.12+ sobre

- **Bibliothèque standard privilégiée :** `decimal.Decimal`, `datetime` + `zoneinfo` (timezone-aware strict), `csv`, `json`, `hashlib`, `pathlib`, `os.fsync`/`os.replace`, `fcntl` (ou verrou exclusif portable).
- **Dépendances runtime plafonnées à 2 paquets matures épinglés (publiés depuis > 7 jours, lockfile avec hashes SHA-256) :** `PyYAML` (`yaml.safe_load` uniquement) et `jsonschema` (Draft 2020-12).
- **Outillage dev/CI uniquement :** `pytest`, `ruff`, `mypy --strict`, `skills-ref`.

### 3. Contraintes de distribution en entreprise (explicitement documentées)

| Contrainte entreprise | Impact avec Python 3.12+ | Mesure d'atténuation |
|---|---|---|
| **Réseaux restreints / air-gapped (sans accès PyPI public)** | L'installation standard échoue sans miroir interne. | Fournir un manifeste de dépendances épinglées par SHA-256 compatible avec un miroir PyPI interne ou un paquet de wheels hors ligne (`wheelhouse`). |
| **Postes verrouillés (sans Python 3.12+, Windows AppLocker / politiques MDM)** | Friction d'installation sur postes d'architectes non développeurs. | 1) Mode manuel complet sans CLI préservé (`K20`) ; 2) Distribution via environnement isolé interne validé (`pipx`/`uv`/image conteneur interne) ; 3) **Voie de sortie planifiée :** si une majorité de postes cibles interdit Python en `MVP-1`, réimplémenter le même **CLI Contract v1.0** en binaire statique signé (ex. **Go** ou **Rust**) sans impacter aucun skill ni aucun dossier. |
| **Exigences de chaîne d'approvisionnement (SBOM, signature)** | Audit sécurité requis avant usage interne large. | Générer un SBOM minimal (2 paquets runtime) en CI et documenter la signature interne avant `MVP-1C`. |

## Alternatives envisagées

| Alternative | Avantages | Inconvénients | Motif de rejet initial |
|---|---|---|---|
| **Go 1.23+ / Rust (binaire statique dès `MVP-0B`)** | Zéro dépendance runtime sur postes verrouillés, exécution ultra-rapide. | Moins naturel pour les équipes d'architecture IA (`19A`), coût initial de bibliothèque décimale/JSON Schema/outillage EDD. | Conservé comme **plan de repli documenté** grâce au CLI Contract v1.0 boîte noire. |
| **TypeScript / Node.js 22+** | Aligné avec AI-DLC / BMAD (`npx`). | Pas de `Decimal` natif, chaîne npm plus lourde, moins proche des équipes IA/Data. | À reconsidérer uniquement si l'organisation impose Node ou adopte AI-DLC. |

## Conséquences

### Positives
- Découple durablement la méthode et les tests de contrat du langage choisi pour l'implémentation de référence.
- Anticipe lucidement les frictions réelles de déploiement sur postes bancaires/d'entreprise.

### Négatives et mitigations
- *Discipline de maintien du schéma de sortie JSON et des codes `0..5` :* garanti automatiquement par les tests boîte noire `tests/contract/test_cli_contract.py` dès `MVP-0B`.

## Conditions de réexamen et réversibilité

- **Réexaminer** vers un binaire statique signé (Go/Rust) si les contraintes de postes d'entreprise (`MVP-1`) bloquent le déploiement de Python 3.12+.
- **Réversibilité :** maximale — le contrat CLI v1.0 et sa suite de tests boîte noire permettent de remplacer l'implémentation sans toucher aux compétences, aux adaptateurs ni aux dossiers de mandats.
