# Évaluations comportementales et protocoles humains (`evals/`)

Ce répertoire rassemble les scénarios synthétiques, grilles d'évaluation humaine et guides de démonstration du palier **`MVP-0A`**, conformément à [`08-testing-and-agent-evaluation-strategy.md`](../docs/architecture/08-testing-and-agent-evaluation-strategy.md).

## 1. Inventaire courant (`Mission 002B-1` — `frame-mandate`)

| Artefact | Nature | Rôle |
|---|---|---|
| [`behavioral/frame-mandate/scenarios.md`](./behavioral/frame-mandate/scenarios.md) | 8 scénarios synthétiques | Cas de test couvrant gestion de patrimoine, marchés des capitaux, règles déterministes, recherche existante, hybride Kafka/Entra ID, mandat ambigu, contraintes contradictoires et information restreinte. |
| [`behavioral/frame-mandate/simulated-conversation-example-fr.md`](./behavioral/frame-mandate/simulated-conversation-example-fr.md) | **Illustration simulée (pédagogique)** | Exemple réaliste de dialogue de cadrage en français montrant le comportement cible — **clairement distinct de toute exécution réelle d'agent**. |
| [`human-protocols/frame-mandate-evaluation-rubric.md`](./human-protocols/frame-mandate-evaluation-rubric.md) | Grille d'évaluation humaine | Barème 0–3 sur 10 critères + 6 critères éliminatoires + fiche de séance reproductible. |
| [`human-protocols/frame-mandate-demo-guide.md`](./human-protocols/frame-mandate-demo-guide.md) | Guide pratique pas à pas | Permet au product owner d'expérimenter `frame-mandate` en mode manuel (`synthetic-manual`) et avec Claude Code (`synthetic-agentic`). |

---

## 2. Règles strictes d'honnêteté d'évaluation

1. **Séparation stricte simulé vs exécuté :** une illustration pédagogique rédigée à la main n'est **jamais** comptée comme résultat d'exécution d'un hôte ou d'un modèle réel.
2. **Séparation stricte des profils (`R01`, `R06`, `R06.1`) :**
   - `synthetic-manual` (`network_mode: offline`, zéro LLM) : revue manuelle et contrôles statiques locaux ;
   - `synthetic-agentic` (`network_mode: inference_only`, destinations épinglées, zéro Web, zéro SI réel) : essai interactif sur Claude Code (ou futur hôte qualifié) avec consignation obligatoire de `profile_id`, `host_name`, `host_version`, `model_id` et horodatage ISO-8601 avec fuseau horaire.
3. **Données 100 % synthétiques uniquement :** aucune donnée client réelle, confidentielle d'entreprise ni secret n'est admis dans ce répertoire.
4. **Rappel de palier `MVP-0A` :** la validation statique en CI ne remplace pas l'isolation runtime (Couches C3/C4/C5) et le noyau déterministe `architect-kernel` (Couche C2) est différé à `MVP-0B`.
