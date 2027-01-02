# Adaptateur mince Claude Code (`adapters/claude-code/` · `C1-01`)

Adaptateur hôte mince exposant les 4 compétences canoniques [`framework/skills/`](../../framework/skills/) dans un dossier cible pour **Claude Code** (Cible 1, [`ADR-004`](../../docs/architecture/adr/ADR-004-on-demand-skills-and-portable-host-adapters.md)), sans dupliquer aucune règle métier.

## 1. Prérequis

- `bash` et `python3` (3.12+ recommandé, déjà requis par `architect-kernel`).
- Dossier cible synthétique (`synthetic-agentic`) ou dépôt de mandat local.
- Optionnel mais recommandé : noyau déterministe `architect-kernel` (`MVP-0B`, Couche C2) accessible dans le `PATH`.

## 2. Installation, vérification et retrait propre

```bash
# 1. Installer l'adaptateur dans un dossier de mandat cible (copie verifiee SHA-256 par defaut)
./adapters/claude-code/install.sh --target /chemin/vers/mon-mandat

# Optionnel : installer egalement le profil C3 recommande .claude/settings.json
./adapters/claude-code/install.sh --target /chemin/vers/mon-mandat --with-settings

# Optionnel : projeter le pack fournisseur AWS (uniquement sur mandat AWS, reserve F10)
./adapters/claude-code/install.sh --target /chemin/vers/mon-mandat --with-aws

# Optionnel : mode liens symboliques (au lieu de copies en lecture seule)
./adapters/claude-code/install.sh --target /chemin/vers/mon-mandat --mode symlink

# 2. Verifier l'absence de derive (SHA-256 identique a framework/skills/)
./adapters/claude-code/install.sh --target /chemin/vers/mon-mandat --verify

# 3. Retirer proprement l'adaptateur sans alterer le dossier de mandat
./adapters/claude-code/install.sh --target /chemin/vers/mon-mandat --uninstall

# 3 bis. Retirer ET valider le dossier de mandat via architect-kernel (exit 0 attendu)
./adapters/claude-code/install.sh \
  --target /chemin/vers/mon-mandat \
  --uninstall \
  --validate-workspace \
  --profile profiles/examples/synthetic-manual/profile.yaml
```

## 3. Ce que l'adaptateur installe (et ne touche jamais)

- **Installé et suivi dans `.claude/.architect-framework-adapter.json` :**
  - `.claude/skills/{frame-mandate,compare-options,challenge-and-recommend,handover-and-resume}/` (projection exacte de `framework/skills/`).
  - Si `--target` est un dossier de mandat externe sans répertoire `framework/` préexistant : projection en lecture seule de `framework/{manifest.json,policies,catalogs,templates,schemas}` afin que les références relatives (`REV-R14.3`) résolvent localement.
  - Si `--with-aws` est demandé et absent de `--target` : projection en lecture seule de `providers/aws/`.
  - Si `--with-settings` est demandé : `.claude/settings.json` à partir de [`settings.recommended.json`](./settings.recommended.json) (refuse d'écraser un `settings.json` existant sans `--force`).
- **Jamais modifié ni supprimé par `--uninstall` :** `mandate.yaml`, `HEAD.json`, `revisions/`, `decisions.jsonl`, `audit.jsonl`, `handover/`, `proposals/`, ni un dossier `framework/` préexistant.

## 4. Articulation avec le profil `synthetic-agentic` et `architect-kernel`

1. Pour toute séance d'évaluation réelle (`AC17`, `Essai_Reprise_23.csv`), consigner obligatoirement `profile_id: synthetic-agentic`, `host_name: claude-code`, `host_version` exacte (`claude --version`), `model_id` exact, `execution_timestamp_iso8601_tz` et `framework_method_version`.
2. Pour une contre-revue aveugle `REX` (`AC05`), préparer le paquet neutre via `architect-kernel prepare-blind-pack` + `check-neutrality` dans un répertoire temporaire isolé puis ouvrir une **session Claude Code vierge** pointant exclusivement sur ce paquet.
3. Consulter impérativement [`LIMITATIONS.md`](./LIMITATIONS.md) avant tout essai.
