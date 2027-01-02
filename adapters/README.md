# Adaptateurs hôtes minces (`adapters/` · `MVP-0C` · `ADR-004`)

Ce répertoire contient les **adaptateurs hôtes minces** permettant d'exposer les compétences canoniques [`framework/skills/`](../framework/skills/) sur des hôtes compatibles **Agent Skills (`agentskills.io`)** sans jamais dupliquer de logique métier ni verrouiller la méthode sur un fournisseur.

## 1. Adaptateurs actifs (`MVP-0C`)

| Adaptateur | Cible | Chemin d'exposition des skills | Fichiers clés | Statut |
|---|---|---|---|---|
| [`claude-code/`](./claude-code/README.md) | **Claude Code** (Cible 1) | `.claude/skills/<skill>/` | `install.sh`, `settings.recommended.json`, `README.md`, `LIMITATIONS.md` | Actif (`C1-01`) |
| [`copilot-cli/`](./copilot-cli/README.md) | **GitHub Copilot CLI** (Cible 2) | `.agents/skills/<skill>/` ou `.github/skills/<skill>/` | `install.sh`, `cli-profile.recommended.json`, `README.md`, `LIMITATIONS.md` | Actif (`C1-02`) |

> Les intégrations optionnelles (`adapters/optional/aidlc/`, `adapters/optional/bmad/`) restent différées à **`MVP-1B`** et ne sont activées que sur déclencheur objectif (`docs/architecture/10-incremental-implementation-roadmap.md`).

## 2. Invariants communs à tout adaptateur (`ADR-004`, `ADR-006`)

1. **Zéro logique métier dupliquée :** la source de vérité unique demeure [`framework/skills/`](../framework/skills/). Chaque script `install.sh --verify` contrôle l'égalité bit-à-bit (`SHA-256`) entre la projection installée et la source canonique.
2. **Séparation stricte des couches de sécurité (`ADR-006`) :**
   - **C1 (Consignes `SKILL.md`) :** guidage méthodologique uniquement.
   - **C2 (`architect-kernel` CLI) :** validation déterministe (schémas, `Decimal`, preuves 5D, neutralité `REX`, `HEAD.json` atomique) — n'empêche pas un accès disque direct hors CLI.
   - **C3 (Permissions hôte — périmètre de ces adaptateurs) :** réduit la surface d'outils invocables dans l'hôte, mais **n'est ni homogène entre hôtes ni suffisant seul** (ex. `allowed-tools` non bloquant sur Copilot CLI, `TH-02`).
   - **C4 (OS / système de fichiers / sandbox) :** seule barrière technique locale effective.
   - **C5 (Autorisation d'entreprise) :** hors périmètre `MVP-0C`, réservé à `MVP-1C`.
3. **Retrait sans perte (`--uninstall`) :** retire uniquement les artefacts installés par l'adaptateur et consignés dans son manifeste d'état local ; ne modifie ni ne supprime jamais les fichiers d'un dossier de mandat (`mandate.yaml`, `HEAD.json`, `revisions/`, `decisions.jsonl`, `audit.jsonl`, `handover/`, `proposals/`). Après retrait, `architect-kernel validate` doit retourner `exit 0`.
4. **Neutralité fournisseur (`ADR-003`) :** `providers/aws/` n'est jamais installé par défaut (option explicite `--with-aws` uniquement sur mandat AWS, réserve `F10`).
5. **Données synthétiques uniquement en `MVP-0C` :** toute exécution sur hôte agentique s'effectue sous le profil [`synthetic-agentic`](../profiles/examples/synthetic-agentic/profile.yaml) avec épinglage explicite de `host_version` et `model_id`.
