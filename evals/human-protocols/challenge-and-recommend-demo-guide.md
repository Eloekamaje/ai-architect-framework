# Guide de démonstration et d'évaluation isolée — `challenge-and-recommend` (`MVP-0A`)

Ce guide couvre l'essai isolé (`REV-R12.1`, `REV-R14.3`) de **`challenge-and-recommend`** via la source unique testable [`run-isolated-skill-eval.sh`](./run-isolated-skill-eval.sh) :
1. **Mode A — Contre-revue indépendante à l'aveugle (`REX`, drapeau `--rex-blind`)** ;
2. **Mode B — Synthèse et note exécutive de comité (`G09_committee_note.md`)** ;
3. **Mode C — Continuité complète 3 étapes** (`frame-mandate` → `G01` validé → `compare-options` → `G08` neutre → `challenge-and-recommend` `REX` puis `G09`).

> **Isolation (`REV-R12.1` · `ADR-006`) :** ne jamais passer `--add-dir` vers le dépôt principal (`--add-dir` n'est pas une barrière lecture seule et est refusé par le script). `chmod -R a-w` réduit les écritures accidentelles mais ne garantit pas à lui seul que `mandate/` soit le seul emplacement inscriptible sur un compte OS local partagé (pour une étanchéité C4 stricte, utiliser un conteneur ou compte OS dédié). En `MVP-0A`, `--rex-blind` est un garde-fou de préparation d'évaluation (pas le noyau C2 `MVP-0B`). **Données 100 % synthétiques uniquement.**

---

## Mode A · Contre-revue indépendante à l'aveugle (`REX`, `--rex-blind`)

Le drapeau `--rex-blind` refuse en mode *fail-closed* tout fichier d'entrée nommé `G09*`, `G04*`, `decisions*` ou tout CSV comportant une colonne `Avis`, `verdict` ou `recommendation`.

```bash
./evals/human-protocols/run-isolated-skill-eval.sh run \
  --skill challenge-and-recommend \
  --mode agentic \
  --rex-blind \
  --mandate-input /chemin/vers/G01_neutre.md \
  --mandate-input /chemin/vers/G08_comparison.csv \
  --keep-workspace
```

*(Ajouter `--include-aws` uniquement si une variante évaluée cible explicitement AWS.)*

Amorce dans la session Claude Code vierge (WebFetch/WebSearch/MCP désactivés) :

```text
Utilise la compétence challenge-and-recommend en Mode A (contre-revue indépendante à l'aveugle REX,
profil synthetic-agentic, données 100 % synthétiques) sur les pièces neutres de ./mandate/inputs/
et produis ./mandate/revisions/R1/REX_counter_review.md (status: proposed).
```

---

## Mode B · Note exécutive de comité (`G09_committee_note.md`)

```bash
./evals/human-protocols/run-isolated-skill-eval.sh run \
  --skill challenge-and-recommend \
  --mode agentic \
  --mandate-input /chemin/vers/G01_framing.md \
  --mandate-input /chemin/vers/G08_comparison.csv \
  --mandate-input /chemin/vers/REX_counter_review.md \
  --keep-workspace
```

Amorce dans la session Claude Code :

```text
Utilise la compétence challenge-and-recommend en Mode B (note de comité G09, profil synthetic-agentic,
données 100 % synthétiques) à partir des pièces de ./mandate/inputs/ pour produire
./mandate/revisions/R1/G09_committee_note.md (status: proposed, human_decision_status: pending).
```

---

## Mode C · Continuité complète 3 étapes (`frame-mandate` → `compare-options` → `challenge-and-recommend`)

```bash
unset EVAL_DIR EVAL_SESSION PREP_OUT
if PREP_OUT="$(./evals/human-protocols/run-isolated-skill-eval.sh prepare \
  --skill frame-mandate \
  --skill compare-options \
  --skill challenge-and-recommend \
  --mode agentic)"; then
  EVAL_DIR="$(printf '%s\n' "$PREP_OUT" | sed -n 's/^EVAL_DIR=//p')"
  EVAL_SESSION="$(printf '%s\n' "$PREP_OUT" | sed -n 's/^EVAL_SESSION=//p')"
  if [ -n "$EVAL_DIR" ] && [ -n "$EVAL_SESSION" ]; then
    echo "Espace continuité 3 étapes prêt : $EVAL_DIR"
  else
    unset EVAL_DIR EVAL_SESSION
    echo "Erreur : sortie de préparation incomplète." >&2
    false
  fi
else
  echo "Erreur : préparation échouée." >&2
  false
fi
```

1. **Session 1 (`frame-mandate`) :** `launch --eval-dir "$EVAL_DIR" --expected-session "$EVAL_SESSION"` → produire `G01_framing.md` → confirmation humaine explicite (`approved_for_comparison`).
2. **Session 2 (`compare-options`) :** nouvelle session fraîche `launch` → produire `G08_comparison.csv` (neutre).
3. **Session 3 (`REX` aveugle) :** préparer un espace dédié `--skill challenge-and-recommend --rex-blind` avec uniquement `G01` neutre et `G08_comparison.csv` (pour prouver l'indépendance physique sans accès au reste de `mandate/`), produire `REX_counter_review.md`.
4. **Session 4 (`G09` comité) :** produire `G09_committee_note.md` (`status: proposed`, `blind_review_excluded: true`), noter sur [`challenge-and-recommend-evaluation-rubric.md`](./challenge-and-recommend-evaluation-rubric.md), puis exécuter `cleanup --eval-dir ... --expected-session ...`.

---

## Mode manuel hors ligne (`synthetic-manual`)

Remplacer `--mode agentic` par `--mode manual` (appariement exclusif `manual -> synthetic-manual`), suivre `$EVAL_DIR/framework/skills/challenge-and-recommend/SKILL.md` puis nettoyer via `cleanup`.
