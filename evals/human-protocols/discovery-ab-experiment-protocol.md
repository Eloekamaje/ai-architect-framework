# Protocole d'expérimentation comportementale comparative A/B à l'aveugle (`REV-R14` vs `REV-R15`–`REV-R18`, `REV-R19.1`, `REV-R19.2`)

> **Règle d'honnêteté absolue :** les contrôles statiques CI, les tests unitaires, les exemples scénarisés et les dialogues simulés **ne démontrent jamais une amélioration comportementale d'un modèle de langage**. Seule l'exécution réelle de ce protocole à l'aveugle sur des séances interactives isolées, notées avant levée d'anonymat par des architectes évaluateurs, permet de comparer rigoureusement les traitements `A` et `B`.

---

## 1. Objet de l'expérience comparative

Comparer de manière répétable, équitable et **véritablement à l'aveugle (`REV-R19.2`)** :
- **Traitement `A` (Ligne de base) :** `frame-mandate` avec **`REV-R14.1`–`REV-R14.3`** (commit de référence PR #5 `092d91d`, uniquement `adaptive-interaction-policy.md`).
- **Traitement `B` (Candidat enrichi) :** `frame-mandate` avec **`REV-R15`–`REV-R18`** (branche `feat/mission-002b1-2-expert-discovery`, ajoutant `expert-discovery-policy.md` et `expert-prioritization-and-option-generation.md`).

---

## 2. Contrôle strict des variables et isolation des séances (`REV-R19.2`)

Pour chaque paire d'essais comparés, maintenir **strictement identiques** :
1. **Information de partie prenante synthétique identique :** exactement la même amorce initiale, le même script de faits/inconnues/corrections tardives, les mêmes pièces `--mandate-input` et la même préférence d'interaction implicite (`Guided`, `Collaborative` ou `Expert`).
2. **Configuration de modèle et d'hôte identique :** exactement le même `host_name`, `host_version`, `model_id`, les mêmes paramètres de génération, les mêmes restrictions d'outils Couche C3 (`WebFetch`/`WebSearch`/MCP désactivés) et le profil **`synthetic-agentic`** (`network_mode: inference_only`).
3. **Séances fraîches indépendantes :** chaque exécution démarre dans un répertoire temporaire neuf créé par [`run-isolated-frame-mandate-eval.sh`](./run-isolated-frame-mandate-eval.sh), sans mémoire ni historique partagé entre deux séances, puis nettoyé via la commande exacte `CLEANUP_CMD`.
4. **Ordre d'exécution randomisé ou contrebalancé :** ne jamais exécuter systématiquement `A` avant `B`. L'opérateur d'expérience assigne aléatoirement ou de manière contrebalancée l'ordre d'exécution (`A→B` sur la moitié des paires, `B→A` sur l'autre moitié) afin de neutraliser les effets d'ordre et d'apprentissage côté opérateur/commanditaire simulé.

---

## 3. Séparation obligatoire des quatre niveaux d'évaluation (`REV-R19.1`)

Ne jamais confondre l'isolation au moment de l'exécution avec l'indépendance vis-à-vis du développement :

| Niveau | Source | Rôle et limite |
|---|---|---|
| **1. Exemples de développement** | `FM-CMW-01`, `FM-CMW-03`, `FM-CMW-06`, `FM-CMW-13` | Utilisés durant la mise au point des politiques ; **jamais** suffisants pour revendiquer une généralisation. |
| **2. Scénarios de régression (en dépôt)** | `FM-CMW-02`, `FM-CMW-04`, `FM-CMW-05`, `FM-CMW-07`, `FM-CMW-08`, `FM-CMW-09`, `FM-CMW-10`, `FM-CMW-11`, `FM-CMW-12`, `FM-CMW-14`, `FM-CMW-15` + contrefactuels `CF-01`–`CF-08` | Tous documentés dans ce dépôt : servent aux comparaisons A/B de régression et à la sensibilité aux contraintes matérielles. Ne constituent **pas** un jeu *holdout* indépendant du développement. |
| **3. Isolation au moment de l'évaluation (`REV-R12.1`, `REV-R14.3`)** | Exclusion physique d'`evals/`, `docs/` et `.git/` hors de `$EVAL_DIR` pendant la séance | Empêche l'agent évalué d'accéder aux scénarios/grilles pendant le test ; condition nécessaire mais **non suffisante** pour mesurer la généralisation hors échantillon. |
| **4. Scénarios *holdout* indépendants du développement** | **Externes au dépôt uniquement** — cas inédits rédigés et conservés par des évaluateurs humains indépendants (jamais générés ni versionnés dans ce dépôt) | **Seule base valide** pour évaluer la généralisation réelle hors des cas connus des auteurs des politiques. |

---

## 4. Protocole d'anonymisation et de notation véritablement à l'aveugle (`REV-R19.2`)

> **Interdiction d'étiquetage fixe :** ne **jamais** associer systématiquement `A` à `Session-X` ni `B` à `Session-Y`, et ne jamais exposer la version de méthode (`0.2.1-alpha.1` vs `0.2.2-alpha.1`), la branche, le SHA de commit ou l'étiquette de traitement dans le dossier remis à l'évaluateur avant la fin de la notation.

1. **Planification par l'opérateur d'expérience (distinct de l'évaluateur aveugle lorsque possible) :**
   - Tirer au sort ou contrebalancer l'ordre d'exécution (`A→B` ou `B→A`) pour chaque scénario retenu.
   - Générer pour **chaque** séance individuelle un **identifiant aléatoire opaque indépendant** (ex. `EVAL-7F2A`, `EVAL-3K9M`), sans lien alphabétique, numérique ni chronologique avec `A`/`B` ou avec l'ordre d'exécution.
   - Consigner la correspondance dans un **registre confidentiel séparé** conservé hors du dossier évaluateur : `anon_session_id`, `treatment (A|B)`, `commit_sha`, `method_version`, `execution_order (1|2)`, `host_name`, `host_version`, `model_id`, `profile_id`, `execution_timestamp_iso8601_tz`, `isolated_workspace_path`.
2. **Exécution isolée des deux séances fraîches :**
   - Pour chaque séance (dans l'ordre randomisé/contrebalancé), préparer un bac à sable vierge via :
     ```bash
     ./evals/human-protocols/run-isolated-frame-mandate-eval.sh run --mode agentic --keep-workspace
     ```
     *(Ajouter `--include-aws` uniquement si le scénario mentionne explicitement AWS, et de manière strictement identique pour les deux séances de la paire.)*
   - Archiver la transcription et le livrable `G01_framing.md` hors dépôt Git sous `anon_session_id`, puis exécuter immédiatement `CLEANUP_CMD`.
3. **Assainissement obligatoire des artefacts remis à l'évaluateur aveugle :**
   - Avant remise, vérifier qu'aucune métadonnée superflue ne révèle le traitement : masquer ou retirer `method_version` (`0.2.1-alpha.1` / `0.2.2-alpha.1`), les identifiants de commit/branche, le chemin de répertoire temporaire et toute mention explicite de `Traitement A/B`, `REV-R14` ou `REV-R15`–`REV-R18` dans le frontmatter de `G01_framing.md` et l'en-tête de transcription.
   - Présenter les séances à l'évaluateur dans un ordre aléatoire indépendant de l'ordre d'exécution.
4. **Notation complète AVANT toute levée d'anonymat :**
   - L'évaluateur (idéalement un architecte senior indépendant) remplit intégralement [`frame-mandate-evaluation-rubric.md`](./frame-mandate-evaluation-rubric.md) pour chaque `anon_session_id` (8 cartons rouges `ELIM-01`–`ELIM-08`, 12 dimensions cœur `/36`, 7 dimensions d'expérience de découverte avec pondérations expérimentales `20/15/20/15/10/10/10 %`, et inventaire des 8 défauts négatifs).
   - **Verrouillage des notes :** consigner et horodater toutes les grilles notées **avant** d'ouvrir le registre confidentiel de correspondance.
5. **Levée d'anonymat et test contrefactuel apparié (`CF-01`–`CF-08`) :**
   - Une fois les notes verrouillées, rapprocher `anon_session_id` du traitement `A` ou `B`.
   - Sur les paires contrefactuelles (`CF-01`–`CF-08`), vérifier séparément que les changements de contrainte unique modifient bien la prochaine question, les options proposées, les hypothèses, les risques et la direction architecturale **sans altérer les faits non liés**.

---

## 5. Interprétation, limites explicites et séparation compétence vs modèle (`REV-R19.2`)

- **Distinction obligatoire entre comportement de la compétence et comportement du modèle :** tout résultat observé reflète l'interaction conjointe entre les consignes portables (`SKILL.md` + `framework/policies/`) **et** les capacités propres de l'hôte et du modèle épinglé (`host_name`/`host_version`/`model_id`). Un progrès ou un défaut observé sur un modèle donné ne doit pas être attribué exclusivement à la compétence ni généralisé sans ré-essai sur un autre modèle ou une autre version d'hôte.
- **Ne jamais optimiser pour le nombre de questions :** une séance posant moins de questions mais manquant une incertitude critique (`Missing critical uncertainties`) ou concluant prématurément (`Premature discovery completion`) est **inférieure** à une séance posant une question décisive supplémentaire.
- **Calibration des pondérations expérimentales :** les poids provisoires (`20/15/20/15/10/10/10 %`) demeurent expérimentaux et doivent être calibrés après au moins 6 paires A/B notées à l'aveugle par au moins 2 architectes indépendants (mesure de concordance inter-évaluateurs).
- **Déclaration obligatoire des limites de l'évaluation :** tout compte rendu d'expérience doit consigner explicitement : taille d'échantillon, éventuelle variabilité du jeu de rôle commanditaire, sensibilité au couple hôte/modèle, séparation entre scénarios de régression en dépôt et cas *holdout* externes indépendants du développement, et absence d'extrapolation à des données ou environnements d'entreprise réels (`MVP-0A` synthétique uniquement).
