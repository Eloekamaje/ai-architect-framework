# AI Architect Framework (Atelier Architecte IA)

Distribution portable, neutre vis-à-vis des fournisseurs et centrée sur les preuves pour assister les **Architectes de Solutions IA** tout au long de leurs mandats (cadrage, conception de flux, sélection technologique, bornage d'autonomie, sécurité, gouvernance, évaluation, contre-revue indépendante et relève).

> **État courant :** **`1.0.0-alpha.1` — Socle local/synthétique complet (`MVP-0A` + `MVP-0B` + `MVP-0C` + `MVP-1A`)**.  
> **Honnêteté technique (`ADR-006`) :** les garanties applicatives déterministes **Couche C2** (`architect-kernel`, `18/18` cas locaux, `AC17` bidirectionnel) sont vérifiées en CI sur données **100 % synthétiques**. En revanche, le CLI C2 **n'empêche pas** un accès direct au disque (Couche C4 OS/sandbox), les extensions **`MVP-1B`** (`AC15` MCP, `AC16` Bedrock, AI-DLC/BMAD) sont différées sur déclencheur objectif, et les contrôles d'entreprise **`MVP-1C`** (`enterprise-approved`, Couche C5 IAM/DLP, BSIF, `L28`) vivent exclusivement hors de ce dépôt public.

---

## Structure du dépôt

| Répertoire / Fichier | Rôle | Statut |
|---|---|---|
| [`AGENTS.md`](AGENTS.md) | Conventions durables et garde-fous pour agents et contributeurs | Actif |
| [`framework/`](framework/manifest.json) | Méthode commune neutre : manifeste (`1.0.0-alpha.1`), **6 Agent Skills** couvrant `SKL-01`–`SKL-12` (`skills-ref` `6/6`), **14 playbooks** (`PB-01`–`PB-14`), **14 gabarits** (`G01`–`G13` + `H01`), **7 JSON Schemas** Draft 2020-12, catalogues (`7A`/`7B`/`7D`/`5L`/`7F`/EA) et politiques d'interaction (`REV-R14`–`R18`) | Actif (`MVP-1A`) |
| [`src/architect_kernel/`](src/architect_kernel/cli.py) | Noyau CLI déterministe mince (Python 3.12+, `PyYAML` + `jsonschema`, **CLI Contract v1.0** : `validate`, `evaluate`, `check-access`, `prepare-blind-pack`, `check-neutrality`, `propose-revision`, `handover`, `recover`, `check-model`, `check-lesson`, `assess-exposure`, `edd-grade`) | Actif (`MVP-0B` / `MVP-1A`) |
| [`adapters/`](adapters/README.md) | Adaptateurs hôtes minces **Claude Code** et **GitHub Copilot CLI** (`install.sh`, `--verify`, `--uninstall` sans perte, zéro logique métier dupliquée) | Actif (`MVP-0C`) |
| [`providers/aws/`](providers/aws/README.md) | Pack de référence AWS **optionnel** (Well-Architected, Generative AI Lens, Agentic AI Lens, Bedrock, contrôles `10C`, repères méthodologiques) — jamais chargé par défaut | Actif (réserve `F10` ouverte) |
| [`profiles/`](profiles/README.md) | Profils synthétiques (`synthetic-manual`, `synthetic-agentic`) et documentation du futur profil privé `enterprise-approved` | Actif |
| [`workspaces/`](workspaces/README.md) | Dossiers d'exemples 100 % synthétiques (`sim-12-01-wealth`, `mc-01-capital-markets`) | Actif |
| [`tests/`](tests/) & [`evals/`](evals/README.md) | Suite TDD déterministe (`18/18` cas locaux, `AC17`, contrat CLI, `TR26`) + harnais EDD (`E01`–`E14`, `ADV-01`–`ADV-03`, `pass@k`/`pass^k`) + protocoles humains (`Essai 0`, `Essai_Reprise_23.csv`) | Actif (`MVP-1A`) |
| [`.github/workflows/`](.github/workflows/ci-static.yml) & [`scripts/ci/`](scripts/ci/validate_repo.py) | CI statique (hygiène, `skills-ref`, `gitleaks`, intégrité `conception/`) et CI TDD noyau (`ruff`, `mypy --strict`, `pytest`) | Actif |
| [`docs/architecture/`](docs/architecture/README.md) | Évaluation architecturale, ADR (`ADR-001`–`ADR-007`), stratégies, feuille de route et matrices de traçabilité | Actif |
| `docs/design/conception/` | Archive originale de conception **v0.68** (229 fichiers) | **Figé · Lecture seule** |

---

## Principes directeurs

1. **Patrimoine existant et solutions déterministes d'abord** : vérifier les capacités déjà présentes dans l'entreprise (Entra ID/OIDC, Kafka, APIs existantes, règles métier) avant toute IA ou nouveau service cloud.
2. **Séparation stricte des 4 périmètres (`ADR-003`)** : *méthode neutre* (`framework/`), *fournisseurs optionnels* (`providers/`), *profil d'entreprise* (`profiles/`), et *dossiers de mandats versionnés* (`workspaces/`, hors dépôt public en production).
3. **Preuves datées (5D) et autorité humaine (`5L`)** : distinguer systématiquement fait vérifié, hypothèse, inconnu (`unknown`), avis proposé et acte signé par une autorité humaine habilitée (`TR24`/`AC09`).
4. **Données synthétiques uniquement** : aucune donnée réelle d'entreprise, aucun secret et aucun connecteur SI dans ce dépôt public.

---

## Vérifications locales complètes

```bash
# 1. Hygiène statique, intégrité du savoir et intégrité de conception/
python3 scripts/ci/validate_repo.py --base-ref main
python3 scripts/ci/validate_skills.py --skills-dir framework/skills
python3 -m unittest discover -s scripts/ci/tests -v
gitleaks detect --source . --config .gitleaks.toml --no-git

# 2. Noyau déterministe (Python 3.12+, après pip install -e ".[dev]")
ruff check src/architect_kernel tests
mypy --strict src/architect_kernel tests
pytest -v tests
```
