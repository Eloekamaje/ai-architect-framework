# Évaluations comportementales et protocoles humains (`evals/`)

Ce répertoire rassemble les scénarios synthétiques, grilles d'évaluation humaine et guides de démonstration du palier **`MVP-0A`**, conformément à [`08-testing-and-agent-evaluation-strategy.md`](../docs/architecture/08-testing-and-agent-evaluation-strategy.md).

## 1. Inventaire courant (`Mission 002B-1` — `frame-mandate`)

| Artefact | Nature | Rôle |
|---|---|---|
| [`behavioral/frame-mandate/scenarios.md`](./behavioral/frame-mandate/scenarios.md) | 8 scénarios synthétiques | Cas de test couvrant gestion de patrimoine, marchés des capitaux, règles déterministes, recherche existante, hybride Kafka/Entra ID, mandat ambigu, contraintes contradictoires et information restreinte. |
| [`behavioral/frame-mandate/simulated-conversation-example-fr.md`](./behavioral/frame-mandate/simulated-conversation-example-fr.md) | **Illustration simulée (pédagogique)** | Exemple réaliste de dialogue de cadrage en français montrant le comportement cible — **clairement distinct de toute exécution réelle d'agent**. |
| [`human-protocols/frame-mandate-evaluation-rubric.md`](./human-protocols/frame-mandate-evaluation-rubric.md) | Grille d'évaluation humaine | Barème 0–3 sur 10 critères + 6 critères éliminatoires + fiche de séance reproductible. |
| [`human-protocols/frame-mandate-demo-guide.md`](./human-protocols/frame-mandate-demo-guide.md) | Guide pratique isolé (`REV-R12`, `REV-R12.1`) | Permet au product owner d'expérimenter `frame-mandate` en mode manuel (`synthetic-manual`) et en bac à sable isolé avec Claude Code (`synthetic-agentic`) sans jamais exposer `evals/` ni `docs/`. |
| [`human-protocols/run-isolated-frame-mandate-eval.sh`](./human-protocols/run-isolated-frame-mandate-eval.sh) | Script d'isolation fail-closed (`REV-R12.1`) | Source unique testable pour préparer, vérifier, lancer Claude Code dans le dossier temporaire vérifié et nettoyer uniquement le bac à sable de la séance. |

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
