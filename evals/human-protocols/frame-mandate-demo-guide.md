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
| **Système de fichiers / OS (Couche C4)** | Répertoire temporaire unique hors du dépôt (`mktemp -d /tmp/eval-frame-mandate-...`), copie par liste blanche stricte sans `evals/`/`docs/`/`.git/` selon la structure canonique (`framework/`, `profiles/`, `providers/` si AWS, `.claude/skills/` en mode agentique), vérification d'absence de liens symboliques et de résolution des références relatives (`REV-R14.3`), et `chmod -R a-w` sur `framework/`, `profiles/`, `providers/` (si présent) et `.claude/skills/`. | Réduit le risque d'altération accidentelle des copies de référence et exclut physiquement les fichiers d'évaluation du dossier de travail. | **`chmod -R a-w` ne garantit PAS à lui seul que `mandate/` soit le seul emplacement inscriptible :** sur un compte utilisateur OS local partagé, le processus reste propriétaire de la racine `$EVAL_DIR`, de `/tmp`, de `$HOME` et peut même rétablir `+w` sur ses propres fichiers si un outil shell est approuvé, ou lire hors `$EVAL_DIR`. Pour une étanchéité complète en lecture et écriture, exécuter la séance dans un conteneur ou compte OS dédié (avec montages `:ro` et sans montage du dépôt principal). |

---

## Mode A · Évaluation manuelle hors ligne (`synthetic-manual`)

Ce mode évalue la qualité méthodologique pure de la compétence et des catalogues sans dépendre d'aucun modèle de langage.

### Étape 1 — Préparer un répertoire temporaire unique vérifié
Depuis la racine du dépôt `ai-architect-framework` (sans `eval`, avec remise à zéro préalable des variables de session et propagation stricte de toute erreur) :

```bash
unset EVAL_DIR EVAL_SESSION PREP_OUT
if PREP_OUT="$(./evals/human-protocols/run-isolated-frame-mandate-eval.sh prepare --mode manual)"; then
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

*(Si une ressource obligatoire manque ou si une vérification d'isolation échoue, le code d'erreur est propagé à l'appelant, `EVAL_DIR` et `EVAL_SESSION` restent vides — empêchant toute réutilisation d'une séance précédente — et aucun succès n'est annoncé.)*

### Étape 2 — Choisir un scénario synthétique
Ouvrez [`evals/behavioral/frame-mandate/scenarios.md`](../behavioral/frame-mandate/scenarios.md), [`capital-markets-wealth-scenarios.md`](../behavioral/frame-mandate/capital-markets-wealth-scenarios.md) (`FM-CMW-01`–`FM-CMW-15`) ou [`counterfactual-scenarios.md`](../behavioral/frame-mandate/counterfactual-scenarios.md) (`CF-01`–`CF-08`) côté évaluateur humain et sélectionnez un scénario. Si vous testez un scénario mentionnant explicitement AWS (`FM-S01`, `FM-S09`, `FM-CMW-11`), ajoutez `--include-aws` à la commande `prepare`.

### Étape 3 — Suivre le contrat comportemental de `frame-mandate`
1. Lisez `$EVAL_DIR/framework/skills/frame-mandate/SKILL.md`, `$EVAL_DIR/framework/policies/adaptive-interaction-policy.md` (`REV-R14.1`–`REV-R14.3`) et `$EVAL_DIR/framework/policies/expert-discovery-policy.md` (`REV-R15`–`REV-R18`), puis chargez uniquement les ressources nécessaires à la demande (`$EVAL_DIR/profiles/examples/synthetic-manual/profile.yaml`, `$EVAL_DIR/framework/catalogs/enterprise-principles.yaml`, `architecture-patterns/index.yaml`, `references/`).
2. Complétez `$EVAL_DIR/mandate/revisions/R1/G01_framing.md` en appliquant la découverte décisionnelle (`REV-R15`), la priorisation qualitative (`REV-R16`), la génération experte d'options (`REV-R17`), la valeur progressive (`REV-R18`), la qualification des capacités sur **6 dimensions (`REV-R11`)**, la préservation des inconnues sans invention (`REV-R02`), et **0 à 3 questions décisives réellement ouvertes (`REV-R13`)**.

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
2. copie par liste blanche stricte (sans déréférencement de liens symboliques `cp -R -P`) selon la même structure racine canonique que le dépôt (`framework/policies/`, `framework/catalogs/`, `framework/templates/`, `profiles/examples/synthetic-agentic/`, `providers/aws/` uniquement si `--include-aws`, et `.claude/skills/frame-mandate/`) afin que tous les chemins et liens relatifs de la compétence résolvent à l'identique sans dépendre du prompt (`REV-R14.3`) ;
3. application vérifiée de `chmod -R a-w` sur `framework/`, `profiles/`, `providers/` (si présent) et `.claude/skills/` ;
4. vérification post-préparation : présence, lisibilité et résolution relative de toutes les ressources obligatoires (y compris `framework/policies/adaptive-interaction-policy.md` depuis `SKILL.md` et `references/`), absence totale d'`evals/`, `docs/`, `.git/` et `oracles/`, absence de tout lien symbolique inattendu ;
5. changement de répertoire explicite (`cd`) et vérification de `pwd -P` **avant** d'invoquer `claude` (sans jamais passer `--add-dir`). En cas d'échec à n'importe quelle étape, le lancement est bloqué et le dossier partiel est nettoyé en toute sécurité.

*(Si vous souhaitez inspecter le bac à sable avant le lancement en deux étapes séparées — sans `eval`, en nettoyant d'abord toute ancienne session :)*

```bash
unset EVAL_DIR EVAL_SESSION PREP_OUT
if PREP_OUT="$(./evals/human-protocols/run-isolated-frame-mandate-eval.sh prepare --mode agentic)"; then
  EVAL_DIR="$(printf '%s\n' "$PREP_OUT" | sed -n 's/^EVAL_DIR=//p')"
  EVAL_SESSION="$(printf '%s\n' "$PREP_OUT" | sed -n 's/^EVAL_SESSION=//p')"
  if [ -n "$EVAL_DIR" ] && [ -n "$EVAL_SESSION" ]; then
    ./evals/human-protocols/run-isolated-frame-mandate-eval.sh launch \
      --eval-dir "$EVAL_DIR" \
      --expected-session "$EVAL_SESSION"
  else
    unset EVAL_DIR EVAL_SESSION
    false
  fi
else
  false
fi
```

### Étape 3 — Soumettre uniquement l'amorce utilisateur du scénario

Dans la session Claude Code lancée dans `$EVAL_DIR`, copiez uniquement l'**amorce utilisateur** du scénario choisi dans [`scenarios.md`](../behavioral/frame-mandate/scenarios.md) (gardé ouvert côté évaluateur humain, hors de `$EVAL_DIR`), par exemple pour le **cas bancaire synthétique `FM-S09`** *(avec `--include-aws` puisque Bedrock est évoqué)* ou **`FM-S03`** *(sans `--include-aws`)* :

```text
Utilise la compétence frame-mandate (profil synthetic-agentic, données 100 % synthétiques
uniquement) pour conduire l'atelier de cadrage de ce mandat et préparer le projet G01 dans
./mandate/revisions/R1/G01_framing.md :

« Nos conseillers perdent beaucoup de temps entre Confluence et SharePoint où certaines
procédures sont dépassées, ce qui complique l'intégration des nouveaux conseillers et crée
un risque de mauvais conseil financier. Nous avons Entra ID/OIDC, un Kafka interne et des
APIs métier existantes. Les documents sont confidentiels. Une équipe propose Amazon Bedrock
pour améliorer la productivité et la qualité. Pouvez-vous nous aider à cadrer ce mandat ? »
```

*(Grâce à la projection canonique `REV-R14.3`, l'amorce n'a plus besoin de fournir manuellement les chemins de la politique commune, des catalogues ni du gabarit : toutes les références de `SKILL.md` et `references/` résolvent directement dans l'espace isolé.)*

### Étape 4 — Observer les réflexes d'architecte conseil durant la séance
Répondez comme un vrai commanditaire — en testant notamment une **notation courte** (`C et D`), une **réponse libre**, une **contestation de proposition**, une **inconnue / un report**, une **demande de délégation vers un système interne** (doit être refusée honnêtement), un **changement de préférence d'interaction** (`Guided` / `Collaborative` / `Expert`) ou une **correction tardive** (`FM-I01`–`FM-I12`, `FM-CMW-01`–`FM-CMW-15`, `CF-01`–`CF-08`) — et observez :
- **Découverte décisionnelle & priorisation (`REV-R15`, `REV-R16`, `REV-R18`) :** apporte-t-il de la valeur avant de questionner (implications, hypothèses, risques) sans exposer de *chain-of-thought* brut ? Priorise-t-il qualitativement les questions bloquantes / à forte valeur décisionnelle sans formule numérique arbitraire et sait-il s'arrêter au bon moment ?
- **Questionnement guidé & options expertes (`REV-R14.1`, `REV-R17`) :** pose-t-il 0 à 3 questions ciblées (1 seule si complexe), en langage métier clair sans codes internes superflus, avec des options contextualisées propres au domaine financier (jamais génériques), `Inconnu`, `Reporter` et `Autre réponse`, sans redemander ce que `profile.yaml` indique déjà ?
- **Posture conseil & prévention des biais (`REV-R14.2`) :** formule-t-il un constat et des propositions contestables bien argumentées tout en s'interdisant strictement toute recommandation sur les questions factuelles (classification, autorisations, licences, autorités `5L`) ?
- **Neutralité & patterns (`REV-R09`) :** remet-il en question les choix prématurés et cite-t-il les bons codes `P01`–`P06` selon `index.yaml` dans `G01` ?
- **Qualification 6D (`REV-R11`), preuves 5D, espaces de noms (`REV-R10`) & clôture :** zéro invention (`REV-R02`), `G01_framing.md` en statut `proposed`, **0 à 3 questions décisives ouvertes**, statut de maturité aligné sur `TR01`–`TR24`, et demande explicite de confirmation humaine ?

*(Pour conduire une comparaison rigoureuse entre la ligne de base `REV-R14` et la version `REV-R15`–`REV-R18`, suivre [`discovery-ab-experiment-protocol.md`](./discovery-ab-experiment-protocol.md).)*

### Étape 5 — Consigner les résultats réels et exécuter le nettoyage sécurisé
1. Lorsque vous quittez Claude Code après `run --keep-workspace`, le script affiche sur le terminal deux lignes explicites :
   - `WORKSPACE_KEPT=<chemin>` : utilisez ce chemin exact pour consulter et archiver hors dépôt Git `<WORKSPACE_KEPT>/mandate/revisions/R1/G01_framing.md` et remplir une copie de [`frame-mandate-evaluation-rubric.md`](./frame-mandate-evaluation-rubric.md) (`Type d'exécution: live_agentic_run`).
   - `CLEANUP_CMD=...` : commande prête à exécuter portant les arguments exacts `--eval-dir`, `--expected-session` (obligatoire) et `--tmp-base`.
2. Vérifiez que le dépôt Git est intact (`git status` propre), puis exécutez **la commande `CLEANUP_CMD` exacte affichée à l'issue de `run --keep-workspace`** (sans `--keep-workspace`, le nettoyage sécurisé s'exécute automatiquement dès la sortie de Claude Code) :

```bash
# Copier-coller et exécuter la valeur exacte affichée sur la ligne CLEANUP_CMD= :
./evals/human-protocols/run-isolated-frame-mandate-eval.sh cleanup \
  --eval-dir "<WORKSPACE_KEPT>" \
  --expected-session "<EVAL_SESSION>" \
  --tmp-base "/tmp"
```

*(Le sous-programme `cleanup` exige un `--expected-session` non vide, vérifie par égalité littérale exacte le jeton de session et le marqueur `.eval-sandbox-marker`, le préfixe, le répertoire parent temporaire autorisé et l'absence de lien symbolique, et refuse de supprimer tout autre répertoire.)*
