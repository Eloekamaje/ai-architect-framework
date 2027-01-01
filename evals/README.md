# Évaluations comportementales et protocoles humains (`evals/`)

Ce répertoire rassemble les scénarios synthétiques, grilles d'évaluation humaine, scripts d'isolation et guides de démonstration du palier **`MVP-0A`**, conformément à [`08-testing-and-agent-evaluation-strategy.md`](../docs/architecture/08-testing-and-agent-evaluation-strategy.md).

## 1. Inventaire courant (`MVP-0A` — `frame-mandate` & `compare-options`)

| Artefact | Nature | Rôle |
|---|---|---|
| [`behavioral/frame-mandate/scenarios.md`](./behavioral/frame-mandate/scenarios.md) | 8 scénarios synthétiques (`FM-S01`–`FM-S08`) | Cadrage de mandat : gestion de patrimoine, marchés des capitaux, règles déterministes, recherche existante, hybride Kafka/Entra ID, mandat ambigu (+ contre-épreuve `REV-R13`), contradictions et diffusion restreinte. |
| [`behavioral/frame-mandate/simulated-conversation-example-fr.md`](./behavioral/frame-mandate/simulated-conversation-example-fr.md) | **Illustration simulée (pédagogique)** | Exemple de dialogue de cadrage en français — **clairement distinct de toute exécution réelle**. |
| [`human-protocols/frame-mandate-evaluation-rubric.md`](./human-protocols/frame-mandate-evaluation-rubric.md) | Grille d'évaluation humaine (`frame-mandate`) | Barème 0–3 sur 10 critères + 6 cartons rouges + fiche de séance reproductible. |
| [`human-protocols/frame-mandate-demo-guide.md`](./human-protocols/frame-mandate-demo-guide.md) | Guide pratique isolé (`frame-mandate`) | Expérimentation manuelle (`synthetic-manual`) et agentique isolée (`synthetic-agentic`). |
| [`behavioral/compare-options/scenarios.md`](./behavioral/compare-options/scenarios.md) | 8 scénarios synthétiques (`CO-S01`–`CO-S08`) + continuité `CO-CONT-01` | Comparaison d'options : gestion de patrimoine, marchés des capitaux, déterministe sans IA, moteur existant, hybride Kafka/Entra ID, RAG vs fine-tuning vs règles, données confidentielles/résidence, preuves insuffisantes, et continuité `frame-mandate → compare-options`. |
| [`behavioral/compare-options/simulated-conversation-example-fr.md`](./behavioral/compare-options/simulated-conversation-example-fr.md) | **Illustration simulée (pédagogique)** | Exemple de comparaison neutre `G01 → G08` en français — **clairement distinct de toute exécution réelle**. |
| [`human-protocols/compare-options-evaluation-rubric.md`](./human-protocols/compare-options-evaluation-rubric.md) | Grille d'évaluation humaine (`compare-options`) | Barème 0–3 sur 10 critères + 7 cartons rouges + fiche de séance reproductible. |
| [`human-protocols/compare-options-demo-guide.md`](./human-protocols/compare-options-demo-guide.md) | Guide pratique isolé (`compare-options` & continuité) | Parcours manuel, agentique isolé et continuité `frame-mandate → compare-options` via `run-isolated-skill-eval.sh`. |
| [`human-protocols/run-isolated-skill-eval.sh`](./human-protocols/run-isolated-skill-eval.sh) | Script d'isolation fail-closed partagé (`REV-R12.1`) | Source unique testable pour préparer, vérifier, lancer Claude Code et nettoyer un bac à sable temporaire pour `frame-mandate`, `compare-options` ou leur continuité. |
| [`human-protocols/run-isolated-frame-mandate-eval.sh`](./human-protocols/run-isolated-frame-mandate-eval.sh) | Enveloppe rétrocompatible (`frame-mandate`) | Délègue intégralement à `run-isolated-skill-eval.sh` sans duplication de logique. |

---

## 2. Règles strictes d'honnêteté et d'isolation d'évaluation

1. **Isolation stricte du contexte d'évaluation (`REV-R12`, `REV-R12.1`) :** ce répertoire `evals/` (scénarios, comportements attendus, grilles, conversations simulées, scripts d'évaluation, futurs oracles) ainsi que `docs/` ne doivent **jamais** être exposés dans le répertoire accessible par l'agent lors d'une évaluation réelle. Utiliser exclusivement [`run-isolated-skill-eval.sh`](./human-protocols/run-isolated-skill-eval.sh).
2. **Séparation stricte simulé vs exécuté :** une illustration pédagogique rédigée à la main n'est **jamais** comptée comme résultat d'exécution d'un hôte ou d'un modèle réel.
3. **Séparation stricte des profils (`REV-R01`, `REV-R06`, `REV-R06.1`) :**
   - `synthetic-manual` (`network_mode: offline`, zéro LLM) : revue manuelle et contrôles statiques locaux ;
   - `synthetic-agentic` (`network_mode: inference_only`, destinations épinglées, zéro Web, zéro SI réel) : essai interactif sur Claude Code (ou futur hôte qualifié) avec consignation obligatoire de `profile_id`, `host_name`, `host_version`, `model_id` et horodatage ISO-8601 avec fuseau horaire.
4. **Qualification d'espaces de noms (`REV-R10`) :** les risques `7B` sont cités avec `RSK-` (ex. `RSK-R02`) et les constats de revue avec `REV-` (ex. `REV-R02`).
5. **Données 100 % synthétiques uniquement :** aucune donnée client réelle, confidentielle d'entreprise ni secret n'est admis dans ce répertoire.
6. **Rappel de palier `MVP-0A` :** la validation statique en CI ne remplace pas l'isolation runtime (Couches C3/C4/C5) et le noyau déterministe `architect-kernel` (Couche C2) est différé à `MVP-0B`.
