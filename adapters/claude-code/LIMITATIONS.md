# Limites connues — Adaptateur Claude Code (`adapters/claude-code/` · `ADR-006`)

Ce document consigne de manière transparente ce que l'adaptateur **Claude Code** couvre et ce qu'il **ne garantit pas**.

## 1. Frontières des couches de sécurité (`ADR-006`)

| Couche | Couverte par cet adaptateur ? | Limite réelle |
|---|---|---|
| **C1 · Consignes (`SKILL.md`)** | Exposée sans modification | Guidage probabiliste uniquement ; aucune barrière technique contre l'hallucination ou l'injection indirecte (`TH-01`). |
| **C2 · `architect-kernel` CLI** | Invoqué par l'utilisateur / la session | Valide schémas, `Decimal`, preuves 5D, neutralité `REX` et `HEAD.json` ; **n'empêche pas** un outil fichier/shell d'accéder directement au disque hors CLI (`TH-05`). |
| **C3 · `.claude/settings.json`** | **Oui (option `--with-settings`)** | Dépend de la version locale de Claude Code et de l'absence d'approbations globales préexistantes dans `~/.claude/` (`TH-02`). Ne constitue pas un bac à sable OS. |
| **C4 · Permissions OS / sandbox** | **Non (responsabilité de l'environnement d'exécution)** | Seule barrière locale effective empêchant physiquement la lecture d'`evals/oracles/`, l'écriture dans `revisions/R*` (`chmod a-w`) ou une sortie réseau hors inférence. |
| **C5 · Autorisation d'entreprise** | **Non (`MVP-1C`)** | Aucune intégration Entra ID, DLP, ACL Git corporative ou qualification `L10`/`L15` sur données réelles. |

## 2. Limites spécifiques à Claude Code

1. **`--add-dir` n'est pas une frontière de lecture seule (`REV-R12`) :** exposer un répertoire supplémentaire via `--add-dir` dans Claude Code peut rendre accessibles des fichiers voisins ou permettre leur lecture/écriture hors du dossier de mandat. L'adaptateur privilégie une projection bornée dans le répertoire cible.
2. **Absence volontaire de champs frontmatter propriétaires (`ADR-004`) :** les compétences canoniques n'utilisent ni `context: fork`, ni `disable-model-invocation`, ni `agent`, ni `paths`, afin de rester 100 % portables avec GitHub Copilot CLI et le validateur `skills-ref`.
3. **Isolation `REX` (`AC05`) :** l'indépendance de la contre-revue ne repose jamais sur une directive de prompt ni sur `context: fork`. Elle exige un paquet neutre construit par `architect-kernel prepare-blind-pack` + `check-neutrality` dans un répertoire temporaire séparé, ouvert dans une session Claude Code vierge sans historique.
4. **Approvals préexistants et outils MCP locaux :** des règles utilisateur dans `~/.claude/settings.json` ou des serveurs MCP globaux configurés sur le poste peuvent exposer des outils non souhaités (Web, connecteurs tiers). En évaluation `synthetic-agentic`, vérifier qu'aucun outil Web ou MCP tiers n'est actif.
5. **Données strictement synthétiques (`MVP-0C`) :** cet adaptateur est interdit sur données réelles clients ou confidentielles d'entreprise avant le jalon `MVP-1C` (`enterprise-approved`, `L28`).
