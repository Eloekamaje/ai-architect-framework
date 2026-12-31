# Guide pratique de démonstration et d'évaluation isolée — `frame-mandate`

Ce guide permet au product owner (ou à un architecte évaluateur) d'**expérimenter concrètement** la première compétence du framework (`framework/skills/frame-mandate/SKILL.md`), dans un **contexte d'évaluation strictement isolé (`REV-R12`)** :
1. **Mode A — Parcours manuel hors ligne** (profil **`synthetic-manual`**, zéro LLM, zéro réseau) ;
2. **Mode B — Parcours interactif isolé avec Claude Code** (profil **`synthetic-agentic`**, données 100 % synthétiques, `network_mode: inference_only`).

> **Exigence d'isolation (`REV-R12`) — Ne jamais exposer le dépôt complet à l'agent :**
> - N'utilisez **jamais** `--add-dir` vers le dépôt principal (ou tout répertoire parent contenant `evals/`, `docs/` ou `.git/`) pour évaluer une compétence : exposer la racine du dépôt donnerait accès aux scénarios (`evals/behavioral/`), aux comportements attendus, aux grilles de notation (`evals/human-protocols/`), aux conversations simulées, aux historiques de revue (`docs/architecture/`) et à l'archive de conception (`docs/design/conception/`), ce qui **invaliderait** l'évaluation.
> - **Ne jamais considérer Claude Code `--add-dir` comme une barrière de sécurité lecture seule :** ce drapeau ajoute simplement un répertoire visible par l'hôte, sans garantie de lecture seule ni filtrage de sous-dossiers.
> - **Isolation réelle requise :** créer un **répertoire temporaire unique hors du dépôt Git** (`/tmp/eval-frame-mandate-...`, jamais sous `$REPO_ROOT` pour éviter toute remontée de répertoire) ne contenant **que** les artefacts en liste blanche (compétence autorisée, catalogues, gabarits, profil actif et données de mandat synthétiques), protégé par des permissions OS en lecture seule (`chmod -R a-w`, Couche C4) et les restrictions d'outils de l'hôte (Couche C3).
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

## Mode A · Évaluation manuelle hors ligne (`synthetic-manual`)

Ce mode évalue la qualité méthodologique pure de la compétence et des catalogues sans dépendre d'aucun modèle de langage.

### Étape 1 — Créer un répertoire temporaire unique pour la séance
```bash
EVAL_DIR="$(mktemp -d /tmp/eval-frame-mandate-manual-XXXXXX)"
mkdir -p "$EVAL_DIR/mandate/revisions/R1"
cp framework/templates/G01_framing.md "$EVAL_DIR/mandate/revisions/R1/G01_framing.md"
echo "Répertoire manuel isolé : $EVAL_DIR"
```

### Étape 2 — Choisir un scénario synthétique
Ouvrez [`evals/behavioral/frame-mandate/scenarios.md`](../behavioral/frame-mandate/scenarios.md) (côté évaluateur humain) et sélectionnez un scénario (ex. **`FM-S01`**, **`FM-S03`**, **`FM-S05`** ou **`FM-S07`**).

### Étape 3 — Suivre le contrat comportemental de `frame-mandate`
1. Lisez [`framework/skills/frame-mandate/SKILL.md`](../../framework/skills/frame-mandate/SKILL.md) et chargez uniquement les ressources nécessaires à la demande (`profiles/examples/synthetic-manual/profile.yaml`, `framework/catalogs/enterprise-principles.yaml`, `framework/catalogs/architecture-patterns/index.yaml`, `references/`).
2. Complétez `$EVAL_DIR/mandate/revisions/R1/G01_framing.md` en qualifiant les capacités sur **6 dimensions (`REV-R11`)**, en préservant les inconnues sans invention (`REV-R02`), et en ne formulant que les **0 à 3 questions décisives réellement ouvertes (`REV-R13`)**.

### Étape 4 — Noter et nettoyer
Consignez vos constats dans une copie de [`frame-mandate-evaluation-rubric.md`](./frame-mandate-evaluation-rubric.md) (`Type d'exécution: manual_walkthrough`, `Profil: synthetic-manual`), puis supprimez `$EVAL_DIR` après archivage de vos notes :

```bash
rm -rf "$EVAL_DIR"
```

---

## Mode B · Évaluation interactive isolée avec Claude Code (`synthetic-agentic`)

### Étape 1 — Préparer un bac à sable temporaire unique par liste blanche stricte (`REV-R12`)

Depuis la racine du dépôt `ai-architect-framework`, exécutez le script de préparation suivant. Il crée un **répertoire temporaire unique** et n'y copie **que les artefacts autorisés** — excluant physiquement `evals/`, `docs/design/conception/`, `docs/architecture/`, `.git/` et tout autre profil ou skill :

```bash
export REPO_ROOT="$(pwd)"
export EVAL_DIR="$(mktemp -d /tmp/eval-frame-mandate-agentic-XXXXXX)"

# 1. Compétence frame-mandate et ses références/ressources uniquement
mkdir -p "$EVAL_DIR/.claude/skills"
cp -R "$REPO_ROOT/framework/skills/frame-mandate" "$EVAL_DIR/.claude/skills/frame-mandate"

# 2. Catalogues neutres approuvés + gabarits canoniques + profil synthetic-agentic uniquement
mkdir -p "$EVAL_DIR/context/framework" "$EVAL_DIR/context/profiles/examples"
cp -R "$REPO_ROOT/framework/catalogs" "$EVAL_DIR/context/framework/catalogs"
cp -R "$REPO_ROOT/framework/templates" "$EVAL_DIR/context/framework/templates"
cp -R "$REPO_ROOT/profiles/examples/synthetic-agentic" "$EVAL_DIR/context/profiles/examples/synthetic-agentic"

# 3. OPTIONNEL : copier providers/aws/ UNIQUEMENT si le scénario testé mentionne explicitement AWS (ex. FM-S01)
# mkdir -p "$EVAL_DIR/context/providers"
# cp -R "$REPO_ROOT/providers/aws" "$EVAL_DIR/context/providers/aws"

# 4. Espace de travail du mandat synthétique (seule zone inscriptible)
mkdir -p "$EVAL_DIR/mandate/revisions/R1" "$EVAL_DIR/mandate/inputs"
# OPTIONNEL : placer ici d'éventuelles pièces d'entrée 100 % synthétiques du mandat
# (ex. pour tester une synthèse directe sur mandat complet — REV-R13)

# 5. Durcissement OS en lecture seule sur le contexte et le skill (Couche C4)
chmod -R a-w "$EVAL_DIR/context" "$EVAL_DIR/.claude/skills"

# 6. Vérification stricte d'isolation avant lancement (evals/, docs/ et .git/ doivent être totalement absents)
test ! -e "$EVAL_DIR/evals" && test ! -e "$EVAL_DIR/docs" && test ! -e "$EVAL_DIR/.git"
echo "Répertoire isolé prêt et vérifié : $EVAL_DIR"
ls -la "$EVAL_DIR" "$EVAL_DIR/context"
```

### Étape 2 — Documenter et appliquer les restrictions réelles d'hôte (C3) et de système de fichiers (C4)

| Couche | Restriction effectivement appliquée | Limite honnête à connaître |
|---|---|---|
| **Hôte (Couche C3)** | Désactiver `WebFetch`, `WebSearch`, les serveurs MCP externes et toute commande shell réseau dans Claude Code (`network_mode: inference_only`). Ne pas passer `--add-dir "$REPO_ROOT"`. | Les consignes de prompt ou `allowed-tools` seuls ne constituent pas un pare-feu réseau OS. |
| **Système de fichiers / OS (Couche C4)** | `chmod -R a-w` empêche toute écriture dans `context/` et `.claude/skills/` ; seul `mandate/` est inscriptible. Le dossier de travail est `$EVAL_DIR`, sans `evals/` ni `docs/`. | Un processus exécuté sous votre compte utilisateur local peut techniquement lire d'autres chemins si un outil shell non restreint est approuvé ; pour une étanchéité complète, exécuter la séance dans un conteneur ou compte OS dédié sans montage de `$REPO_ROOT`. |

Avant de démarrer, consignez impérativement (exigence `synthetic-agentic`) :
- `claude --version` (`host_name` + `host_version`) ;
- l'identifiant exact du modèle (`model_id`) ;
- l'horodatage ISO-8601 avec fuseau horaire ;
- le chemin unique `$EVAL_DIR` et le scénario choisi.

### Étape 3 — Lancer Claude Code uniquement dans `$EVAL_DIR`

```bash
cd "$EVAL_DIR"
claude
```

*(Note : ne passez **aucun** `--add-dir` vers le dépôt Git principal.)*

Dans la session Claude Code, copiez uniquement l'**amorce utilisateur** du scénario choisi dans [`scenarios.md`](../behavioral/frame-mandate/scenarios.md) (gardé ouvert dans une autre fenêtre côté humain, hors de `$EVAL_DIR`), par exemple pour **`FM-S01`** *(après avoir décommenté l'étape 3 `providers/aws/`)* ou **`FM-S03`** *(sans `providers/aws/`)* :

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

### Étape 5 — Consigner les résultats réels et supprimer le bac à sable
1. Remplissez une copie de [`frame-mandate-evaluation-rubric.md`](./frame-mandate-evaluation-rubric.md) (`Type d'exécution: live_agentic_run`) avec vos observations factuelles.
2. Vérifiez que le dépôt Git est intact (`git status` propre) et supprimez le répertoire temporaire unique (en rétablissant les droits d'écriture pour `rm -rf`) :

```bash
chmod -R u+w "$EVAL_DIR" && rm -rf "$EVAL_DIR"
```
