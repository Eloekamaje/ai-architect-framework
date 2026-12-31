# 07 · Stratégie de gestion du contexte

La gestion du contexte est un pilier de qualité, de maîtrise des coûts et de sécurité. Ce document modernise le chapitre `6D` (*Gestion du contexte*, v0.39) en l'alignant sur la **divulgation progressive en 3 paliers d'Agent Skills**, la **séparation des 4 périmètres (`ADR-003`)**, le **modèle d'état des preuves à 5 dimensions (`ADR-002`)** et les **risques de fuite de contexte propres à Claude Code et GitHub Copilot CLI**.

---

## 1. Architecture de divulgation progressive en 3 paliers

Conformément à la spécification `agentskills.io` et à `6D` (§2), le contexte n'est jamais chargé « en bloc » :

| Palier | Contenu chargé | Moment de chargement | Budget cible | Règle d'hygiène |
|---|---|---|---|---|
| **Palier 0 · Constantes de session** | Instructions minimales d'hôte (`AGENTS.md` court), `HEAD.json` + `mandate.yaml` (identité, classe, révision courante, statut d'incident). | Ouverture de session | **≤ 1 500 jetons** | Zéro exemple, zéro playbook complet, zéro pièce historique brute. |
| **Palier 1 · Métadonnées des skills** | Uniquement `name` et `description` des compétences installées (4 skills en `MVP-0` ; max 12 en `MVP-1A`). | Découverte au démarrage de l'hôte | **~100 jetons / skill** (~400 jetons en `MVP-0`) | Descriptions précises et mutuellement exclusives. |
| **Palier 2 · Corps du skill actif** | Contenu complet du seul `SKILL.md` invoqué + fiche de relève `handover/H01_handover.md`. | Activation explicite d'une compétence | **≤ 3 000 jetons** (plafond spec : 5 000 jetons / 500 lignes) | Nouvelle session vierge au changement d'étape critique (obligatoire avant `REX`). |
| **Palier 3 · Ressources à la demande** | Extraits ciblés de `references/` (un playbook `PB-XX`, un gabarit `GXX`, un extrait du catalogue `7A`/`7B`, ou une section de `providers/aws/` **uniquement si le mandat cible AWS**) + **pièces primaires autorisées de la révision pointée par `HEAD.json`**. | Uniquement lorsqu'une question précise l'exige | Borné dynamiquement selon la fenêtre disponible | Profondeur **1 niveau maximum** depuis `SKILL.md`. Jamais de chargement récursif de `docs/design/conception/`. |

---

## 2. Cloisonnement strict des 5 zones d'information (`6D` §3)

| Zone | Statut dans le contexte | Durée de vie | Ce qui ne doit JAMAIS y transiter |
|---|---|---|---|
| **1. Méthode (`framework/`)** | Lecture seule, palier 1–3 | Durable (versionné SemVer) | Données d'entreprise, références clients, secrets, `evals/oracles/`. |
| **2. Contenu fournisseur (`providers/`)** | Lecture seule, **exclu par défaut** | Chargé uniquement si `mandate.yaml` déclare le fournisseur (ex. `aws`) | Référentiels d'un fournisseur hors périmètre. |
| **3. Profil (`profiles/`)** | Lecture seule (`synthetic-manual`, `synthetic-agentic`, ou `enterprise-approved` privé) | Revalidé à chaque ouverture et reprise | Secrets, jetons, permissions copiées d'un autre mandat. |
| **4. Dossier de mandat (`mandate-workspace`)** | Pièces de la révision pointée par **`HEAD.json`** uniquement (+ parent si diff nécessaire) | Persistant dans Git ; isolé par mandat | Historique de chat brut, caches d'assistant, répertoires `.staging/`, pièces révoquées. |
| **5. Étape de travail en cours** | Extraits temporaires, sortie JSON du CLI, brouillons | **Éphémère** — purgé en fin d'étape | Aucune promotion automatique d'un brouillon en décision ou leçon (`I12`). |

---

## 3. Protocole de réduction et de compaction du contexte (Anti-perte d'invariants)

### Ce qui doit TOUJOURS être préservé intact (non compressible / non résumable librement)
1. **Exclusions et gestes interdits** (*« données synthétiques uniquement »*, *« aucune écriture SI »*).
2. **État exact des preuves sur leurs 5 dimensions** (ex. `G09` `availability=absent`, `AC04` `completeness=partial` + `uncovered_scope`, `EX-17` `temporal_validity=expired` à `12:00`, pièce `authorization=revoked`, `G09` `provenance=reconstructed_draft`).
3. **Contradictions et objections critiques ouvertes** (y compris les avis minoritaires `REX`).
4. **Identifiants exacts de versions et horodatages avec fuseau** (`HEAD.json` `current_revision`/`state_version`, `method_version`, intervalles `[start, end)`).
5. **Seuils éliminatoires et chiffres exacts** (`35/40`, `226/240`, `0` erreur critique).

### Ce qui doit être écarté en premier
Sorties verbeuses d'outils déjà consolidées dans le dossier, brouillons intermédiaires remplacés, et extraits de pièces déjà référencées dans `evidence.csv`.

**Règle d'or :** plutôt que de compter sur l'auto-compaction opaque d'un assistant, clore chaque jalon par `handover-and-resume` (`H01_handover.md` mis à jour + `validate` en `MVP-0B+`), puis démarrer une **nouvelle session vierge**.

---

## 4. Prévention des fuites de contexte spécifiques aux hôtes (Couches C3 & C4)

| Risque de fuite | Claude Code | GitHub Copilot CLI | Contre-mesure architecturale effective |
|---|---|---|---|
| **Lecture involontaire de corrigés ou d'un autre mandat** | Exploration de répertoires parents/frères. | Exploration du workspace courant. | **Couche C4 (OS) :** positionner le CWD strictement dans le dossier du mandat (et dans `/tmp/rex-<id>` sans accès parent pour `REX`) ; placer `evals/oracles/` hors du périmètre monté/lisible de la session. |
| **Pollution par instructions personnelles globales** | Chargement de `~/.claude/CLAUDE.md` et `~/.claude/skills/`. | Chargement de `~/.copilot/skills/` et règles globales. | Profil d'évaluation propre documenté (`synthetic-agentic`), liste exacte des skills actifs consignée dans `Essai_Reprise_23.csv`. |
| **Contamination par session précédente** | `--resume` conservant une préférence ou un droit révoqué. | Historique persistant de session CLI. | **Interdire `--resume`** après relève (`L05`), révocation (`I08`) ou avant contre-revue (`REX`) ; toujours ouvrir une session vierge avec `H01_handover.md`. |
| **Fuite via titres, noms de fichiers ou colonnes CSV** | Sorties `ls`/`cat` exposant un titre ou la colonne `Avis` de `G08`. | Sorties terminal injectées dans le contexte. | Projection liste blanche (`prepare-blind-pack` excluant `Avis`), identifiants neutres (`EV-xxx`), `redact_existence_for_unauthorized: true` pour les pièces protégées. |

---

## 5. Contrat de relève sans historique conversationnel (`handover/H01_handover.md`)

Toute passation entre sessions, architectes ou outils (Claude Code ↔ Copilot CLI ↔ humain) s'appuie exclusivement sur `handover/H01_handover.md`, structuré en **7 blocs obligatoires** (~400–800 jetons maximum) :

1. **En-tête d'identité et pointeur courant :** `mandate_id`, `HEAD.current_revision`, `HEAD.state_version`, `HEAD.manifest_sha256` (dès `MVP-0B`), `method_version`, `profile_id` (`synthetic-manual` | `synthetic-agentic` | `enterprise-approved`), `owner`, `handover_at` (ISO-8601 + fuseau).
2. **Décision sollicitée et exclusions strictes :** question précise, autorité compétente (`5L`), gestes interdits.
3. **Inventaire des preuves selon les 5 dimensions orthogonales (`ADR-002`) :** tableau compact `(evidence_id, neutral_ref, availability, completeness, covered_scope/uncovered_scope, temporal_validity + interval, authorization, provenance)` — **règle de confidentialité :** toute pièce avec `redact_existence_for_unauthorized: true` est omise du bordereau remis à un destinataire non autorisé.
4. **Faits validés vs hypothèses et réserves ouvertes :** séparation visuelle explicite, liens vers objections `REX`.
5. **Dernière vérification :** mention explicite du niveau vérifié (*revue humaine seule* en `MVP-0A`, ou horodatage + code de sortie `architect-kernel validate` en `MVP-0B+`).
6. **Prochaine question décisive et action attendue :** unique étape suivante.
7. **Rappel de non-transitivité des droits :** `H01` **ne transfère aucune autorisation** ; le repreneur doit revalider ses propres droits (`I03`, `I11`, `L05`) avant toute consultation ou restitution.

**Test de suffisance (`K05`) :** un second architecte recevant uniquement le dossier et `H01_handover.md` sans historique doit retrouver **5 éléments sur 5** (objectif/exclusions, révision courante, état des pièces manquantes/partielles/expirées, réserves critiques ouvertes, autorité et prochaine action).
