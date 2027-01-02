# Adaptateur mince GitHub Copilot CLI (`adapters/copilot-cli/` · `C1-02`)

Adaptateur hôte mince exposant les 4 compétences canoniques [`framework/skills/`](../../framework/skills/) dans un dossier cible pour **GitHub Copilot CLI** (Cible 2, [`ADR-004`](../../docs/architecture/adr/ADR-004-on-demand-skills-and-portable-host-adapters.md)), sans dupliquer aucune règle métier.

## 1. Prérequis

- `bash` et `python3` (3.12+ recommandé, déjà requis par `architect-kernel`).
- Dossier cible synthétique (`synthetic-agentic`) ou dépôt de mandat local.
- Optionnel mais recommandé : noyau déterministe `architect-kernel` (`MVP-0B`, Couche C2) accessible dans le `PATH`.

## 2. Installation, vérification et retrait propre

```bash
# 1. Installer l'adaptateur dans un dossier de mandat cible (.agents/skills/ par defaut)
./adapters/copilot-cli/install.sh --target /chemin/vers/mon-mandat

# Optionnel : exposer sous .github/skills/ au lieu de .agents/skills/
./adapters/copilot-cli/install.sh --target /chemin/vers/mon-mandat --skills-root .github/skills

# Optionnel : installer egalement le profil CLI restrictif C3 de reference
./adapters/copilot-cli/install.sh --target /chemin/vers/mon-mandat --with-profile

# Optionnel : projeter le pack fournisseur AWS (uniquement sur mandat AWS, reserve F10)
./adapters/copilot-cli/install.sh --target /chemin/vers/mon-mandat --with-aws

# Optionnel : mode liens symboliques (au lieu de copies en lecture seule)
./adapters/copilot-cli/install.sh --target /chemin/vers/mon-mandat --mode symlink

# 2. Verifier l'absence de derive (SHA-256 identique a framework/skills/)
./adapters/copilot-cli/install.sh --target /chemin/vers/mon-mandat --verify

# 3. Retirer proprement l'adaptateur sans alterer le dossier de mandat
./adapters/copilot-cli/install.sh --target /chemin/vers/mon-mandat --uninstall

# 3 bis. Retirer ET valider le dossier de mandat via architect-kernel (exit 0 attendu)
./adapters/copilot-cli/install.sh \
  --target /chemin/vers/mon-mandat \
  --uninstall \
  --validate-workspace \
  --profile profiles/examples/synthetic-manual/profile.yaml
```

## 3. Ce que l'adaptateur installe (et ne touche jamais)

- **Installé et suivi dans `<skills-parent>/.architect-framework-adapter.json` :**
  - `.agents/skills/{frame-mandate,compare-options,challenge-and-recommend,handover-and-resume}/` (ou `.github/skills/...` si `--skills-root .github/skills`).
  - Si `--target` est un dossier de mandat externe sans répertoire `framework/` préexistant : projection en lecture seule de `framework/{manifest.json,policies,catalogs,templates,schemas}` afin que les références relatives (`REV-R14.3`) résolvent localement.
  - Si `--with-aws` est demandé et absent de `--target` : projection en lecture seule de `providers/aws/`.
  - Si `--with-profile` est demandé : copie de [`cli-profile.recommended.json`](./cli-profile.recommended.json) dans `<skills-parent>/copilot-cli-profile.json`.
- **Jamais modifié ni supprimé par `--uninstall` :** `mandate.yaml`, `HEAD.json`, `revisions/`, `decisions.jsonl`, `audit.jsonl`, `handover/`, `proposals/`, ni un dossier `framework/` préexistant.

## 4. Posture CLI restrictive et avertissement `allowed-tools`

1. Ne **jamais** lancer Copilot CLI avec des options d'approbation globale de shell, de chemins ou d'URLs (`--allow-all-tools`, `--allow-all-paths`, `--allow-all-urls`) durant une séance `synthetic-agentic`.
2. **Avertissement explicite (`TH-02`, `ADR-004`) :** le champ `allowed-tools` de la spécification Agent Skills est expérimental et **n'est pas bloquant** dans GitHub Copilot CLI si des approbations préexistantes existent sur le poste.
3. Pour toute séance d'évaluation réelle (`AC17`, `Essai_Reprise_23.csv`), consigner obligatoirement `profile_id: synthetic-agentic`, `host_name: github-copilot-cli`, `host_version` exacte (`copilot --version`), `model_id` exact, `execution_timestamp_iso8601_tz` et `framework_method_version`.
4. Consulter impérativement [`LIMITATIONS.md`](./LIMITATIONS.md) avant tout essai.
