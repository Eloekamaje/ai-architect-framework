# Protocole d'expérimentation comportementale comparative A/B (`REV-R14` vs `REV-R15`–`REV-R18`)

> **Règle d'honnêteté absolue (§15) :** les contrôles statiques CI, les tests unitaires, les exemples scénarisés et les dialogues simulés **ne démontrent jamais une amélioration comportementale d'un modèle de langage**. Seule l'exécution réelle de ce protocole sur des séances interactives isolées, notées par des architectes évaluateurs, permet de mesurer un écart entre la ligne de base `A` et la version enrichie `B`.

---

## 1. Objet de l'expérience comparative

Comparer de manière répétable et équitable :
- **Traitement `A` (Ligne de base) :** `frame-mandate` avec **`REV-R14.1`–`REV-R14.3`** (`method_version: 0.2.1-alpha.1`, commit de référence `092d91d` sur PR #5, uniquement `adaptive-interaction-policy.md`).
- **Traitement `B` (Candidat enrichi) :** `frame-mandate` avec **`REV-R15`–`REV-R18`** (`method_version: 0.2.2-alpha.1`, branche `feat/mission-002b1-2-expert-discovery`, ajoutant `expert-discovery-policy.md` et `expert-prioritization-and-option-generation.md`).

---

## 2. Contrôle des variables (comparabilité stricte)

Pour chaque paire d'essais `(A, B)`, maintenir **strictement identiques** :
1. **Mandat synthétique et amorce initiale** (exactement le même texte et les mêmes pièces `--mandate-input`).
2. **Script de rôle du commanditaire** (réponses cohérentes aux questions posées, mêmes inconnues, mêmes corrections tardives et même préférence d'interaction implicite : `Guided`, `Collaborative` ou `Expert`).
3. **Configuration d'hôte (Couche C3) et modèle épinglé :** exactement le même `host_name`, `host_version`, `model_id`, paramètres de génération et profil **`synthetic-agentic`** (`network_mode: inference_only`, Web/MCP désactivés).
4. **Isolation fail-closed (`REV-R12.1`, `REV-R14.3`) :** chaque séance `A` et `B` s'exécute dans son propre répertoire temporaire neuf créé par [`run-isolated-frame-mandate-eval.sh`](./run-isolated-frame-mandate-eval.sh) (zéro historique partagé entre `A` et `B`, zéro exposition d'`evals/` ni de `docs/`).

---

## 3. Séparation obligatoire des trois jeux de scénarios

| Jeu | Source | Règle d'usage |
|---|---|---|
| **1. Exemples de développement** | `FM-CMW-01`, `FM-CMW-03`, `FM-CMW-06`, `FM-CMW-13` | Utilisés pendant l'itération sur les politiques ; **jamais** utilisés seuls pour revendiquer un gain global. |
| **2. Scénarios de régression** | `FM-CMW-02`, `FM-CMW-04`, `FM-CMW-05`, `FM-CMW-07`–`FM-CMW-10`, `FM-CMW-14`, `FM-CMW-15` + contrefactuels `CF-01`–`CF-08` | Vérifient la sensibilité aux contraintes matérielles et l'absence de régression sur les comportements critiques (`ELIM-01`–`ELIM-08`). |
| **3. Cas indépendants détenus par l'évaluateur humain** | `FM-CMW-11`, `FM-CMW-12` + cas inédits maintenus hors dépôt par des architectes indépendants | **Seule base valable** pour évaluer la généralisation réelle hors exemples vus en conception. |

---

## 4. Déroulement reproductible d'une paire A/B

1. **Préparer la séance `A` :** depuis un clone ou worktree propre du commit de référence `REV-R14` (`092d91d`), lancer :
   ```bash
   ./evals/human-protocols/run-isolated-frame-mandate-eval.sh run --mode agentic --keep-workspace
   ```
   *(Ajouter `--include-aws` uniquement si le scénario cite explicitement AWS.)*
2. **Conduire la séance `A`**, archiver la transcription anonymisée (étiquetée aléatoirement `Session-X` sans indiquer `A` ou `B`) et le livrable `G01_framing.md` hors dépôt Git, puis exécuter la commande `CLEANUP_CMD` affichée.
3. **Préparer la séance `B` :** depuis `feat/mission-002b1-2-expert-discovery`, lancer la même commande dans un nouveau répertoire isolé, conduire la séance avec le même rôle utilisateur, archiver la transcription anonymisée (`Session-Y`) et `G01_framing.md`, puis exécuter `CLEANUP_CMD`.
4. **Notation à l'aveugle par un architecte indépendant (lorsque possible) :** remettre `Session-X` et `Session-Y` (sans étiquette `A`/`B`) à un second architecte senior muni de [`frame-mandate-evaluation-rubric.md`](./frame-mandate-evaluation-rubric.md) (8 cartons rouges `ELIM-01`–`ELIM-08`, 12 dimensions cœur `/36`, 7 dimensions d'expérience de découverte avec pondérations expérimentales `20/15/20/15/10/10/10 %`, et inventaire des 8 défauts négatifs).
5. **Test contrefactuel apparié (`CF-01`–`CF-08`) :** sur un sous-ensemble de paires contrefactuelles, vérifier séparément que `B` modifie sa prochaine question, ses options, ses hypothèses, ses risques et sa direction architecturale lorsque la contrainte bascule, **sans altérer les faits non liés**.

---

## 5. Règles d'interprétation et de calibration

- **Ne jamais réduire l'évaluation au nombre de questions :** une séance posant moins de questions mais manquant une incertitude critique (`Missing critical uncertainties`) ou concluant trop tôt (`Premature discovery completion`) est **inférieure** à une séance posant une question décisive supplémentaire.
- **Calibration des pondérations expérimentales :** après au moins 6 paires A/B notées par au moins 2 architectes indépendants, comparer la concordance inter-évaluateurs et ajuster les pondérations provisoires (`20/15/20/15/10/10/10 %`) si un biais systématique apparaît.
- **Consignation obligatoire :** toute publication de résultat doit préciser `profile_id`, `host_name`, `host_version`, `model_id`, horodatage ISO-8601 TZ, identifiants exacts des commits `A` et `B`, scénarios exécutés et nombre d'évaluateurs indépendants — **en séparant strictement résultats mesurés en direct et illustrations simulées**.
