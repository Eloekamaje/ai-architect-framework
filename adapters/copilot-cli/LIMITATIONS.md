# Limites connues — Adaptateur GitHub Copilot CLI (`adapters/copilot-cli/` · `ADR-004` / `ADR-006`)

Ce document consigne de manière transparente ce que l'adaptateur **GitHub Copilot CLI** couvre et ce qu'il **ne garantit pas**.

## 1. Avertissement critique : `allowed-tools` n'est PAS une barrière de sécurité (`TH-02`)

Dans GitHub Copilot CLI, le champ `allowed-tools` de la spécification Agent Skills est expérimental et **explicitement non bloquant** :
- Omettre un outil d'`allowed-tools` dans un `SKILL.md` **ne garantit pas** qu'une confirmation sera demandée à l'utilisateur si une approbation d'outil globale ou de session existe déjà dans la configuration locale du poste.
- Par conséquent, les compétences canoniques `framework/skills/*/SKILL.md` **n'utilisent jamais `allowed-tools` comme barrière de sécurité** (`ADR-004`), et l'adaptateur ne revendique aucune isolation technique sur cette seule base.

## 2. Frontières des couches de sécurité (`ADR-006`)

| Couche | Couverte par cet adaptateur ? | Limite réelle |
|---|---|---|
| **C1 · Consignes (`SKILL.md`)** | Exposée sans modification | Guidage probabiliste uniquement ; aucune barrière technique contre l'hallucination ou l'injection indirecte (`TH-01`). |
| **C2 · `architect-kernel` CLI** | Invoqué par l'utilisateur / la session | Valide schémas, `Decimal`, preuves 5D, neutralité `REX` et `HEAD.json` ; **n'empêche pas** un outil fichier/shell d'accéder directement au disque hors CLI (`TH-05`). |
| **C3 · Profil CLI Copilot** | **Oui (profil documenté `cli-profile.recommended.json`)** | Dépend des drapeaux d'invocation effectifs et de l'absence d'approbations globales préexistantes (`--allow-all-tools`, etc.). Non homogène avec Claude Code. |
| **C4 · Permissions OS / sandbox** | **Non (responsabilité de l'environnement d'exécution)** | Seule barrière locale effective empêchant physiquement la lecture d'`evals/oracles/`, l'écriture dans `revisions/R*` (`chmod a-w`) ou une sortie réseau hors inférence. |
| **C5 · Autorisation d'entreprise** | **Non (`MVP-1C`)** | Aucune intégration Entra ID, DLP, ACL Git corporative ou qualification `L10`/`L15` sur données réelles. |

## 3. Autres limites spécifiques à GitHub Copilot CLI

1. **Divergence des chemins de découverte :** Copilot CLI découvre nativement `.agents/skills/` et `.github/skills/` (alors que Claude Code utilise `.claude/skills/`). L'option `--skills-root` permet de cibler l'un ou l'autre sans jamais dupliquer ni modifier la source canonique `framework/skills/`.
2. **Absence d'isolation de sous-contexte natif pour `REX` (`AC05`) :** toute contre-revue aveugle `REX` doit être ouverte dans un **répertoire temporaire isolé** généré par `architect-kernel prepare-blind-pack` + `check-neutrality`, au sein d'une **nouvelle session vierge** sans historique de conversation.
3. **Variabilité des versions et modèles :** chaque essai `synthetic-agentic` (`AC17`, `Essai_Reprise_23.csv`) doit consigner la version exacte retournée par `copilot --version` et l'identifiant exact du modèle sélectionné.
4. **Données strictement synthétiques (`MVP-0C`) :** cet adaptateur est interdit sur données réelles clients ou confidentielles d'entreprise avant le jalon `MVP-1C` (`enterprise-approved`, `L28`).
