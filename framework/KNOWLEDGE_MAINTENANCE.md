# Guide de maintenance du savoir (`framework/KNOWLEDGE_MAINTENANCE.md`)

Ce guide opérationnalise le chapitre `7F` (`docs/design/conception/7F/Gouvernance_Connaissances_7F.md`) pour maintenir à jour les catalogues neutres (`framework/catalogs/`) et les packs fournisseurs optionnels (`providers/*`) sans jamais compromettre la traçabilité ni l'honnêteté technique.

---

## 1. Règles fondamentales

1. **Archive figée :** ne jamais modifier `docs/design/conception/` (ligne de base v0.68 en lecture seule). Toute évolution s'effectue dans `framework/`, `providers/` ou `profiles/`.
2. **Séparation stricte :** un changement propre à AWS (ex. cycle de vie Bedrock, quotas, AgentCore) ne s'édite **que** dans `providers/aws/`. Un changement méthodologique générique s'édite dans `framework/catalogs/`.
3. **Préservation des inconnues :** ne jamais remplacer une donnée manquante ou invérifiable par une estimation présentée comme fait. Si une source officielle renvoie `HTTP 403` ou est inaccessible, consigner explicitement la méthode de vérification alternative ou le statut `unverified`.
4. **Qualification obligatoire avant migration :** une annonce fournisseur de passage en état `LEGACY` ou `EOL` peut motiver une suspension préventive, mais **ne qualifie jamais automatiquement un modèle remplaçant** (`L18`).
5. **Revue humaine `L27` :** toute mise à jour est proposée sur branche dédiée, validée par CI statique et revue par un architecte mainteneur avant fusion.

---

## 2. Cadence de veille recommandée (`knowledge-governance.yaml`)

| Périmètre | Cadence | Sources (`WCH-*`) | Action attendue |
|---|---|---|---|
| **Cycle de vie, routage & quotas Bedrock + AgentCore** | **Mensuelle** + avant chaque décision/migration/reprise | `WCH-07`, `WCH-08`, `WCH-09`, `WCH-11` | Vérifier états `ACTIVE/LEGACY/EOL`, sélection limitée Canada, quotas, politiques AgentCore |
| **AWS Well-Architected & Lenses (GenAI, Agentic)** | **Trimestrielle** | `WCH-04`, `WCH-05`, `WCH-06` | Mettre à jour dates de révision et groupes dans `providers/aws/` |
| **Standards Agent Skills & hôtes (Claude Code / Copilot CLI)** | **Trimestrielle** | `WCH-12` | Vérifier la portabilité des champs frontmatter et les limites `allowed-tools` |
| **Standards internes & réglementation** | **Trimestrielle / événementielle** | `WCH-01`, `WCH-02`, `WCH-03` | Mettre à jour les profils privés `enterprise-approved` (hors dépôt public) et les questions de contrôle |
| **Dépendances & sécurité outillage** | **Mensuelle** | `WCH-17` | Vérifier versions épinglées (`PyYAML`, `gitleaks`, `skills-ref`) |

---

## 3. Procédure de mise à jour en 6 étapes

1. **Créer une branche dédiée** (`docs/knowledge-refresh-YYYY-MM` ou `feat/catalog-...`).
2. **Vérifier les sources officielles** et enregistrer :
   - URL exacte de la documentation officielle ;
   - date de publication / révision côté source (si publiée) ;
   - date réelle de vérification locale (`YYYY-MM-DD`) et méthode ;
   - limites et incertitudes restantes (ex. configuration de compte non vérifiable depuis la doc publique).
3. **Mettre à jour les fichiers YAML/JSON** et incrémenter la version SemVer dans `framework/manifest.json` et/ou `providers/<id>/manifest.json` :
   - `PATCH` : correction typographique, clarification sans changement de règle ;
   - `MINOR` : ajout compatible (nouveau risque, nouveau pack fournisseur, nouvelle référence) ;
   - `MAJOR` : changement de structure ou de règle invalidant un usage existant.
4. **Exécuter la validation statique locale :**
   ```bash
   python3 scripts/ci/validate_repo.py
   gitleaks detect --source . --config .gitleaks.toml --no-git
   ```
5. **Ouvrir une Pull Request** documentant les sources vérifiées, les éléments non vérifiés et l'impact sur les mandats en cours.
6. **Obtenir la revue humaine `L27`** (aucune auto-fusion).

---

## 4. Ajouter un nouveau pack fournisseur optionnel (ex. Azure, GCP, On-Prem)

Pour préserver `ADR-003` (neutralité fournisseur) :
1. Créer `providers/<provider_id>/manifest.json` avec `"optional": true` et `"loaded_by_default": false`.
2. Ajouter un `README.md` précisant les conditions d'activation, la séparation avec `framework/catalogs/` et les limites de la documentation publique.
3. Structurer les fichiers YAML par domaine (modèles/cycle de vie, RAG/agentique, sécurité/gouvernance, coûts/résilience, contrôles d'applicabilité locale).
4. Enregistrer le pack dans `framework/manifest.json` (`optional_provider_packs`) sans copier aucune logique fournisseur dans `framework/catalogs/`.
