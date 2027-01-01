# Évaluations comportementales et protocoles humains (`evals/`)

Ce répertoire rassemble les scénarios synthétiques, grilles d'évaluation humaine et guides de démonstration du palier **`MVP-0A`**, conformément à [`08-testing-and-agent-evaluation-strategy.md`](../docs/architecture/08-testing-and-agent-evaluation-strategy.md).

## 1. Inventaire courant (`Mission 002B-1` + `002B-1.1` + `002B-1.2` — `frame-mandate`)

| Artefact | Nature | Rôle |
|---|---|---|
| [`behavioral/frame-mandate/scenarios.md`](./behavioral/frame-mandate/scenarios.md) | 21 scénarios synthétiques (`FM-S01`–`FM-S09` + `FM-I01`–`FM-I12`) | Cas de test cœur couvrant le cadrage d'architecture (incluant `FM-S09`) et les 12 comportements d'interaction adaptative `REV-R14.1` / `REV-R14.2`. |
| [`behavioral/frame-mandate/capital-markets-wealth-scenarios.md`](./behavioral/frame-mandate/capital-markets-wealth-scenarios.md) | 15 scénarios sectoriels (`FM-CMW-01`–`FM-CMW-15`) | Cas synthétiques alignés marchés des capitaux et gestion de patrimoine : exemples de développement (`FM-CMW-01`, `03`, `06`, `13`) et scénarios de régression en dépôt (incluant `FM-CMW-11`/`FM-CMW-12`, `REV-R19.1`) ; les véritables cas *holdout* indépendants du développement restent externes au dépôt. |
| [`behavioral/frame-mandate/counterfactual-scenarios.md`](./behavioral/frame-mandate/counterfactual-scenarios.md) | 8 paires contrefactuelles (`CF-01`–`CF-08`) | Variation d'une seule contrainte matérielle à la fois (cloud, API vs documents, confidentialité, temps réel vs lot, autonomie, capacité existante, contradictions, qualification modèle) pour vérifier l'adaptation ciblée et l'invariance des faits non liés. |
| [`behavioral/frame-mandate/simulated-conversation-example-fr.md`](./behavioral/frame-mandate/simulated-conversation-example-fr.md) | **Illustration simulée (pédagogique)** | Comparatifs avant/après (`REV-R14` et `REV-R15`–`REV-R18`) et dialogue réaliste en français illustrant le registre métier naturel et la traçabilité technique séparée — **clairement distinct de toute exécution réelle d'agent**. |
| [`human-protocols/frame-mandate-evaluation-rubric.md`](./human-protocols/frame-mandate-evaluation-rubric.md) | Grille d'évaluation humaine (`REV-R19.2`) | Fiche visible aveugle séparée du registre technique confidentiel + barème 0–3 sur 12 critères cœur (`/36`) + extension expérience de découverte (7 dimensions à pondération expérimentale `20/15/20/15/10/10/10 %`, 8 défauts négatifs) + 8 critères éliminatoires (`ELIM-01`–`ELIM-08`). |
| [`human-protocols/discovery-ab-experiment-protocol.md`](./human-protocols/discovery-ab-experiment-protocol.md) | Protocole d'expérimentation A/B à l'aveugle (`REV-R19.1`, `REV-R19.2`) | Ordre randomisé/contrebalancé, identifiants anonymisés aléatoires, registre de correspondance confidentiel séparé, notation avant levée d'anonymat, séparation en 4 niveaux (dont *holdout* externe) et distinction comportement compétence vs modèle. |
| [`human-protocols/frame-mandate-demo-guide.md`](./human-protocols/frame-mandate-demo-guide.md) | Guide pratique isolé (`REV-R12.1`, `REV-R14.3`, `REV-R15`–`REV-R18`) | Permet au product owner d'expérimenter `frame-mandate` et les politiques communes (`framework/policies/`) en mode manuel (`synthetic-manual`) et en bac à sable isolé avec Claude Code (`synthetic-agentic`) sans jamais exposer `evals/` ni `docs/`. |
| [`human-protocols/run-isolated-frame-mandate-eval.sh`](./human-protocols/run-isolated-frame-mandate-eval.sh) | Script d'isolation fail-closed (`REV-R12.1`, `REV-R14.3`) | Source unique testable pour préparer (projection racine canonique lecture seule de `framework/`, `profiles/`, `providers/` optionnel et `.claude/skills/`), vérifier la résolution relative des politiques communes, lancer Claude Code dans le dossier vérifié et nettoyer uniquement le bac à sable de la séance. |

---

## 2. Règles strictes d'honnêteté et d'isolation d'évaluation

1. **Isolation stricte du contexte d'évaluation (`REV-R12`) :** ce répertoire `evals/` (scénarios, comportements attendus, grilles, conversations simulées, futurs oracles) ainsi que `docs/` ne doivent **jamais** être exposés dans le répertoire accessible par l'agent lors d'une évaluation réelle. Utiliser exclusivement la procédure par répertoire temporaire unique de [`frame-mandate-demo-guide.md`](./human-protocols/frame-mandate-demo-guide.md).
2. **Séparation stricte simulé vs exécuté :** une illustration pédagogique rédigée à la main n'est **jamais** comptée comme résultat d'exécution d'un hôte ou d'un modèle réel.
3. **Séparation stricte des profils (`REV-R01`, `REV-R06`, `REV-R06.1`) :**
   - `synthetic-manual` (`network_mode: offline`, zéro LLM) : revue manuelle et contrôles statiques locaux ;
   - `synthetic-agentic` (`network_mode: inference_only`, destinations épinglées, zéro Web, zéro SI réel) : essai interactif sur Claude Code (ou futur hôte qualifié) avec consignation obligatoire de `profile_id`, `host_name`, `host_version`, `model_id` et horodatage ISO-8601 avec fuseau horaire.
4. **Qualification d'espaces de noms (`REV-R10`) :** les risques `7B` sont cités avec `RSK-` (ex. `RSK-R02`) et les constats de revue avec `REV-` (ex. `REV-R02`).
5. **Données 100 % synthétiques uniquement :** aucune donnée client réelle, confidentielle d'entreprise ni secret n'est admis dans ce répertoire.
6. **Rappel de palier `MVP-0A` :** la validation statique en CI ne remplace pas l'isolation runtime (Couches C3/C4/C5) et le noyau déterministe `architect-kernel` (Couche C2) est différé à `MVP-0B`.
