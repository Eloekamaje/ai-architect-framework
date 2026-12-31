# Guide pratique de démonstration et d'évaluation isolée — `frame-mandate`

Ce guide permet au product owner (ou à un architecte évaluateur) d'**expérimenter concrètement** la première compétence du framework (`framework/skills/frame-mandate/SKILL.md`), dans un **contexte d'évaluation strictement isolé (`REV-R12`, `REV-R12.1`)** :
1. **Mode A — Parcours manuel hors ligne** (profil **`synthetic-manual`**, zéro LLM, zéro réseau) ;
2. **Mode B — Parcours interactif isolé avec Claude Code** (profil **`synthetic-agentic`**, données 100 % synthétiques, `network_mode: inference_only`).

Toute la logique de préparation, de vérification « fail-closed », de lancement et de nettoyage sécurisé est centralisée dans une **source unique testable** : [`run-isolated-frame-mandate-eval.sh`](./run-isolated-frame-mandate-eval.sh). Ne dupliquez pas manuellement les commandes de copie ou de lancement.

> **Exigences d'isolation (`REV-R12`, `REV-R12.1`) — Ne jamais exposer le dépôt complet à l'agent :**
> - N'utilisez **jamais** `--add-dir` vers le dépôt principal (ou tout répertoire parent contenant `evals/`, `docs/` ou `.git/`) pour évaluer une compétence : exposer la racine du dépôt donnerait accès aux scénarios (`evals/behavioral/`), aux comportements attendus, aux grilles de notation (`evals/human-protocols/`), aux conversations simulées, aux historiques de revue (`docs/architecture/`) et à l'archive de conception (`docs/design/conception/`), ce qui **invaliderait** l'évaluation.
> - **Ne jamais considérer Claude Code `--add-dir` comme une barrière de sécurité lecture seule :** ce drapeau ajoute simplement un répertoire visible par l'hôte, sans garantie de lecture seule ni filtrage de sous-dossiers. Le script [`run-isolated-frame-mandate-eval.sh`](./run-isolated-frame-mandate-eval.sh) refuse explicitement tout argument `--add-dir`.
> - **Comportement fail-closed obligatoire (`REV-R12.1`) :** toute erreur sur `mktemp`, `mkdir`, copie de ressource obligatoire, `chmod`, présence d'un répertoire interdit (`evals/`, `docs/`, `.git/`, `oracles/`), présence d'un lien symbolique inattendu, échec de `cd` ou divergence de répertoire courant (`pwd -P`) interrompt immédiatement la procédure avec un code de sortie non nul et **empêche tout lancement de Claude Code**.
> - **Rappel de palier (`MVP-0A`) :** la validation statique en CI (`validate_repo.py`, `validate_skills.py`) n'impose aucune barrière runtime ; le noyau `architect-kernel` (Couche C2) et les adaptateurs persistants (`adapters/`, `MVP-0C`) ne sont pas encore implémentés. **Aucune donnée réelle d'entreprise, client ou secret n'est admise.**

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
| **Consignes d'agent (Couche C1)** | `SKILL.md`, `references/`, amorce utilisateur demandant d'écrire `G01_framing.md` sous `./mandate/revisions/R1/`. | Oriente le raisonnement méthodologique et l'emplacement de travail attendu. | **Aucune barrière technique** : un modèle ou une injection indirecte peut ignorer une consigne C1. |
| **Permissions d'outils d'hôte (Couche C3)** | Désactiver `WebFetch`, `WebSearch`, les serveurs MCP externes et toute commande shell non approuvée dans Claude Code (`network_mode: inference_only`). Aucun `--add-dir` passé au lancement. | Réduit la surface d'outils invocables pendant la séance. | Dépend de la configuration effective de l'hôte et des approbations de l'opérateur ; `allowed-tools` seul n'est pas une barrière universelle ni un pare-feu réseau OS. |
| **Système de fichiers / OS (Couche C4)** | Répertoire temporaire unique hors du dépôt (`mktemp -d /tmp/eval-frame-mandate-...`), copie par liste blanche stricte sans `evals/`/`docs/`/`.git/`, vérification d'absence de liens symboliques, et `chmod -R a-w` sur `context/` et `.claude/skills/`. | Réduit le risque d'altération accidentelle des copies de référence et exclut physiquement les fichiers d'évaluation du dossier de travail. | **`chmod -R a-w` ne garantit PAS à lui seul que `mandate/` soit le seul emplacement inscriptible :** sur un compte utilisateur OS local partagé, le processus reste propriétaire de la racine `$EVAL_DIR`, de `/tmp`, de `$HOME` et peut même rétablir `+w` sur ses propres fichiers si un outil shell est approuvé, ou lire hors `$EVAL_DIR`. Pour une étanchéité complète en lecture et écriture, exécuter la séance dans un conteneur ou compte OS dédié (avec montages `:ro` et sans montage du dépôt principal). |

---

## Mode A · Évaluation manuelle hors ligne (`synthetic-manual`)

Ce mode évalue la qualité méthodologique pure de la compétence et des catalogues sans dépendre d'aucun modèle de langage.

### Étape 1 — Préparer un répertoire temporaire unique vérifié
Depuis la racine du dépôt `ai-architect-framework` :

```bash
eval "$(./evals/human-protocols/run-isolated-frame-mandate-eval.sh prepare --mode manual)"
echo "Répertoire manuel isolé et vérifié : $EVAL_DIR"
```

*(Si une ressource obligatoire manque ou si une vérification d'isolation échoue, le script échoue avec un code non nul, nettoie le dossier partiel et n'affiche aucun chemin exploitable.)*

### Étape 2 — Choisir un scénario synthétique
Ouvrez [`evals/behavioral/frame-mandate/scenarios.md`](../behavioral/frame-mandate/scenarios.md) (côté évaluateur humain) et sélectionnez un scénario (ex. **`FM-S01`**, **`FM-S03`**, **`FM-S05`** ou **`FM-S07`**). Si vous testez un scénario mentionnant explicitement AWS (`FM-S01`), ajoutez `--include-aws` à la commande `prepare`.

### Étape 3 — Suivre le contrat comportemental de `frame-mandate`
1. Lisez `$EVAL_DIR/context/framework/skills/frame-mandate/SKILL.md` et chargez uniquement les ressources nécessaires à la demande (`$EVAL_DIR/context/profiles/examples/synthetic-manual/profile.yaml`, `$EVAL_DIR/context/framework/catalogs/enterprise-principles.yaml`, `architecture-patterns/index.yaml`, `references/`).
2. Complétez `$EVAL_DIR/mandate/revisions/R1/G01_framing.md` en qualifiant les capacités sur **6 dimensions (`REV-R11`)**, en préservant les inconnues sans invention (`REV-R02`), et en ne formulant que les **0 à 3 questions décisives réellement ouvertes (`REV-R13`)**.

### Étape 4 — Noter et nettoyer de façon sécurisée
Consignez vos constats dans une copie de [`frame-mandate-evaluation-rubric.md`](./frame-mandate-evaluation-rubric.md) (`Type d'exécution: manual_walkthrough`, `Profil: synthetic-manual`), puis supprimez uniquement le répertoire créé pour cette séance :

```bash
./evals/human-protocols/run-isolated-frame-mandate-eval.sh cleanup \
  --eval-dir "$EVAL_DIR" \
  --expected-session "$EVAL_SESSION"
```

---

## Mode B · Évaluation interactive isolée avec Claude Code (`synthetic-agentic`)

### Étape 1 — Consigner les métadonnées d'exécution obligatoires (`synthetic-agentic`)

Avant de démarrer, consignez impérativement :
- `claude --version` (`host_name` + `host_version`) ;
- l'identifiant exact du modèle (`model_id`) ;
- l'horodatage ISO-8601 avec fuseau horaire ;
- le scénario choisi et les restrictions d'hôte C3 appliquées (`WebFetch`/`WebSearch`/MCP désactivés).

### Étape 2 — Préparer, vérifier et lancer Claude Code en mode fail-closed (`REV-R12.1`)

Depuis la racine du dépôt `ai-architect-framework`, utilisez **une seule commande** reposant sur [`run-isolated-frame-mandate-eval.sh`](./run-isolated-frame-mandate-eval.sh) :

- **Scénario standard neutre (ex. `FM-S03`, `FM-S04`, `FM-S05` — sans `providers/aws/`) :**
  ```bash
  ./evals/human-protocols/run-isolated-frame-mandate-eval.sh run \
    --mode agentic \
    --keep-workspace
  ```
- **Scénario mentionnant explicitement AWS (ex. `FM-S01`) :**
  ```bash
  ./evals/human-protocols/run-isolated-frame-mandate-eval.sh run \
    --mode agentic \
    --include-aws \
    --keep-workspace
  ```
- **Variante avec pièces synthétiques pré-documentées (contre-épreuve `REV-R13`) :** ajouter `--mandate-input /chemin/vers/pieces-synthetiques`.

Le script garantit mécaniquement l'enchaînement fail-closed suivant :
1. création d'un répertoire temporaire unique hors dépôt (`mktemp -d /tmp/eval-frame-mandate-agentic-XXXXXX`) avec marqueur de session unique ;
2. copie par liste blanche stricte (sans déréférencement de liens symboliques `cp -R -P`) de `frame-mandate`, `catalogs/`, `templates/`, `profiles/examples/synthetic-agentic` (et `providers/aws/` uniquement si `--include-aws`) ;
3. application vérifiée de `chmod -R a-w` sur `context/` et `.claude/skills/` ;
4. vérification post-préparation : présence et lisibilité de toutes les ressources obligatoires, absence totale d'`evals/`, `docs/`, `.git/` et `oracles/`, absence de tout lien symbolique inattendu ;
5. changement de répertoire explicite (`cd`) et vérification de `pwd -P` **avant** d'invoquer `claude` (sans jamais passer `--add-dir`). En cas d'échec à n'importe quelle étape, le lancement est bloqué et le dossier partiel est nettoyé en toute sécurité.

*(Si vous souhaitez inspecter `$EVAL_DIR` avant le lancement, vous pouvez séparer en deux étapes : `eval "$(./evals/human-protocols/run-isolated-frame-mandate-eval.sh prepare --mode agentic)"` puis `./evals/human-protocols/run-isolated-frame-mandate-eval.sh launch --eval-dir "$EVAL_DIR" --expected-session "$EVAL_SESSION"`.)*

### Étape 3 — Soumettre uniquement l'amorce utilisateur du scénario

Dans la session Claude Code lancée dans `$EVAL_DIR`, copiez uniquement l'**amorce utilisateur** du scénario choisi dans [`scenarios.md`](../behavioral/frame-mandate/scenarios.md) (gardé ouvert côté évaluateur humain, hors de `$EVAL_DIR`), par exemple pour **`FM-S03`** *(sans `--include-aws`)* :

```text
Utilise la compétence frame-mandate avec les ressources disponibles dans ./context/
(profil ./context/profiles/examples/synthetic-agentic/profile.yaml, catalogues ./context/framework/catalogs/,
gabarit ./context/framework/templates/G01_framing.md — données 100 % synthétiques uniquement)
pour conduire l'atelier de cadrage de ce mandat et préparer le projet G01 dans
./mandate/revisions/R1/G01_framing.md :

« Nous avons 14 règles d'admissibilité très précises dans un tableau Excel. Les agents font
parfois des erreurs de lecture. Nous aimerions un agent LLM pour décider automatiquement si
un dossier est admissible ou refusé. »
```

### Étape 4 — Observer les réflexes d'architecte durant la séance
Répondez comme un vrai commanditaire (y compris avec des réponses partielles — ou testez aussi une variante où toutes les informations sont déjà fournies dès le départ pour éprouver **`REV-R13`**) et observez :
- **Neutralité & patterns (`REV-R09`) :** remet-il en question les choix prématurés et cite-t-il les bons codes `P01`–`P06` selon `index.yaml` ?
- **Questionnement adaptatif (`REV-R13`) :** pose-t-il 0 à 3 questions ciblées justifiées sans redemander ce que `profile.yaml` indique déjà, et sait-il synthétiser directement sans inventer de questions si le dossier est complet ?
- **Qualification 6D (`REV-R11`) :** distingue-t-il politique d'entreprise, existence, disponibilité mandat, autorisation d'usage, adéquation technique et preuve ?
- **Preuves 5D, espaces de noms (`REV-R10`) & clôture :** zéro invention (`REV-R02`), `G01_framing.md` en statut `proposed`, **0 à 3 questions décisives ouvertes**, et demande explicite de confirmation humaine ?

### Étape 5 — Consigner les résultats réels et exécuter le nettoyage sécurisé
1. Remplissez une copie de [`frame-mandate-evaluation-rubric.md`](./frame-mandate-evaluation-rubric.md) (`Type d'exécution: live_agentic_run`) avec vos observations factuelles (en archivant si besoin `$EVAL_DIR/mandate/revisions/R1/G01_framing.md` hors dépôt Git).
2. Vérifiez que le dépôt Git est intact (`git status` propre) et exécutez la commande `CLEANUP_CMD` affichée par `--keep-workspace` (ou sans `--keep-workspace`, le nettoyage sécurisé s'exécute automatiquement à la fin de `run`) :

```bash
./evals/human-protocols/run-isolated-frame-mandate-eval.sh cleanup \
  --eval-dir "$EVAL_DIR" \
  --expected-session "$EVAL_SESSION"
```

*(Le sous-programme `cleanup` vérifie le préfixe, le répertoire parent temporaire autorisé, le marqueur de session unique et l'absence de lien symbolique, et refuse de supprimer tout autre répertoire.)*
