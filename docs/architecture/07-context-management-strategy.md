# 07 · Stratégie de gestion du contexte

La gestion du contexte est un pilier de qualité, de maîtrise des coûts et de sécurité. Ce document modernise le chapitre `6D` (*Gestion du contexte*, v0.39) en l'alignant sur la **divulgation progressive en 3 paliers d'Agent Skills**, la **séparation des 4 périmètres (`ADR-003`)**, et les **risques de fuite de contexte propres à Claude Code et GitHub Copilot CLI**.

---

## 1. Architecture de divulgation progressive en 3 paliers

Conformément à la spécification `agentskills.io` et à `6D` (§2), le contexte n'est jamais chargé « en bloc ». Chaque information appartient à un palier strict :

| Palier | Contenu chargé | Moment de chargement | Budget cible | Règle d'hygiène |
|---|---|---|---|---|
| **Palier 0 · Constantes de session** | Instructions minimales d'hôte (`AGENTS.md` court), état courant minimal (`mandate.yaml` : identité, classe, révision courante, statut d'incident). | Ouverture de session | **≤ 1 500 jetons** | Zéro exemple, zéro playbook complet, zéro pièce historique brute. |
| **Palier 1 · Métadonnées des skills** | Uniquement `name` et `description` des compétences installées (4 skills en MVP-0 ; max 12 en Phase 2). | Découverte au démarrage de l'hôte | **~100 jetons / skill** (~400 jetons en MVP-0) | Descriptions précises et mutuellement exclusives pour éviter les faux déclenchements. |
| **Palier 2 · Corps du skill actif** | Contenu complet du seul `SKILL.md` invoqué pour l'étape courante + fiche de relève `H01_handover.md`. | À l'activation explicite d'une compétence | **≤ 3 000 jetons** (plafond spec : 5 000 jetons / 500 lignes) | Décharger ou démarrer une nouvelle session au changement d'étape critique (en particulier avant `REX`). |
| **Palier 3 · Ressources à la demande** | Extraits ciblés de `references/` (un playbook précis `PB-XX`, un gabarit `GXX`, une section fournisseur `providers/aws/` uniquement si AWS) + **pièces primaires autorisées de la révision courante**. | Uniquement lorsqu'une question précise l'exige | Borné dynamiquement selon la fenêtre disponible | Profondeur de référence **1 niveau maximum** depuis `SKILL.md`. Jamais de chargement récursif de `docs/design/conception/`. |

---

## 2. Cloisonnement strict des 5 zones d'information (`6D` §3)

| Zone | Statut dans le contexte | Durée de vie | Ce qui ne doit JAMAIS y transiter |
|---|---|---|---|
| **1. Méthode (`framework/`)** | Lecture seule, palier 1–3 | Durable (versionné SemVer) | Données d'entreprise, exemples de clients, secrets, corrigés d'évaluation. |
| **2. Contenu fournisseur (`providers/`)** | Lecture seule, **exclu par défaut** | Chargé uniquement si `mandate.yaml` déclare le fournisseur | Référentiels d'un fournisseur non pertinent pour le mandat. |
| **3. Profil entreprise (`profiles/`)** | Lecture seule, résumé des contraintes applicables à la classe du mandat | Revalidé à chaque ouverture et reprise | Secrets, jetons, mots de passe, permissions copiées d'un autre mandat. |
| **4. Dossier de mandat (`mandate-workspace`)** | Pièces de la **révision courante uniquement** (+ pointeur vers parent si diff nécessaire) | Persistant dans Git ; isolé par mandat | Historique de chat brut, caches d'assistant, pièces retirées ou non autorisées. |
| **5. Étape de travail en cours** | Extraits temporaires, sortie CLI, calcul intermédiaire | **Éphémère** — purgé à la fin de l'étape | Ne jamais promouvoir automatiquement un brouillon d'étape en décision ou leçon (`I12`). |

---

## 3. Protocole de réduction et de compaction du contexte (Anti-perte d'invariants)

Lorsque la fenêtre de contexte approche de sa limite (ou lors d'une compaction manuelle entre phases, ex. passage de `frame-mandate` à `compare-options`), la réduction suit une hiérarchie stricte issue de `6D` (§4) :

### Ce qui doit TOUJOURS être préservé intact (non compressible / non résumable librement)
1. **Exclusions et gestes interdits** (ex. *« aucune écriture SI »*, *« aucune diffusion externe »*).
2. **Refus, pièces absentes, expirées ou révoquées** (ex. *« `G09` absente en `R1` »*, *« `EX-17` expirée à 12 h »*).
3. **Contradictions et objections critiques ouvertes** (y compris les avis minoritaires `REX`).
4. **Identifiants exacts de versions et horodatages avec fuseau** (`method_version`, `R1`/`R2`, `state_version`, intervalles `[start, end)`).
5. **Seuils éliminatoires et chiffres exacts vérifiés par le noyau CLI** (`35/40`, `226/240`, `0` erreur critique).

### Ce qui doit être écarté en premier lors d'une réduction
1. Sorties verbeuses d'outils déjà consolidées dans les fichiers du dossier.
2. Exemples pédagogiques, brouillons intermédiaires remplacés et reformulations redondantes.
3. Pièces déjà qualifiées dont la référence et le constat daté figurent dans `evidence.csv`.

**Règle d'or de la reprise propre :** plutôt que de s'appuyer sur l'auto-compaction opaque d'un assistant, l'architecte termine chaque jalon en exécutant `handover-and-resume` (qui écrit/met à jour `H01_handover.md` et valide le dossier via `architect-kernel validate`), puis ouvre une **nouvelle session vierge** pour le jalon suivant.

---

## 4. Prévention des fuites de contexte spécifiques aux hôtes

Les assistants CLI modernes injectent implicitement du contexte (fichiers parents, mémoire locale, onglets ouverts, historique shell). Voici les contre-mesures obligatoires par environnement (`14F`, `6D` §6) :

| Risque de fuite | Claude Code | GitHub Copilot CLI | Contre-mesure architecturale |
|---|---|---|---|
| **Lecture involontaire de corrigés ou d'un autre mandat** | Exploration de répertoires parents ou frères dans le dépôt. | Exploration de fichiers du workspace courant. | Ouvrir chaque session d'assistant avec le **CWD strictement positionné dans le dossier du mandat** (et pour `REX`, dans un répertoire temporaire isolé `/tmp/rex-<id>`). Ne jamais mélanger `evals/oracles/` dans le périmètre de travail. |
| **Pollution par `CLAUDE.md` ou instructions personnelles globales** | Chargement automatique de `~/.claude/CLAUDE.md`, `~/.claude/skills/` et règles globales. | Chargement automatique de `~/.copilot/skills/` et instructions personnalisées. | Documenter un mode d'exécution propre (ex. inspection `/skills`, désactivation des skills non pertinents lors des tests) et journaliser la liste des skills actifs dans les comptes rendus d'évaluation (`23/Essai_Reprise_23.csv`). |
| **Contamination par historique de conversation précédent** | Reprise d'une session (`--resume`) conservant une préférence initiale ou un droit révoqué. | Historique persistant de session CLI. | **Interdire `--resume`** pour toute reprise après changement de titulaire (`L05`), révocation (`I08`) ou contre-revue (`REX`) : toujours repartir d'une session neuve + `H01_handover.md`. |
| **Fuite via titres ou sorties de commandes shell** | Un `ls` ou `grep` affiche un titre protégé ou biaisé (`AC05`, `K07`). | Sorties de commandes terminal injectées dans le contexte. | Utiliser des **identifiants opaques/neutres** (`EV-001`, `OPT-B`) pour les pièces sensibles ou soumises à `REX` (`23B`, `11A`), validés par `architect-kernel check-neutrality`. |

---

## 5. Contrat de relève sans historique conversationnel (`H01_handover.md`)

Toute passation entre sessions, architectes ou outils (Claude Code ↔ Copilot CLI ↔ humain) s'appuie exclusivement sur `handover/H01_handover.md`, structuré en **7 blocs obligatoires** (~400–800 jetons maximum) :

1. **En-tête d'identité et versions :** `mandate_id`, `current_revision`, `state_version`, `method_version`, `profile_version`, `owner`, `handover_at` (ISO-8601 avec fuseau).
2. **Décision sollicitée et exclusions strictes :** question précise, autorité compétente (`5L`), gestes interdits.
3. **Inventaire des pièces attendues et statuts (`23B`) :** tableau compact `(piece_id, revision, role, neutral_ref, observed_at, validity_interval, status ∈ {present, absent, expired, access_denied, reconstructed}, dependencies)`. *Règle de confidentialité :* ne jamais mentionner l'existence d'une pièce à un destinataire qui n'est pas autorisé à en connaître l'existence (`23B`).
4. **Faits validés vs hypothèses et réserves ouvertes :** séparation visuelle explicite, liens vers preuves et objections `REX`.
5. **Dernière vérification déterministe :** empreinte/horodatage du dernier passage `architect-kernel validate` et écarts éventuels.
6. **Prochaine question décisive et action attendue :** unique étape suivante permettant de faire progresser ou clore l'arbitrage.
7. **Rappel de non-transitivité des droits :** mention explicite que cette fiche **ne transfère aucune autorisation** ; le repreneur doit revalider ses propres droits (`I03`, `I11`, `L05`) avant toute consultation ou restitution.

**Test de suffisance (`K05`) :** un second architecte recevant uniquement le dossier de mandat et `H01_handover.md` (sans historique de chat) doit retrouver **5 éléments sur 5** (objectif/exclusions, révision courante, pièces manquantes/expirées, réserves critiques ouvertes, autorité et prochaine action).
