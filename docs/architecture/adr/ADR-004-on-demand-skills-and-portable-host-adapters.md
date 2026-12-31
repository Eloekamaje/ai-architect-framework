# ADR-004 · Compétences Agent Skills à la demande et adaptateurs hôtes minces

- **Statut :** `Proposed`
- **Date :** 31 décembre 2026
- **Traçabilité conception v0.68 :** Opérationnalise `16G` (`16-04`), `14F`, `15C`, `22B`, `23A`–`23B` ; traite `INC-05`, `INC-07` et `INC-09`
- **Autorité requise :** Décideur d'architecture (`L22`)

---

## Contexte

Le framework vise **Claude Code** en première cible et **GitHub Copilot CLI** en seconde cible, tout en exigeant une indépendance fournisseur stricte. L'analyse des documentations officielles au 31 décembre 2026 montre que :
- les deux outils implémentent la spécification ouverte **Agent Skills (`agentskills.io`)** ;
- leurs chemins de découverte divergent (`.claude/skills/` vs `.github/skills/`, `.claude/skills/`, `.agents/skills/`) ;
- Claude Code propose des extensions frontmatter non portables (`context: fork`, `disable-model-invocation`, `agent`, `paths`) ;
- `allowed-tools` est expérimental dans la spec et explicitement non bloquant dans Copilot CLI.

Par ailleurs, la conception v0.68 présente une collision quadruple des codes `S*` (`INC-05`) et un écart de nommage sur les 4 activités MVP (`22B` vs `23B`).

## Décision

1. **Activation à la demande sous supervision humaine (`16-04`) :** les compétences sont invoquées explicitement par l'architecte (ou proposées par un point d'entrée unique avec confirmation humaine), jamais déclenchées en essaim autonome par défaut.
2. **Sous-ensemble strictement portable de la spécification Agent Skills :** tous les fichiers `framework/skills/<slug>/SKILL.md` utilisent **exclusivement** les champs standards `agentskills.io` :
   - `name` (kebab-case anglais, identique au nom du dossier, ≤ 64 caractères) ;
   - `description` (quoi + quand l'utiliser, ≤ 1024 caractères) ;
   - `license` et `compatibility` (si pertinent) ;
   - `metadata` (portant nos clés stables : `skill_id: SKL-01`, `method_version`, `contracts`, `templates`).
   - **Interdiction** d'utiliser des champs propriétaires (`context: fork`, `disable-model-invocation`, etc.) ou de reposer sur `allowed-tools` pour une garantie de sécurité dans les skills canoniques.
3. **Nomenclature canonique sans collision :**
   - Compétences atomiques : `SKL-01` à `SKL-12` (correspondant à `15/Catalogue_Skills_15.csv`).
   - 4 compétences composites MVP-0 : `frame-mandate` (`SKL-01`, `SKL-02`), `compare-options` (`SKL-05`, `SKL-07`, `SKL-08`), `challenge-and-recommend` (`SKL-09`, `SKL-11`), `handover-and-resume` (`SKL-03`, `SKL-10`, `SKL-12`).
4. **Adaptateurs hôtes minces et symétriques (`adapters/claude-code/`, `adapters/copilot-cli/`) :**
   - Contiennent uniquement le mécanisme d'exposition (liens symboliques / copies vérifiées par empreinte), les profils de permissions hôtes recommandés (`.claude/settings.json`, options CLI Copilot) et le script `--uninstall` vérifiant l'intégrité résiduelle du dossier.
   - **Zéro règle métier** dupliquée dans un adaptateur.

## Alternatives envisagées

| Alternative | Avantages | Inconvénients | Motif de rejet |
|---|---|---|---|
| **Rédiger directement dans `.claude/skills/` avec extensions Claude Code** | Exploite immédiatement `context: fork` et `disable-model-invocation`. | Verrouille la méthode sur Claude Code ; comporte des comportements divergents ou ignorés dans Copilot CLI ; empêche un contrôle d'indépendance `REX` portable. | Viole le principe d'indépendance fournisseur et la double cible Claude Code + Copilot CLI. |
| **Mobiliser les 11 spécialistes en parallèle par défaut** | Couverture apparente exhaustive. | Coût en jetons élevé, dilution du contexte, bruit de coordination non mesuré (`15G`). | Contredit `16-04` ; à n'envisager que sur preuve comparative chiffrée. |
| **Encapsuler les 14 playbooks (`PB-01`..`PB-14`) comme 14 skills dès Phase 1** | Alignement naïf avec le laboratoire historique `v0.24`. | Explosion du contexte de métadonnées, chevauchement d'intentions et coût de maintenance élevé avant MVP. | Les playbooks sont chargés comme `references/` à la demande par les 4 compétences cœur. |

## Conséquences

### Positives
- Une seule source canonique (`framework/skills/`) validable automatiquement par `skills-ref validate` en CI.
- Portabilité native et symétrique entre Claude Code, GitHub Copilot CLI et tout futur outil compatible `agentskills.io`.
- Retrait complet d'un adaptateur prouvable en quelques secondes sans perte sur le dossier de mandat.

### Négatives et mitigations
- *L'isolation `REX` ne peut pas reposer sur `context: fork` :* atténué par une procédure plus forte et réellement portable — la création d'un **paquet neutre dans un répertoire temporaire isolé** validé par `architect-kernel check-neutrality` et ouvert dans une **nouvelle session vierge** (`AC05`).

## Conditions de réexamen et réversibilité

- **Réexaminer** si la spécification `agentskills.io` standardise ultérieurement l'isolation de contexte et des primitives de permission garanties par les deux hôtes, ou si une expérience contrôlée (`15G`) démontre un gain net d'une composition multi-agents.
- **Réversibilité :** quasi immédiate — le format `SKILL.md` est du Markdown simple ; toute migration vers un autre format de prompt ou d'orchestrateur se réduit à une transformation textuelle.
