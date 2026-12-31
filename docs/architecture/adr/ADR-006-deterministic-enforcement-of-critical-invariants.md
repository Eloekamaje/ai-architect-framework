# ADR-006 · Frontière stricte entre raisonnement assisté, validation déterministe et enforcement effectif

- **Statut :** `Proposed` (révisé suite à la revue architecturale PR #1 — Constats 2, 3 et 7)
- **Date :** 31 décembre 2026
- **Traçabilité conception v0.68 :** Opérationnalise `16B`–`16D`, `19A`, `21B`, `21D`, `22B`, `23C`, `AC01`–`AC22` ; traite `INC-02` et `INC-09`
- **Autorité requise :** Décideur d'architecture (`L22`) et Sécurité (`L07`)

---

## Contexte

Les modèles de langage (LLM) sont probabilistes et faillibles sur les calculs exacts, les intervalles temporels, la concurrence, les autorisations et la neutralité documentaire. Toutefois, introduire un outil CLI déterministe ne suffit pas non plus à empêcher un assistant IA qui dispose d'un accès direct au système de fichiers d'outrepasser le CLI. De plus, l'analyse du jeu de données `SIM-12-01` (`G08_Comparatif.csv`) montre qu'une recommandation peut se cacher **à l'intérieur même d'une colonne CSV** (`Avis`), rendant toute simple vérification de noms de fichiers insuffisante pour `AC05`.

## Décision

### 1. Séparation explicite en 5 niveaux d'enforcement (ne jamais confondre les garanties)

| Niveau | Mécanisme | Ce qu'il garantit | Ce qu'il NE garantit PAS |
|---|---|---|---|
| **1 · Consignes d'agent** | `SKILL.md`, `AGENTS.md`, prompts | Guidage méthodologique et structuration. | **Aucune barrière technique** ; contournable par hallucination ou injection de prompt. |
| **2 · Validation applicative déterministe (`MVP-0B`)** | `architect-kernel` CLI + JSON Schemas + CI | Vérification exacte des schémas, calculs `Decimal`, validité `[start, end)`, projection par liste blanche `REX`, intégrité `SHA-256` et publication atomique `HEAD.json` **lorsque la commande ou la CI est exécutée**. | **N'empêche pas** un assistant IA disposant d'outils shell/fichiers d'accéder directement au disque hors CLI. |
| **3 · Permissions d'outils d'hôte (`MVP-0C`)** | `.claude/settings.json`, hooks, approbations Copilot CLI | Réduit la surface d'outils invocables par l'assistant dans une session. | Non homogène entre hôtes ; peut être contourné par des approbations préexistantes (avertissement explicite Copilot CLI sur `allowed-tools`). |
| **4 · Permissions effectives OS / système de fichiers** | Répertoires isolés, `chmod a-w` sur révisions publiées, sandbox/conteneur sans réseau | **Seule barrière technique locale effective** empêchant physiquement la lecture d'`oracles/`, l'écriture dans `revisions/R1/` ou l'exfiltration réseau. | Ne couvre pas les identités d'entreprise ni les systèmes distants. |
| **5 · Autorisation d'entreprise (`MVP-1C`)** | IAM/Entra ID, ACL Git, protection de branches, passerelle API/MCP, DLP, politiques Cedar/OPA | Contrôle d'accès faisant foi sur données réelles, identités et dépôts d'entreprise. | Hors périmètre des phases synthétiques `MVP-0A`–`MVP-0C`. |

### 2. Neutralité de contre-revue `REX` par liste blanche de champs primaires (`AC05`, Constat 3)

La préparation du paquet de contre-revue (`architect-kernel prepare-blind-pack`) adopte une approche **refus par défaut / projection par liste blanche** :
- Ne copie **jamais** les fichiers bruts contenant des recommandations (`G09`, `decisions.jsonl`, `proposals/`, `.git/`, `evals/oracles/`).
- Projette le tableau comparatif `G08` en un fichier neutre `G08_measurements_blind.csv` contenant **exclusivement les colonnes primaires de mesure en liste blanche** (`campaign_id`, `variant_id`, `architecture_options_ref`, `standard_cases_total`, `standard_cases_passed`, `exception_cases_total`, `exception_cases_passed`, `critical_errors_count`, `total_cost_amount`, `currency`, `measurement_date`, `evidence_ref`), **excluant systématiquement la colonne `Avis` et toute colonne de verdict dérivé** (ex. `CAD par succès net admissible`).
- Applique ensuite `check-neutrality` sur les titres, noms de fichiers, métadonnées YAML et champs texte autorisés restants, accompagné de **tests d'acceptation négatifs** dédiés (`08-testing-and-agent-evaluation-strategy.md`).

### 3. Phasage honnête des garanties revendiquées (Constat 7)

- **`MVP-0A` (Démonstration de valeur agentique) :** **zéro garantie technique déterministe revendiquée** — sécurité assurée exclusivement par restriction stricte aux données synthétiques, absence de connecteurs/réseau et revue humaine.
- **`MVP-0B` (Fiabilité déterministe) :** les garanties applicatives déterministes (`AC01`, `AC03`, `AC04`, `AC05`, `AC08`, `AC09`, `AC10`, `AC13`, `AC20`, prérequis `AC17-core`) ne sont revendiquées qu'une fois les tests automatisés verts en CI (`synthetic-manual`).
- **`MVP-0C` (Portabilité multi-hôtes) :** les comportements réels d'hôtes et `AC17` complet sont qualifiés sous `synthetic-agentic`.
- **`MVP-1` (Industrialisation progressive) :** les 9 cas locaux restants (`AC02`, `AC06`, `AC07`, `AC11`, `AC12`, `AC14`, `AC19`, `AC21`, `AC22`), les évaluations EDD et, ultérieurement, les contrôles d'entreprise (`enterprise-approved`).

## Alternatives envisagées

| Alternative | Avantages | Inconvénients | Motif de rejet |
|---|---|---|---|
| **Liste noire de mots/colonnes pour `AC05`** | Simple à démarrer. | Fragile : toute colonne renommée (`Conclusion`, `Verdict`, `Recommandation`) ou colonne dérivée (`CAD par succès net admissible`) contourne le filtre. | Remplacé par une **liste blanche stricte** des champs primaires admissibles. |
| **Présumer que le CLI empêche les accès disques de l'assistant** | Simplifie le discours sécurité. | Faux techniquement : un agent disposant de `bash` ou `edit` contourne un CLI non imposé par l'OS. | Corrigé par le modèle explicite en 5 couches et les risques résiduels documentés. |

## Conséquences

### Positives
- Élimine toute illusion de sécurité entre consignes, validation applicative et barrières OS/entreprise.
- Ferme concrètement la faille de neutralité repérée dans `SIM-12-01` (`G08_Comparatif.csv` colonne `Avis`).

### Négatives et mitigations
- *Nécessite de maintenir un schéma strict des champs admissibles `G08` :* faible coût, forte valeur de non-régression, vérifié en CI par des tests négatifs.

## Conditions de réexamen et réversibilité

- **Réexaminer** lors de l'ajout de nouveaux types de pièces primaires soumises à `REX` (ajouter explicitement leurs champs en liste blanche avant ouverture).
- **Réversibilité :** les fonctions pures de validation et de projection sont indépendantes du transport et peuvent être réutilisées derrière un serveur MCP, une CI ou une passerelle d'entreprise.
