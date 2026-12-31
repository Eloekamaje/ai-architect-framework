# AI Architect Framework (Atelier Architecte IA)

Distribution portable, neutre vis-à-vis des fournisseurs et centrée sur les preuves pour assister les **Architectes de Solutions IA** tout au long de leurs mandats (cadrage, conception d'architecture, sélection technologique, sécurité, gouvernance, évaluation, contre-revue indépendante et documentation des décisions).

> **État courant :** **`MVP-0A` — Incrément Fondation (`A1-01`, `A1-02`, `A1-03`)**.  
> **Honnêteté technique :** aucun noyau exécutable de validation (`src/architect_kernel/`), aucune compétence `SKILL.md` (`A2`), aucun mandat synthétique d'exécution (`A3`), aucun connecteur d'entreprise et aucun déploiement cloud ne sont encore implémentés. **Aucune garantie technique déterministe (couche C2) n'est revendiquée à ce stade.**

---

## Structure du dépôt

| Répertoire / Fichier | Rôle | Statut |
|---|---|---|
| [`AGENTS.md`](AGENTS.md) | Conventions durables et garde-fous pour agents et contributeurs | Actif (`A1-01`) |
| [`.github/workflows/ci-static.yml`](.github/workflows/ci-static.yml) & [`scripts/ci/`](scripts/ci/validate_repo.py) | Validation statique (liens Markdown, références, syntaxe YAML/JSON/CSV, détection de secrets, intégrité `conception/`, validation individuelle des skills) | Actif (`A1-01`) |
| [`profiles/`](profiles/README.md) | Profils d'évaluation synthétiques (`synthetic-manual`, `synthetic-agentic`) et documentation du futur profil privé `enterprise-approved` | Actif (`A1-02`) |
| [`framework/`](framework/manifest.json) | Méthode commune neutre : manifeste, catalogues normalisés (`7A`, `7B`, `7D`, `5L`, `7F`, principes EA) et guide de maintenance du savoir | Actif (`A1-03`) — `skills/` & `templates/` prévus en `A2` |
| [`providers/aws/`](providers/aws/README.md) | Pack de référence AWS **optionnel** (Well-Architected, Generative AI Lens, Agentic AI Lens, Bedrock, contrôles `10C`, repères méthodologiques) — non chargé par défaut | Actif (`A1-03`) — réserve `F10` ouverte |
| [`docs/architecture/`](docs/architecture/README.md) | Évaluation architecturale, ADR (`ADR-001`–`ADR-007`), stratégies, feuille de route (`MVP-0A` → `MVP-1`) et matrices de traçabilité | En revue (PR #1 / PR #2) |
| `docs/design/conception/` | Archive originale de conception **v0.68** (229 fichiers) | **Figé · Lecture seule** |

---

## Principes directeurs

1. **Patrimoine existant et solutions déterministes d'abord** : vérifier les capacités déjà présentes dans l'entreprise (Entra ID/OIDC, Kafka, APIs existantes, règles métier) avant toute IA ou nouveau service cloud.
2. **Séparation stricte des 4 périmètres (`ADR-003`)** : *méthode neutre* (`framework/`), *fournisseurs optionnels* (`providers/`), *profil d'entreprise* (`profiles/`), et *dossiers de mandats versionnés* (`workspaces/`, hors dépôt public en production).
3. **Preuves datées et autorité humaine (`5L`)** : distinguer systématiquement fait vérifié, hypothèse, inconnu (`unknown`), avis proposé et acte signé par une autorité humaine habilitée.
4. **Données synthétiques uniquement** : aucune donnée réelle d'entreprise, aucun secret et aucun connecteur SI dans ce dépôt public.

---

## Vérifications locales rapides

```bash
# Validation statique complète (liens, références, YAML/JSON/CSV, skills par répertoire si présents, intégrité conception/)
python3 scripts/ci/validate_repo.py

# Détection de secrets
gitleaks detect --source . --config .gitleaks.toml --no-git
```
