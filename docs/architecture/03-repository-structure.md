# 03 · Structure de dépôt proposée

Cette arborescence traduit directement les principes d'architecture de la conception v0.68 (`14B`, `16G`/`16-03`, `23B`) : **séparation stricte des responsabilités et des cycles de vie**, **neutralité vis-à-vis des hôtes et fournisseurs**, **préservation intégrale du dossier de conception original**, et **isolation physique des données synthétiques et des oracles d'évaluation**.

> **Convention linguistique :** tous les répertoires, noms de fichiers, schémas et identifiants techniques sont en **anglais** (`kebab-case` pour les dossiers/skills, `snake_case` pour les modules Python/champs JSON) ; les contenus rédactionnels destinés aux architectes peuvent être rédigés en français (ou bilingues FR/EN selon la politique d'équipe).

---

## 1. Arborescence cible complète

```text
ai-architect-framework/
├── AGENTS.md                           # Conventions durables pour agents de développement (promu après revue)
├── README.md                           # Point d'entrée, vision, démarrage rapide local
├── LICENSE                             # Licence du framework (à confirmer par l'organisation)
├── pyproject.toml                      # Configuration minimale du noyau CLI déterministe (MVP-0B+)
│
├── docs/
│   ├── design/
│   │   └── conception/                 # [FIGÉ · LECTURE SEULE] Conception originale v0.68 intacte
│   └── architecture/                   # [LIVRABLE MISSION 001] Architecture d'implémentation
│       ├── README.md
│       ├── review-resolution-matrix.md # Matrice de résolution des constats de revue PR #1
│       ├── 01-architecture-assessment.md
│       ├── 02-design-inconsistencies-and-gaps.md
│       ├── 03-repository-structure.md
│       ├── 04-technology-selection-and-alternatives.md
│       ├── 06-agent-and-skill-implementation-strategy.md
│       ├── 07-context-management-strategy.md
│       ├── 08-testing-and-agent-evaluation-strategy.md
│       ├── 09-security-and-governance-strategy.md
│       ├── 10-incremental-implementation-roadmap.md
│       ├── 11-initial-implementation-backlog.md
│       ├── 12-proposed-agents-md.md
│       └── adr/
│           ├── README.md
│           ├── ADR-001-distribution-architecture-and-thin-deterministic-kernel.md
│           ├── ADR-002-versioned-mandate-workspace-as-source-of-truth.md
│           ├── ADR-003-separation-of-method-provider-profile-and-mandate.md
│           ├── ADR-004-on-demand-skills-and-portable-host-adapters.md
│           ├── ADR-005-framework-reuse-and-deferred-orchestration.md
│           ├── ADR-006-deterministic-enforcement-of-critical-invariants.md
│           └── ADR-007-technology-stack-for-minimal-validation-kernel.md
│
├── framework/                          # [ENSEMBLE 1 · MÉTHODE PORTABLE · LECTURE SEULE À L'EXÉCUTION]
│   ├── manifest.json                   # Version SemVer méthode, compatibilité schémas/noyau, empreintes
│   ├── skills/                         # Compétences canoniques strictement conformes agentskills.io
│   │   ├── frame-mandate/              # MVP-0 (SKL-01, SKL-02)
│   │   │   ├── SKILL.md
│   │   │   └── references/
│   │   ├── compare-options/            # MVP-0 (SKL-05, SKL-07, SKL-08)
│   │   │   ├── SKILL.md
│   │   │   └── references/
│   │   ├── challenge-and-recommend/    # MVP-0 (SKL-09, SKL-11 · rôle REX isolé)
│   │   │   ├── SKILL.md
│   │   │   └── references/
│   │   └── handover-and-resume/        # MVP-0 (SKL-03, SKL-10, SKL-12)
│   │       ├── SKILL.md
│   │       └── references/
│   ├── playbooks/                      # Playbooks extraits et nettoyés (PB-01..PB-14, chargés à la demande)
│   ├── templates/                      # Gabarits vierges versionnés (G01..G13 + H01_handover.md)
│   ├── schemas/                        # JSON Schemas Draft 2020-12 (MVP-0B+) : mandate, head, revision_manifest, evidence (5 dim), decision, profile, cli_response_v1
│   └── catalogs/                       # Catalogues neutres (MVP-0A+) : options 7A, risques 7B, critères M7D, actes L01..L28
│
├── providers/                          # [ENSEMBLE 2 · CONTENU FOURNISSEUR · OPTIONNEL]
│   └── aws/                            # Références AWS Lens (MVP-0A+, chargé uniquement si mandat AWS, réserve F10)
│       ├── manifest.json               # Versions officielles datées, date de revue, URL sources
│       ├── well-architected/           # Référentiels 7C / 10C extraits
│       └── bedrock-governance/         # Règles de cycle de vie et routage 7F
│
├── profiles/                           # [ENSEMBLE 3 · PROFILS · EXEMPLES SYNTHÉTIQUES UNIQUEMENT ICI]
│   ├── README.md                       # Guide des 3 profils (enterprise-approved vit hors dépôt public)
│   └── examples/
│       ├── synthetic-manual/           # Hors ligne, zéro LLM, zéro réseau (TDD CI MVP-0B & Essai 0)
│       │   ├── profile.yaml            # Contraintes (mandatory/approved/preferred/unknown/forbidden)
│       │   └── authorities.csv         # Mapping synthétique des rôles d'autorité L01..L28
│       └── synthetic-agentic/          # Données synthétiques + hôtes/modèles épinglés (MVP-0A/0C AC17 & EDD)
│           ├── profile.yaml
│           └── authorities.csv
│
├── adapters/                           # [ADAPTATEURS HÔTES MINCES · MVP-0C+ · ZÉRO LOGIQUE MÉTIER]
│   ├── claude-code/                    # Cible 1 : instructions d'installation, liens .claude/skills/, settings restrictifs
│   │   ├── README.md
│   │   ├── LIMITATIONS.md
│   │   ├── settings.recommended.json
│   │   └── install.sh                  # Synchronise/lie framework/skills/ vers .claude/skills/ (+ --uninstall)
│   ├── copilot-cli/                    # Cible 2 : instructions, liens .agents/skills/ ou .github/skills/, profil CLI
│   │   ├── README.md
│   │   ├── LIMITATIONS.md
│   │   └── install.sh                  # Synchronise/lie framework/skills/ (+ --uninstall sans perte)
│   └── optional/                       # [DIFFÉRÉ MVP-1B+] Gabarits d'intégration optionnels
│       ├── aidlc/                      # Expérimentation comparative Option B (si déclenchée)
│       └── bmad/                       # Packaging module Option C (si demandé par une équipe BMAD)
│
├── src/                                # [NOYAU DÉTERMINISTE MINCE · MVP-0B+ · CLI CONTRACT V1.0 · ZÉRO LLM]
│   └── architect_kernel/
│       ├── __init__.py
│       ├── cli.py                      # Point d'entrée CLI Contract v1.0 (stdout JSON, stderr, codes 0..5)
│       ├── models/                     # Modèles typés (instantanés, preuves 5 dimensions, décisions)
│       ├── rules/                      # Règles pures : Decimal G08, validité [start,end), liste blanche REX, droits
│       ├── workspace/                  # Staging scellé, HEAD.json atomique, CAS TR26, recovery après crash
│       └── audit/                      # Journalisation minimale expurgée I10 (occurred_at, received_at, intent/commit)
│
├── workspaces/                         # [ENSEMBLE 4 · EXEMPLES SYNTHÉTIQUES UNIQUEMENT]
│   ├── README.md                       # Rappel : les vrais dossiers clients vivent dans leurs propres dépôts privés
│   └── examples/
│       ├── sim-12-01-wealth/           # Exercice synthétique Gestion de patrimoine (R1, EX-17)
│       └── mc-01-capital-markets/      # Exercice synthétique Marchés des capitaux (102 -> 99)
│
├── tests/                              # [TDD · TESTS DÉTERMINISTES · CI OBLIGATOIRE]
│   ├── unit/                           # Invariants purs (calculs, intervalles [start, end), neutralité)
│   ├── contract/                       # Conformité schémas, contrats I01..I12, validation skills-ref
│   ├── integration/                    # Concurrence TR26, isolation REX, retrait d'adaptateur
│   └── acceptance/                     # Tests exécutables mappés 1-à-1 sur AC01..AC22
│
└── evals/                              # [EDD · ÉVALUATIONS AGENTS & PROTOCOLES HUMAINS]
    ├── README.md
    ├── fixtures/
    │   └── blind/                      # Entrées filtrées sans corrigé (pour épreuves à l'aveugle & REX)
    ├── oracles/                        # [ISOLÉ] Corrigés réservés à l'évaluateur (exclus du contexte agent)
    ├── behavioral/                     # Scénarios E01..E14 + tests adversariaux d'injection de prompt
    └── human-protocols/                # Protocole Essai 0 (45 min) et registre Essai_Reprise_23.csv
```

---

## 2. Frontières de gouvernance, propriété et cycle de vie par répertoire

Cette table garantit l'alignement strict avec la séparation des 4 ensembles exigée en `14B`, `16-03` et `23B` :

| Répertoire | Ensemble logique | Autorité responsable | Cycle de vie / Versionnement | Règle d'accès à l'exécution |
|---|---|---|---|---|
| `docs/design/conception/` | Archive historique | Auteur / Architecte | Figé (`v0.68`) | **Jamais** monté dans le contexte opérationnel d'un mandat réel. |
| `framework/` | Méthode commune | Responsable méthode (`L27`) | SemVer (`method_version`) | **Lecture seule** par les mandats et adaptateurs. |
| `providers/` | Contenu fournisseur | Référent fournisseur (ex. AWS) | Daté + SemVer par fournisseur | Chargé **à la demande uniquement** si le mandat cible ce fournisseur. |
| `profiles/` | Profil d'entreprise | Autorités métier / données / sécu | Indépendant, hors dépôt public en prod | En production, injecté depuis un **dépôt interne privé** ; seules les copies synthétiques vivent ici. |
| `workspaces/` | Dossiers de mandats | Titulaire du mandat (`L01`–`L05`) | 1 dépôt Git privé par mandat en prod | Un dossier de mandat **ne modifie jamais** `framework/` ; aucune donnée réelle dans ce dépôt. |
| `adapters/` | Intégration hôtes | Mainteneur d'environnement | SemVer par adaptateur | Contient **zéro règle métier** ; désinstallable sans altérer les dossiers de mandats. |
| `src/` | Noyau déterministe | Ingénierie / Architecture logicielle | SemVer (`kernel_version`) | Exécuté localement, **hors ligne**, sans appel LLM, sans secret, sans accès réseau. |
| `evals/oracles/` | Corrigés d'évaluation | Responsable d'évaluation | Synchronisé sur les cas `AC`/`E` | **Strictement exclu** de l'espace de travail lors des sessions agents ou épreuves à l'aveugle. |

---

## 3. Portabilité des chemins de compétences (`SKILL.md`) entre hôtes

Pour éviter à la fois la duplication de contenu et le couplage au répertoire `.claude/` :

1. **Source de vérité unique :** tous les skills sont édités et versionnés **exclusivement** dans `framework/skills/<skill-name>/SKILL.md`.
2. **Projection vers Claude Code :** `adapters/claude-code/install.sh` crée des liens symboliques (ou une copie vérifiée par empreinte SHA-256 sous Windows/environnements sans symlinks) dans `.claude/skills/<skill-name>` (ou utilise `--add-dir` pointant vers un répertoire d'adaptateur dédié).
3. **Projection vers GitHub Copilot CLI :** `adapters/copilot-cli/install.sh` projette vers `.agents/skills/<skill-name>` (ou `.github/skills/<skill-name>`), nativement découvert par Copilot CLI.
4. **Vérification CI :** un contrôle déterministe vérifie qu'aucun fichier de skill n'a été dupliqué ni modifié en dehors de `framework/skills/` et que `skills-ref validate` passe sur chaque compétence.
5. **Retrait propre :** chaque adaptateur fournit une option `--uninstall` qui supprime uniquement les liens/fichiers générés de l'hôte, suivie d'un test vérifiant que le dossier de mandat reste intégralement lisible et validable par `architect-kernel validate`.

---

## 4. Pourquoi aucun dépôt de mandat réel ne vit dans ce dépôt

En usage d'entreprise réel, ce dépôt (`ai-architect-framework`) joue le rôle de **distribution de la méthode et du noyau** (Ensemble 1 + Ensemble 2 + Adaptateurs + Noyau CLI). Chaque organisation maintient séparément :
- son **dépôt de profil d'entreprise** (Ensemble 3 : politiques, classification, autorités, catalogue de composants approuvés/interdits) ;
- ses **dépôts de mandats isolés** (Ensemble 4 : un dossier versionné par mandat, aux droits Git/ACL restreints au titulaire et aux personnes autorisées).

Cette séparation élimine structurellement tout risque de fuite d'un dossier client dans le dépôt commun de la méthode (`14H`).
