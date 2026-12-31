# ADR-007 · Pile technique minimale du noyau de validation local (Python 3.12+)

- **Statut :** `Proposed`
- **Date :** 31 décembre 2026
- **Traçabilité conception v0.68 :** Répond à `20/Passage_Devin_20.md` (§1), `19A`, `21C` et `22F`
- **Autorité requise :** Décideur d'architecture (`L22`)

---

## Contexte

La décision `ADR-001` introduit un noyau CLI déterministe mince (`src/architect_kernel/`) pour faire respecter les invariants critiques (`ADR-006`) localement, hors ligne et sans modèle. Conformément à `20/Passage_Devin_20.md`, le choix de la pile technique doit être **motivé objectivement** face à au moins une alternative crédible, sans présumer d'un langage par mimétisme avec un outil tiers (ex. `pyproject.toml` de Spec Kit).

## Décision

Retenir **Python 3.12+** comme langage d'implémentation du noyau CLI déterministe local, avec une politique stricte de **dépendances minimales verrouillées** :

- **Bibliothèque standard Python privilégiée :**
  - `decimal.Decimal` pour tous les calculs financiers et de seuils (zéro erreur d'arrondi binaire flottant) ;
  - `datetime` + `zoneinfo` (mode *timezone-aware* strict obligatoire) pour les bornes `[start, end)` ;
  - `csv`, `json`, `hashlib`, `pathlib`, `tempfile` + `os.replace` (écritures atomiques POSIX) ;
  - `dataclasses` + `typing` pour les modèles de domaine typés.
- **Dépendances d'exécution autorisées (strictement plafonnées à 2 paquets matures en Phase 1, versions épinglées et publiées depuis > 7 jours) :**
  1. `PyYAML` (parsing sûr via `yaml.safe_load` uniquement) ;
  2. `jsonschema` (validation Draft 2020-12 contre `framework/schemas/`).
- **Outillage de développement (non requis à l'exécution) :**
  - `pytest` (TDD : unit, contract, integration, acceptance) ;
  - `ruff` (lint + formatage reproductible) ;
  - `mypy` (vérification statique stricte des types) ;
  - `skills-ref` (validation officielle des `SKILL.md` en CI, isolée dans le profil dev/CI).
- **Packaging :** `pyproject.toml` minimal (PEP 621), point d'entrée console `architect-kernel`, installation locale reproductible en environnement virtuel (`venv` / `uv` avec fichier lock vérifié).

## Alternatives envisagées

| Critère | **Python 3.12+ (Retenu)** | **Alternative 1 · TypeScript / Node.js 22+** | **Alternative 2 · Go 1.23+** |
|---|---|---|---|
| **Précision décimale et dates** | `decimal.Decimal` et `zoneinfo` en stdlib. | Pas de `Decimal` natif (exige lib tierce pour les calculs financiers CAD exacts). | Pas de `Decimal` natif en stdlib. |
| **Surface de dépendances** | 2 paquets runtime (`PyYAML`, `jsonschema`). | Écosystème `npm` plus fragmenté (`zod`, `yaml`, `tsx`, types). | 1 binaire statique sans runtime externe. |
| **Alignement profils IA / Évaluation** | Langage universel des architectes IA (`19A`), aligné avec `skills-ref` et l'outillage EDD. | Aligné avec AI-DLC (`.ts`) et BMAD (`npx`), mais moins répandu côté Data/IA. | Très bon côté plateforme, friction côté architectes IA pour lire/étendre les règles. |
| **Vitesse d'exécution CLI** | ~50–100 ms par commande (largement suffisant). | ~80–150 ms. | ~5–15 ms. |

## Conséquences

### Positives
- Lisible et maintenable directement par les architectes IA sans courbe d'apprentissage supplémentaire.
- Zéro risque d'arrondi flottant sur les pourcentages (`87,5 %`, `94,17 %`) ou coûts marginaux (`12,31 CAD`, `13,33 CAD`).
- Chaîne d'approvisionnement extrêmement sobre (2 dépendances runtime auditables aisément) et compatible avec les miroirs PyPI internes d'entreprise en environnement restreint.

### Négatives et mitigations
- *Nécessite un interpréteur Python 3.12+ sur le poste :* standard sur Linux/macOS/WSL en environnement d'ingénierie IA ; documenter la vérification de version et le fallback manuel complet si Python est absent (`K20`).
- *Typage dynamique à l'exécution :* compensé par `mypy --strict` en CI et par la validation JSON Schema systématique à toutes les frontières d'entrée/sortie (`19A`).

## Conditions de réexamen et réversibilité

- **Réexaminer** vers **TypeScript/Node.js** uniquement si l'organisation impose Node comme runtime exclusif ou adopte AI-DLC comme socle principal en Phase 3 ; ou vers **Go** si la distribution d'un binaire unique sans runtime sur des postes verrouillés sans Python devient une exigence bloquante.
- **Réversibilité :** élevée — le contrat externe étant purement fichiers texte + CLI JSON, le noyau peut être réimplémenté dans un autre langage sans toucher aux skills ni aux mandats.
