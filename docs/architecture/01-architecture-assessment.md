# 01 · Évaluation architecturale indépendante

**Base évaluée :** `docs/design/conception/` (v0.68, 30–31 décembre 2026)  
**Nature de l'exercice :** Revue architecturale indépendante sur pièces, complétée par une vérification directe des dépôts et documentations officiels des frameworks candidats.

---

## 1. Verdict global

La conception v0.68 de l'**Atelier Architecte IA** est exceptionnellement rigoureuse sur le plan du métier d'architecte de solutions IA, de la gouvernance des décisions et de l'épistémologie de la preuve. Contrairement à la majorité des frameworks agentiques du marché qui se concentrent sur la multiplication de personas et l'automatisation de prompts, la v0.68 pose les **bonnes fondations d'entreprise** :

- la vérité durable réside dans un **dossier versionné**, jamais dans un historique de chat ;
- toute recommandation repose sur des **preuves datées, bornées et révocables**, jamais sur des affirmations non sourcées ;
- la **solution sans IA** (règles, recherche lexicale, glossaire, maintien de l'existant) constitue la ligne de base obligatoire ;
- l'**autorité humaine** (`5L`, actes `L01`–`L28`) reste strictement séparée de l'avis généré par un outil ou un agent ;
- la **contre-revue indépendante** (`REX`, `AC05`) est traitée comme un contrôle structurel de premier ordre.

Toutefois, vue sous l'angle de l'**implémentabilité** et de l'**architecture logicielle pragmatique**, la conception v0.68 souffre d'un **excès de stratification accumulée** (de v0.20 à v0.68) et d'une **ambivalence non tranchée** entre deux architectures cibles : un progiciel transactionnel local (chapitres 16, 20, 21) et un kit de compétences Markdown léger (chapitres 22, 23).

**Verdict :** **Favorable sous conditions** — ne pas implémenter la v0.68 « en bloc », mais résoudre le schisme architectural par une approche hybride minimale (**Portable Agent Skills + Versioned Mandate Workspace + Thin Deterministic CLI Kernel**), assainir les collisions d'identifiants et séquencer l'effort par incréments prouvés.

---

## 2. Forces structurelles à préserver impérativement

| Force | Ancrage v0.68 | Pourquoi c'est un différenciateur clé |
|---|---|---|
| **Primauté du dossier sur la conversation** | `16G` (`16-02`), `14F`, `23A` | Rend le framework véritablement portable entre Claude Code, Copilot CLI et travail humain manuel ; immunise contre le verrouillage fournisseur. |
| **Séparation en 4 périmètres à cycles de vie distincts** | `14B`, `16G` (`16-03`), `23B` | Isole la *méthode* (lecture seule), le *contenu fournisseur* (veille datée), le *profil d'entreprise* (contraintes/autorités) et le *dossier de mandat* (preuves/révisions). |
| **Révocation et validité temporelle de premier ordre** | `10A`, `16B`, `17` (`F04`, `F06`), `AC08`, `AC20`, `AC22` | Capture des failles réelles d'entreprise (attestation expirée à midi, retrait reçu après restitution, décalage de propagation Kafka/index). |
| **Évaluation par segment et critères éliminatoires** | `7D`, `12`, `13`, `20A` (`SIM-12-01`) | Empêche qu'une bonne moyenne globale (`94,17 %`) ou un bon coût marginal (`13,33 CAD`) masque un échec critique ou un seuil métier manqué (`35/40 < 36/40`). |
| **Distinction stricte consigne LLM vs barrière technique** | `19A`, `21B`, `22B`, `22E` | Évite l'illusion de sécurité courante qui consiste à croire qu'un prompt système ou `allowed-tools` constitue un contrôle d'accès. |
| **Jeu de scénarios synthétiques réalistes** | `13`, `17/Exercice_Reprise_17.zip`, `19E`–`19F`, `20A`–`20B` | `SIM-12-01` (Gestion de patrimoine, `EX-17`) et `MC-01` (Marchés des capitaux, correction 102 → 99 sans antidatation) fournissent d'excellents oracles de test sans aucune donnée réelle. |

---

## 3. Remise en cause critique des hypothèses de la direction produit

La Mission 001 demande explicitement de **challenger les hypothèses de la direction produit** lorsque les faits techniques le justifient. Voici les cinq défis majeurs appuyés par des preuves vérifiées :

### Défi 1 — « Agent Skills + capacités natives suffisent initialement » (Option A pure de `23A`)

- **Constat factuel :** La spécification [Agent Skills](https://agentskills.io/specification) déclare `allowed-tools` comme *expérimental* ; la documentation officielle de GitHub Copilot CLI avertit explicitement que l'omission d'un outil dans `allowed-tools` *ne garantit pas* une demande de confirmation ; enfin, un LLM guidé par un fichier `SKILL.md` reste probabiliste face aux calculs (`35/40`), aux bornes d'intervalle semi-ouvert (`[09:30, 12:00)`), à la détection d'une préférence cachée dans un titre (`AC05`) ou à un conflit de révision concurrente (`TR26`).
- **Remise en cause :** L'Option A « purement textuelle » laisse tous les contrats `I01`–`I12` au statut `D` (*à développer*) dans `23/Capacites_ABC_23.csv` sans offrir aucune garantie reproductible.
- **Recommandation :** Associer dès l'Incrément 1 aux compétences `SKILL.md` un **noyau CLI déterministe mince** (sans daemon, sans base de données, sans appel LLM) qui valide mécaniquement les schémas du dossier, recalcule `G08`, vérifie les fenêtres de validité temporelle, protège la transition `TR26` par contrôle de version optimiste et vérifie la neutralité du paquet de contre-revue.

### Défi 2 — « Claude Code d'abord, GitHub Copilot CLI ensuite »

- **Constat factuel :** Les deux hôtes supportent désormais le format `SKILL.md` (Agent Skills), ce qui confirme la pertinence stratégique du format. **Cependant**, leurs mécanismes divergent fortement :
  - *Chemins de découverte :* Claude Code lit `.claude/skills/` (et `--add-dir`), tandis que GitHub Copilot CLI lit `.github/skills/`, `.claude/skills/` et `.agents/skills/` ;
  - *Extensions propriétaires :* Claude Code ajoute `context: fork`, `disable-model-invocation`, `agent`, `paths`, `when_to_use` et les hooks `PreSkillShellCommand` — **non portables** vers Copilot CLI.
- **Remise en cause :** Développer d'abord des skills « natifs Claude Code » en exploitant ses extensions frontmatter créerait immédiatement une dette de portabilité lors du passage à Copilot CLI.
- **Recommandation :** Concevoir dès le jour 1 des compétences **strictement conformes au sous-ensemble portable `agentskills.io`** (`name`, `description`, `license`, `compatibility`, `metadata`) dans un répertoire neutre `framework/skills/`, puis exposer deux adaptateurs minces et symétriques (`adapters/claude-code/` et `adapters/copilot-cli/`).

### Défi 3 — « Intégration optionnelle AWS AI-DLC comme premier candidat d'orchestration (Option B) »

- **Constat factuel :** L'inspection directe de `awslabs/aidlc-workflows` (`v2.12.0`, MIT-0) montre un moteur TypeScript déterministe (`core/tools/aidlc-orchestrate.ts`) pilotant 34 étapes et 15 agents centrés sur le **cycle de développement logiciel (SDLC)**, avec son propre fichier d'état `aidlc-state.md` et un graphe compilé `stage-graph.json`.
- **Remise en cause :** AI-DLC est remarquablement conçu pour *livrer du code*, mais sa sémantique de portes d'approbation SDLC diffère fondamentalement des actes de gouvernance d'architecture (`L01`–`L28`), et son fichier `aidlc-state.md` introduit un risque élevé de **double source de vérité** face au dossier de mandat.
- **Recommandation :** Emprunter dès maintenant les **patrons architecturaux** d'AI-DLC (séparation données/code, liaison asymétrique étape → agent, commande CLI déterministe stateless émettant des directives vérifiables), mais **différer toute intégration du moteur AI-DLC** tant qu'une expérimentation contrôlée (cf. seuil `23A`) ne prouve pas un défaut reproductible de coordination en Option A+.

### Défi 4 — « Intégration optionnelle BMAD Method (Option C) »

- **Constat factuel :** `bmad-code-org/BMAD-METHOD` (`v7.3.0`, MIT) a lui-même convergé vers la distribution de compétences via `npx skills add` + métadonnées de module + dossier d'exécution `_bmad/<code>/` + agent coordinateur « Chief of Staff » (`bmad`).
- **Remise en cause :** Puisque BMAD v7 repose déjà sur Agent Skills, empaqueter notre méthode en module BMAD n'apporte aucun contrôle d'accès ni aucune garantie de preuve supplémentaire, tout en ajoutant une dépendance Node/`npx` et un risque de conflit d'orchestration avec son agent `bmad`.
- **Recommandation :** Maintenir la **compatibilité de structure** (Agent Skills propres + séparation des personnalisations), s'inspirer du contrat de désinstallation avec aperçu à blanc (`dry-run`) et des pratiques d'évaluation de `bmad-eval`, mais réserver le packaging BMAD exclusivement aux entreprises déjà standardisées sur BMAD.

### Défi 5 — « Exiger les 18 cas d'acceptation locaux (`16F`) avant toute qualification initiale »

- **Constat factuel :** Les 18 cas locaux de `16/Acceptation_16F.csv` mélangent deux niveaux de complexité :
  - **9 cas fondamentaux de reprise décisionnelle fiable** (`AC01`, `AC03`, `AC04`, `AC05`, `AC08`, `AC09`, `AC10`, `AC13`, `AC20`), directement utiles à un architecte dès le premier jour ;
  - **9 cas avancés de coordination multi-lots, de comptabilité de capacité en minutes-personnes et de gestion de retours asynchrones** (`AC02`, `AC06`, `AC07`, `AC11`, `AC12`, `AC14`, `AC19`, `AC21`, `AC22`), qui supposent une machine à états complète de lots/tentatives/réservations (`TR07`–`TR22`).
- **Remise en cause :** Exiger un moteur complet de réservation de minutes-personnes (20 minutes disponibles, 2 demandes de 15 minutes indivisibles, arrêt à 6 minutes, restitution de 9 minutes) avant de livrer un premier outil utilisable sur un vrai mandat d'architecture est une forme de **sur-ingénierie prématurée**.
- **Recommandation :** Conserver intégralement les 18 cas locaux comme contrat cible du socle complet, mais les **phaser en deux paliers explicites** : Palier 1 (MVP-0, 9 cas fondamentaux de reprise et intégrité décisionnelle) puis Palier 2 (Coordination, capacité, relève avancée et incidents, 9 cas restants).

---

## 4. Identification de la complexité inutile et opportunités de réutilisation

### 4.1 Complexité inutile à élaguer ou différer

| Élément dans v0.68 | Diagnostic | Action recommandée |
|---|---|---|
| **11 personas spécialisés + 1 coordinateur** (`15B`) dès le MVP | Multiplier 12 fichiers d'agents dans Claude Code / Copilot CLI alourdit la maintenance, dilue le contexte et ne prouve aucun gain qualité avant mesure (`15G`). | Démarrer avec **1 point d'entrée architecte + 4 compétences cœur** et **1 rôle séparé de contre-revue (`REX`)** exécuté en session isolée ; introduire les spécialistes progressivement sur preuve de valeur. |
| **Grand livre transactionnel de minutes-personnes** (`10B`, `TR08`/`TR18`–`TR20`, `AC02`/`AC14`/`AC21`) | Sur-dimensionné pour un architecte travaillant en local avec un assistant CLI ; relève d'une plateforme de délégation multi-agents/FinOps ultérieure. | Différer à l'**Incrément 2** (Coordination et budgets) ; en Incrément 1, conserver un simple suivi déclaratif des estimations dans le dossier. |
| **19 objets relationnels normalisés** (`16B`) comme modèle physique initial | Transposer littéralement 19 tables/entités dans un premier MVP crée une application lourde inutilement couplée. | Projeter le sous-ensemble utile en **5 artefacts texte versionnés** (`mandate.yaml`, `revisions.yaml`, `evidence.csv`, `decisions.yaml`, `handover.md`) mappés bijectivement vers les invariants `16B`. |
| **458 pratiques AWS Well-Architected** (`7C`) chargées comme référentiel de base | Ne concerne que les mandats impliquant AWS ; charger ces matrices par défaut polluerait le contexte et imposerait une veille lourde. | Isoler strictement dans un **module fournisseur optionnel** (`providers/aws/`), activé uniquement si le mandat déclare une cible AWS. |
| **81 scripts Python historiques et copies en double** (`14A`) | Héritage de laboratoire (`atelier.py`, `claude_atelier.py`, `copilot_cli.py`, 47 copies Markdown) mentionné dans les anciens chapitres. | Archiver/ignorer pour l'implémentation ; repartir sur un dépôt propre sans dette historique. |

### 4.2 Opportunités concrètes de réutilisation

| Besoin | Réutilisation privilégiée | Ce qu'il faut éviter de reconstruire |
|---|---|---|
| Format et validation des compétences | **Agent Skills (`agentskills.io`)** + validateur officiel `skills-ref` | Ne pas inventer un format propriétaire de fiches de compétences ou un parseur custom. |
| Versionnement, historique immuable, diff et audit | **Git** (commits signés/datés, branches séparées pour propositions concurrentes, tags de révision `R1`/`R2`) | Ne pas construire un moteur d'historisation documentaire maison pour l'Incrément 1. |
| Validation de schémas structurés | **JSON Schema (Draft 2020-12)** pour les métadonnées YAML/JSON du dossier et des profils | Ne pas coder à la main des centaines de vérifications ad hoc de structure de fichiers. |
| Boucle agentique interactive et outils fichiers | **Claude Code** et **GitHub Copilot CLI** natifs | Ne pas développer de TUI, de boucle LLM ou d'orchestrateur d'outils maison en Phase 1. |
| Structure de revue en 3 temps (statique → sémantique → doc) | Patron d'**AWS Sample Architecture Review Agent** | Ne pas dépendre du code d'exemple CloudFormation/AgentCore, mais réutiliser exactement sa séparation règles déterministes / analyse LLM. |
| Flux de développement interne (Spec → Plan → Tâches) | Discipline méthodologique **GitHub Spec Kit** + `AGENTS.md` | Ne pas dupliquer `16B`–`16F` dans un second corpus normatif ; utiliser `16D`/`16F` comme source de vérité unique. |
| Patron de validation CLI stateless | Patron **AI-DLC** (outil CLI déterministe lisant l'état fichier et retournant un verdict structuré) | Ne pas forker le moteur TypeScript de 34 étapes SDLC d'AI-DLC. |

---

## 5. Recommandation pour le plus petit incrément fonctionnel de bout en bout (`MVP-0A` → `MVP-0B` → `MVP-0C`)

Pour valider **au plus tôt l'expertise architecturale** tout en préservant l'honnêteté technique (aucune garantie technique revendiquée avant son implémentation et son test), le premier palier `MVP-0` est découpé en **trois sous-incréments séquencés** (`10-incremental-implementation-roadmap.md`) :

### 5.1 Parcours métier démontré sur `SIM-12-01` et `MC-01`

1. **`MVP-0A` — Démonstration de valeur agentique :** exécution de bout en bout du mandat synthétique `SIM-12-01` (`G01`, `G08`, absence de `G09`, `H01`) à l'aide des **4 compétences Agent Skills portables**, des **4 gabarits canoniques**, des **catalogues d'architecture (`7A`/`7B`/`7D`/`5L`)**, des **références AWS Lens optionnelles (`providers/aws/`)** et des profils synthétiques (`synthetic-manual` / `synthetic-agentic`), suivie d'une **évaluation qualitative humaine (`Essai 0`)**. *(Sécurité obligatoire dès le Jour 1 : données synthétiques uniquement, zéro connecteur/réseau, isolement d'`evals/oracles/`, zéro garantie déterministe C2 revendiquée à ce stade.)*
2. **`MVP-0B` — Fiabilité déterministe (`synthetic-manual`) :** ajout des JSON Schemas (modèle d'état des preuves à **5 dimensions orthogonales** couvrant `AC04`), du **noyau CLI déterministe mince** conforme au **CLI Contract v1.0** (`ADR-007`), de la **publication transactionnelle par instantanés immuables + pointeur atomique `HEAD.json`** (`TR26`, `AC01`, reprise après crash), de la **projection par liste blanche `REX` excluant la colonne `Avis`** (`AC05` + 4 tests négatifs), et des tests TDD des **9 cas cœur** (`AC01`, `AC03`, `AC04`, `AC05`, `AC08`, `AC09`, `AC10`, `AC13`, `AC20`) + prérequis `AC17-core`.
3. **`MVP-0C` — Portabilité multi-hôtes (`synthetic-agentic`) :** livraison des **2 adaptateurs minces** (Claude Code et GitHub Copilot CLI), qualification complète d'**`AC17`** (reprise bidirectionnelle sans historique à droits réduits) et tests d'installation/retrait propre `--uninstall` sans perte du dossier.

### 5.2 Critères de succès consolidés (`MVP-0A` à `MVP-0C`)

1. **`MVP-0A` :** des architectes humains confirment la valeur d'expertise métier des livrables produits et retrouvent 5/5 éléments critiques lors d'`Essai 0` sans historique.
2. **`MVP-0B` :** 100 % des tests déterministes (`synthetic-manual`, incluant les 9 cas cœur, les 4 tests négatifs `AC05`, les tests de crash `HEAD.json` et le contrat CLI boîte noire) passent en CI hors ligne sans aucun modèle, dans le respect explicite du modèle d'enforcement en 5 couches (`09-security-and-governance-strategy.md`).
3. **`MVP-0C` :** reprise bidirectionnelle prouvée entre Claude Code, GitHub Copilot CLI et mode manuel (`AC17` complet) et retrait propre de chaque adaptateur sans altérer le dossier.
