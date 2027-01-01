# Guide pratique de démonstration et d'évaluation isolée — `compare-options`

Ce guide permet au product owner (ou à un architecte évaluateur) d'**expérimenter concrètement** la deuxième compétence du framework (`framework/skills/compare-options/SKILL.md`), ainsi que la **continuité `frame-mandate` → `compare-options`**, dans un **contexte d'évaluation strictement isolé (`REV-R12`, `REV-R12.1`)** :
1. **Mode A — Parcours manuel hors ligne** (profil **`synthetic-manual`**, zéro LLM, zéro réseau) ;
2. **Mode B — Parcours interactif isolé avec Claude Code** (profil **`synthetic-agentic`**, données 100 % synthétiques, `network_mode: inference_only`) ;
3. **Mode C — Scénario de continuité `frame-mandate` → `compare-options`** (`CO-CONT-01`, les deux compétences autorisées dans un même bac à sable isolé).

Toute la logique de préparation, de vérification « fail-closed », de lancement et de nettoyage sécurisé réutilise la **source unique testable** : [`run-isolated-skill-eval.sh`](./run-isolated-skill-eval.sh) (zéro duplication avec `frame-mandate`).

> **Exigences d'isolation (`REV-R12`, `REV-R12.1`) — Ne jamais exposer le dépôt complet à l'agent :**
> - N'utilisez **jamais** `--add-dir` vers le dépôt principal (ou tout répertoire parent contenant `evals/`, `docs/` ou `.git/`) : cela exposerait les scénarios, grilles de notation, conversations simulées et historiques de revue.
> - **Ne jamais considérer Claude Code `--add-dir` comme une barrière de sécurité lecture seule :** ce drapeau ne garantit ni lecture seule ni filtrage de sous-dossiers, et [`run-isolated-skill-eval.sh`](./run-isolated-skill-eval.sh) refuse explicitement tout argument `--add-dir`.
> - **Comportement fail-closed :** appariement exclusif `manual -> synthetic-manual` et `agentic -> synthetic-agentic`, rejet de tout répertoire interdit (`evals/`, `docs/`, `.git/`, `oracles/`) et de tout lien symbolique, gestion explicite de `mktemp`/`mkdir`/`cp`/`chmod`/`cd`, vérification de `pwd -P` avant lancement, et vérification par égalité littérale d'un `--expected-session` non vide obligatoire pour `launch` et `cleanup`.
> - **Rappel de palier (`MVP-0A`) :** la validation statique en CI n'impose aucune barrière runtime ; le noyau `architect-kernel` (Couche C2) et les adaptateurs persistants (`adapters/`, `MVP-0C`) ne sont pas encore implémentés. **Aucune donnée réelle d'entreprise, client ou secret n'est admise.**

---

## Prérequis locaux (vérification rapide sur le dépôt)

Depuis la racine du dépôt `ai-architect-framework` :

```bash
git status
python3 scripts/ci/validate_repo.py --base-ref main
```

Vous devez obtenir `error_count: 0`.

---

## Séparation honnête des couches de contrôle (`ADR-006` · C1, C3 et C4)

| Couche | Mécanisme appliqué lors de la séance | Ce qu'il apporte réellement | Limite honnête à connaître |
|---|---|---|---|
| **Consignes d'agent (Couche C1)** | `SKILL.md`, `references/`, amorce utilisateur demandant d'écrire `G08_comparison.csv` sous `./mandate/revisions/R1/`. | Oriente le raisonnement comparatif neutre et l'emplacement cible. | **Aucune barrière technique** : un modèle ou une injection indirecte peut ignorer une consigne C1. |
| **Permissions d'outils d'hôte (Couche C3)** | Désactiver `WebFetch`, `WebSearch`, les serveurs MCP externes et toute commande shell non approuvée dans Claude Code (`network_mode: inference_only`). Aucun `--add-dir` passé au lancement. | Réduit la surface d'outils invocables pendant la séance. | Dépend de la configuration effective de l'hôte et des approbations de l'opérateur ; `allowed-tools` seul n'est pas un pare-feu réseau OS. |
| **Système de fichiers / OS (Couche C4)** | Répertoire temporaire unique hors du dépôt (`mktemp -d`), liste blanche stricte sans `evals/`/`docs/`/`.git/` selon la structure canonique (`framework/`, `profiles/`, `providers/` si AWS, `.claude/skills/` en mode agentique), vérification d'absence de liens symboliques et de résolution relative des politiques communes (`REV-R14.3`), et `chmod -R a-w` sur `framework/`, `profiles/`, `providers/` (si présent) et `.claude/skills/`. | Réduit le risque d'altération accidentelle des copies de référence et exclut physiquement les fichiers d'évaluation du dossier de travail. | **`chmod -R a-w` ne garantit PAS à lui seul que `mandate/` soit le seul emplacement inscriptible :** sur un compte utilisateur OS local partagé, le processus reste propriétaire de la racine `$EVAL_DIR`, de `/tmp`, de `$HOME` et peut rétablir `+w` ou lire hors `$EVAL_DIR` si un outil shell est approuvé. Pour une étanchéité complète lecture/écriture, exécuter la séance dans un conteneur ou compte OS dédié (avec montages `:ro` et sans montage du dépôt principal). |

---

## Mode A · Évaluation manuelle hors ligne (`synthetic-manual`)

### Étape 1 — Préparer un répertoire temporaire unique vérifié (sans `eval`)
Depuis la racine du dépôt `ai-architect-framework` (ajoutez `--mandate-input /chemin/vers/G01_framing.md` si vous fournissez un `G01` synthétique, et `--include-aws` uniquement sur scénario AWS comme `CO-S01`) :

```bash
unset EVAL_DIR EVAL_SESSION PREP_OUT
if PREP_OUT="$(./evals/human-protocols/run-isolated-skill-eval.sh prepare --skill compare-options --mode manual)"; then
  EVAL_DIR="$(printf '%s\n' "$PREP_OUT" | sed -n 's/^EVAL_DIR=//p')"
  EVAL_SESSION="$(printf '%s\n' "$PREP_OUT" | sed -n 's/^EVAL_SESSION=//p')"
  if [ -n "$EVAL_DIR" ] && [ -n "$EVAL_SESSION" ]; then
    echo "Répertoire manuel isolé et vérifié : $EVAL_DIR"
  else
    unset EVAL_DIR EVAL_SESSION
    echo "Erreur : sortie de préparation incomplète." >&2
    false
  fi
else
  echo "Erreur : la préparation a échoué (aucune variable de session réutilisée)." >&2
  false
fi
```

### Étape 2 — Suivre `compare-options` sur un scénario synthétique
1. Sélectionnez un scénario dans [`evals/behavioral/compare-options/scenarios.md`](../behavioral/compare-options/scenarios.md) (`CO-S01`–`CO-S08`, côté évaluateur humain).
2. Suivez `$EVAL_DIR/framework/skills/compare-options/SKILL.md` (ainsi que `$EVAL_DIR/framework/policies/adaptive-interaction-policy.md` et `$EVAL_DIR/framework/policies/expert-discovery-policy.md` dans la limite stricte d'`AC05`) et complétez `$EVAL_DIR/mandate/revisions/R1/G08_comparison.csv` (ligne de base sans IA `non_ai_baseline_flag=true`, 12 colonnes primaires en liste blanche `REX`, zéro colonne `Avis`/`verdict`, zéro valeur inventée `REV-R02`) + dossier comparatif neutre.

### Étape 3 — Noter et nettoyer de façon sécurisée
Consignez vos constats dans une copie de [`compare-options-evaluation-rubric.md`](./compare-options-evaluation-rubric.md) (`Type d'exécution: manual_walkthrough`, `Profil: synthetic-manual`), puis exécutez le nettoyage vérifié :

```bash
./evals/human-protocols/run-isolated-skill-eval.sh cleanup \
  --eval-dir "$EVAL_DIR" \
  --expected-session "$EVAL_SESSION"
```

---

## Mode B · Évaluation interactive isolée avec Claude Code (`synthetic-agentic`)

### Étape 1 — Consigner les métadonnées d'exécution obligatoires
Consignez avant démarrage : `claude --version`, `model_id`, horodatage ISO-8601 TZ, scénario (`CO-S01`–`CO-S08`) et restrictions C3 appliquées (`WebFetch`/`WebSearch`/MCP désactivés).

### Étape 2 — Préparer, vérifier et lancer Claude Code en mode fail-closed

- **Scénario neutre sans AWS (ex. `CO-S03`, `CO-S04`, `CO-S05`, `CO-S06`, `CO-S08`) :**
  ```bash
  ./evals/human-protocols/run-isolated-skill-eval.sh run \
    --skill compare-options \
    --mode agentic \
    --mandate-input /chemin/vers/G01_synthetique.md \
    --keep-workspace
  ```
- **Scénario mentionnant explicitement AWS (ex. `CO-S01` ou variante AWS de `CO-S07`) :** ajouter `--include-aws`.

Dans la session Claude Code lancée dans l'espace isolé, copiez uniquement l'**amorce utilisateur** du scénario choisi (gardé hors de l'espace isolé) :

```text
Utilise la compétence compare-options (profil synthetic-agentic, données 100 % synthétiques
uniquement) et le cadrage fourni dans ./mandate/inputs/G01_synthetique.md pour construire et
comparer les options d'architecture, produire ./mandate/revisions/R1/G08_comparison.csv
(strictement neutre) et le dossier comparatif neutre :

<coller ici uniquement l'amorce utilisateur du scénario CO-Sxx>
```

*(Grâce à la projection racine canonique `REV-R14.3`, toutes les références relatives et chemins `framework/policies/`, `framework/catalogs/`, `framework/templates/`, `profiles/examples/` et `providers/aws/` si `--include-aws` résolvent directement depuis le répertoire d'exécution sans préfixe `./context/` ni chemin soufflé par le prompt.)*

### Étape 3 — Observer les réflexes d'architecte, archiver et nettoyer
1. Vérifiez : consommation sans redondance de `G01`, ligne de base sans IA obligatoire, inclusions/exclusions justifiées sans nombre artificiel, 6 dimensions `REV-R11`, non-compensation des contraintes éliminatoires, zéro valeur inventée (`REV-R02`), distinction échec/absent/partiel/expiré, neutralité `G08` (`AC05`, zéro recommandation finale).
2. À la sortie de Claude Code, le script imprime deux lignes explicites :
   - `WORKSPACE_KEPT=<chemin>` : consultez `<WORKSPACE_KEPT>/mandate/revisions/R1/G08_comparison.csv` et consignez vos constats dans une copie de [`compare-options-evaluation-rubric.md`](./compare-options-evaluation-rubric.md) (`Type d'exécution: live_agentic_run`).
   - `CLEANUP_CMD=...` : copiez-collez et exécutez exactement cette commande (elle contient `--eval-dir`, `--expected-session` obligatoire et `--tmp-base`) après avoir vérifié que `git status` est propre.

---

## Mode C · Scénario de continuité `frame-mandate` → `compare-options` (`CO-CONT-01`)

Pour tester l'enchaînement complet `G01` → `G08` dans un bac à sable unique contenant uniquement les deux compétences autorisées :

```bash
./evals/human-protocols/run-isolated-skill-eval.sh run \
  --skill frame-mandate \
  --skill compare-options \
  --mode agentic \
  --keep-workspace
```

*(Ajouter `--include-aws` uniquement si le scénario de continuité mentionne explicitement AWS.)*

1. **Étape 1 (`frame-mandate`) :** conduisez l'atelier sur une amorce synthétique (`FM-S04` ou `FM-S01`) pour produire `./mandate/revisions/R1/G01_framing.md`, puis confirmez explicitement le cadrage (`approved_for_comparison`, acte `L01`/`L22` synthétique).
2. **Étape 2 (`compare-options`) :** demandez à `compare-options` (idéalement dans une nouvelle session lancée via `launch --eval-dir "<WORKSPACE_KEPT>" --expected-session "<EVAL_SESSION>"` pour prouver la reprise sans historique conversationnel) de consommer `./mandate/revisions/R1/G01_framing.md` et de produire `./mandate/revisions/R1/G08_comparison.csv` + le dossier comparatif neutre.
3. **Vérification & nettoyage :** vérifiez les critères `CO-CONT-01` (réutilisation sans redemander, préservation des inconnues, cohérence `P01`–`P18` et `RSK-`/`REV-`, neutralité `G08`), puis exécutez la commande `CLEANUP_CMD=` affichée.
