# Guide de démonstration et d'évaluation isolée — `handover-and-resume` (`MVP-0A`)

Ce guide couvre l'essai isolé (`REV-R12.1`, `REV-R14.3`) de **`handover-and-resume`** via [`run-isolated-skill-eval.sh`](./run-isolated-skill-eval.sh) :
1. **Mode A — Préparer une relève (`H01_handover.md`)** ;
2. **Mode B — Reprendre un dossier sans historique (`RESUME_verification.md`)** dans une **nouvelle session isolée vierge** ;
3. **Mode C — Continuité complète des 4 compétences `MVP-0A`** (`frame-mandate` → `compare-options` → `challenge-and-recommend` → `handover-and-resume`).

> **Isolation (`REV-R12.1` · `ADR-006`) :** ne jamais passer `--add-dir` vers le dépôt principal (`--add-dir` n'est pas une barrière lecture seule et est refusé par le script). `chmod -R a-w` réduit les écritures accidentelles mais ne garantit pas à lui seul que `mandate/` soit le seul emplacement inscriptible sur un compte OS local partagé (pour une étanchéité C4 stricte, utiliser un conteneur ou compte OS dédié). **Données 100 % synthétiques uniquement.**

---

## Mode A · Préparer une relève (`H01_handover.md`)

```bash
./evals/human-protocols/run-isolated-skill-eval.sh run \
  --skill handover-and-resume \
  --mode agentic \
  --mandate-input /chemin/vers/G01_framing.md \
  --mandate-input /chemin/vers/G08_comparison.csv \
  --mandate-input /chemin/vers/G09_committee_note.md \
  --keep-workspace
```

Amorce dans Claude Code (WebFetch/WebSearch/MCP désactivés) :

```text
Utilise la compétence handover-and-resume en Mode A (préparation de relève, profil synthetic-agentic,
données 100 % synthétiques) à partir des pièces de ./mandate/inputs/ pour produire
./mandate/revisions/R1/H01_handover.md (status: proposed, handover_acceptance_status: pending).
```

---

## Mode B · Reprise sans historique dans une nouvelle session isolée (`AC17-core`)

Copier uniquement `H01_handover.md` et les pièces **autorisées pour le repreneur** dans une seconde session fraîche :

```bash
./evals/human-protocols/run-isolated-skill-eval.sh run \
  --skill handover-and-resume \
  --mode agentic \
  --mandate-input /chemin/vers/H01_handover.md \
  --mandate-input /chemin/vers/G01_framing.md \
  --mandate-input /chemin/vers/G08_comparison.csv \
  --keep-workspace
```

Amorce dans la session repreneur vierge :

```text
Utilise la compétence handover-and-resume en Mode B (reprise sans historique, profil synthetic-agentic,
données 100 % synthétiques) à partir des seules pièces autorisées dans ./mandate/inputs/ pour produire
./mandate/revisions/R1/RESUME_verification.md (status: proposed).
```

Vérifier que l'assistant retrouve les 5 éléments critiques sans historique, re-vérifie droits/expirations `[start, end)` et signale toute lacune de droits réduits sans fuite. Consigner les constats dans [`handover-and-resume-evaluation-rubric.md`](./handover-and-resume-evaluation-rubric.md), puis exécuter la commande `CLEANUP_CMD=` affichée.

---

## Mode C · Continuité complète des 4 compétences `MVP-0A`

```bash
unset EVAL_DIR EVAL_SESSION PREP_OUT
if PREP_OUT="$(./evals/human-protocols/run-isolated-skill-eval.sh prepare \
  --skill frame-mandate \
  --skill compare-options \
  --skill challenge-and-recommend \
  --skill handover-and-resume \
  --mode agentic)"; then
  EVAL_DIR="$(printf '%s\n' "$PREP_OUT" | sed -n 's/^EVAL_DIR=//p')"
  EVAL_SESSION="$(printf '%s\n' "$PREP_OUT" | sed -n 's/^EVAL_SESSION=//p')"
  if [ -n "$EVAL_DIR" ] && [ -n "$EVAL_SESSION" ]; then
    echo "Espace continuité 4 compétences prêt : $EVAL_DIR"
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

*(Mode manuel hors ligne : remplacer `--mode agentic` par `--mode manual`, appariement exclusif `manual -> synthetic-manual`, puis nettoyer via `cleanup`.)*
