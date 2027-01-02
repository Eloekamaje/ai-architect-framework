# Distribution hors ligne et contraintes d'entreprise (`B1-01` · `ADR-007` §3)

Ce guide documente le déploiement reproductible et hors ligne du noyau déterministe minimal **`architect-kernel`** (`Python >= 3.12`) en environnement bancaire ou d'entreprise restreint, conformément à [`ADR-007`](./adr/ADR-007-technology-stack-for-minimal-validation-kernel.md).

---

## 1. Dépendances runtime plafonnées (`ADR-007`)

Le noyau repose exclusivement sur la bibliothèque standard Python 3.12+ et **2 paquets runtime épinglés** (aucun appel LLM, aucun accès réseau) :
- `PyYAML==6.0.3` (`yaml.safe_load` uniquement) ;
- `jsonschema==4.25.1` (validation JSON Schema Draft 2020-12).

## 2. Préparation d'un *wheelhouse* hors ligne (miroir interne ou poste air-gapped)

Sur une machine de construction autorisée disposant d'un miroir interne validé (ou de l'index interne d'entreprise) :

```bash
python3.12 -m pip download --dest ./wheelhouse --only-binary=:all: .
python3.12 -m pip hash ./wheelhouse/*.whl > ./wheelhouse/SHA256SUMS.txt
```

Sur le poste cible hors ligne (sans accès PyPI public) :

```bash
python3.12 -m venv .venv-kernel
.venv-kernel/bin/python -m pip install --no-index --find-links=./wheelhouse --no-deps ./wheelhouse/*.whl
.venv-kernel/bin/architect-kernel --format json --contract-version 1 validate --workspace workspaces/examples/sim-12-01-wealth
```

## 3. Voie de repli si Python 3.12+ est interdit sur les postes cibles (`MVP-1`)

1. Le **mode manuel sans CLI (`K20`)** demeure intégralement exploitable à tout moment.
2. Le noyau est spécifié par un **contrat CLI boîte noire (`CLI Contract v1.0`)** validé par `tests/contract/test_cli_contract.py` et [`framework/schemas/cli_response_v1.schema.json`](../../framework/schemas/cli_response_v1.schema.json). Si une politique MDM / AppLocker interdit Python 3.12+ en `MVP-1C`, une réimplémentation binaire statique signée (ex. Go ou Rust) peut être qualifiée contre la **même suite boîte noire** sans modifier les compétences ni les dossiers de mandats.
