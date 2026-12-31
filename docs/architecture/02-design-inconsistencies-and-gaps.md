# 02 · Incohérences de conception et écarts résiduels

Ce document recense de manière factuelle et sourcée les contradictions internes, collisions d'identifiants, dérives documentaires et lacunes d'implémentation détectés dans la base `docs/design/conception/` (v0.68). Chaque écart est classé par sévérité et accompagné d'une résolution proposée avant le passage en implémentation.

---

## 1. Synthèse des constats par sévérité

| Sévérité | Nombre | Nature principale |
|---|---:|---|
| **Critique (bloquant avant implémentation)** | 4 | Schisme architectural Ch.16–21 vs Ch.22–23 ; lacune d'exécution déterministe des invariants `I01`–`I12` sous Option A ; absence de schéma physique du dossier de mandat ; 4 ADR `16G` non ratifiés dont `16-01` obsolète. |
| **Élevée (source de bugs ou d'erreurs de gouvernance)** | 6 | Collision quadruple d'identifiants `S*` ; collision `G10` ; divergence des activités MVP entre Ch.22B et Ch.23A/B ; dérive de versionnement `16E` ; sécurité non portable d'`allowed-tools` ; couverture partielle des tests d'évaluation agents. |
| **Modérée (dette documentaire et clarté)** | 5 | Références obsolètes aux 81 scripts Python historiques ; divergence de décompte des compétences (10 vs 12 vs 14) ; contexte `6D` calibré sur 32k jetons sans intégration Agent Skills ; portée réglementaire/métier (`F09`, `F10`) ouverte ; absence de politique SemVer. |

---

## 2. Incohérences critiques (à arbitrer avant tout code)

### INC-01 · Schisme de paradigme entre application logicielle (Ch. 16, 20, 21) et kit Agent Skills (Ch. 22, 23)

- **Sources concernées :**
  - `docs/design/conception/16/Specifications_16.md` (`16G`, ADR `16-01`), `20/Passage_Devin_20.md` (Lots 1–3), `21/Ingenierie_Agentique_21.md` (`21B`, « application locale modulaire »), `21/Livraisons_Devin_21.csv` (`D1`–`D6`).
  - `docs/design/conception/22/Strategie_Reutilisation_22.md` (`22B`, `22E`), `23/Decision_Produit_23.md` (`23A`, `23B`, Option A sans moteur).
- **Description de l'incohérence :** Les chapitres 16 à 21 décrivent une application logicielle autonome gérant un modèle de domaine de 19 entités et 26 transitions transactionnelles. Les chapitres 22 et 23 recommandent de distribuer d'abord des compétences Agent Skills + un dossier manipulé manuellement (Option A) sans développer d'application. La réconciliation `22F` affirme « conserver les contrats `16B` à `16F` » tout en différant la décision `16-01` de construire un noyau.
- **Impact :** Une équipe d'implémentation ne sait pas si elle doit coder les 6 livraisons `D1`–`D6` en application locale ou livrer uniquement des fichiers Markdown `SKILL.md`.
- **Résolution proposée :** Adopter **`ADR-001`** (remplaçant `16-01` pour l'Incrément 1) : compétences Agent Skills portables + dossier Git versionné + **noyau CLI déterministe mince** (sans daemon ni UI monolithique) garantissant les invariants critiques.

### INC-02 · Garantie non assurée des contrats `I01`–`I12` dans l'Option A

- **Sources concernées :** `docs/design/conception/23/Capacites_ABC_23.csv` (lignes 17–28), `23/Decision_Produit_23.md` (`23A`, `23C`), `16/Interfaces_16D.csv`.
- **Description de l'écart :** `Capacites_ABC_23.csv` classe **l'intégralité des 12 contrats (`I01` à `I12`)** en niveau `D` (*« contrôle applicatif à développer ou intégrer »*) dans les trois variantes A, B et C. Pourtant, `23A` propose l'Option A sans aucun composant exécutable, en s'appuyant sur la discipline humaine pour repérer une pièce manquante (`G09`).
- **Impact :** Dès qu'un assistant IA (Claude Code ou Copilot CLI) est mobilisé, un oubli de validité temporelle (`AC20` à midi), un titre biaisé envoyé à `REX` (`AC05`) ou une révision concurrente (`AC01`) ne dispose d'aucun garde-fou déterministe.
- **Résolution proposée :** Définir une frontière explicite (`ADR-006`) classant chaque invariant en *contrôle déterministe obligatoire dès l'Incrément 1* (CLI local) vs *contrôle différé à l'Incrément 2* vs *revue humaine souveraine*.

### INC-03 · Absence de schéma physique unifié entre `16B` (19 objets) et `23B` (fichiers du dossier)

- **Sources concernées :** `docs/design/conception/16/Dictionnaire_16B.csv` (19 objets typés avec clés composées, horodatages avec fuseau, intervalles bornés), `23/Decision_Produit_23.md` (`23B` : `mandat/index.csv`, `R1/G01.md`, `R1/G08.csv`, `R1/G09.md`, `releve.md`, `revisions.csv`), `13/SIM-12-01/` (fichiers `.txt` et `.csv` non normalisés).
- **Description de l'écart :** Aucun schéma technique (JSON Schema, format YAML frontmatter, conventions de nommage ISO-8601 avec fuseau, encodage UTF-8 sans BOM vs BOM présent dans les CSV de conception, séparateur `,` vs `;` vs `|`) n'est spécifié. On observe déjà trois séparateurs CSV différents dans la conception : `;` (`16/*.csv`, `23/*.csv`), `|` (`03_Playbooks/catalogue.csv`), et présence de BOM UTF-8 (`\ufeff`).
- **Impact :** Impossible d'écrire des tests de contrat reproductibles ni de garantir la portabilité inter-outils sans un schéma physique canonique.
- **Résolution proposée :** Standardiser le format physique du workspace (`ADR-002`) : instantanés immuables scellés + pointeur de publication atomique **`HEAD.json`**, métadonnées structurées en **YAML/JSON validé par JSON Schema (Draft 2020-12)**, tableaux de mesures en **CSV RFC 4180 (UTF-8 sans BOM, séparateur virgule)**, modèle d'état des preuves à **5 dimensions orthogonales** (`availability`, `completeness`, `temporal_validity`, `authorization`, `provenance`), textes narratifs en **Markdown + frontmatter YAML**, instants en **ISO-8601 avec décalage horaire explicite** (`2026-12-30T10:00:00-05:00`) et intervalles en objets `{start, end, start_inclusive, end_inclusive}`.

### INC-04 · Statut ouvert des 4 ADR `16G` (`F08`) et obsolescence partielle de `16-01`

- **Sources concernées :** `docs/design/conception/16/Specifications_16.md` (`16G`), `17/Registre_Gel_17.csv` (`F08`), `20/Passage_Devin_20.md`, `22/Strategie_Reutilisation_22.md` (`22F`), `23/Decision_Produit_23.md`.
- **Description de l'écart :** Les 4 décisions fondatrices `16-01` à `16-04` sont toutes au statut « Proposé / Ouvert ». De plus, `16-01` (« Application modulaire locale ») entre en friction directe avec `23A` sans qu'un ADR révisé ne formalise la transition.
- **Résolution proposée :** Les 7 ADR livrés dans `docs/architecture/adr/` (`ADR-001` à `ADR-007`) reprennent, réconcilient et soumettent explicitement ces arbitrages à la signature humaine (`L22`).

---

## 3. Incohérences élevées (collisions, glissements sémantiques, sécurité)

### INC-05 · Collision quadruple du préfixe d'identifiant `S*`

- **Sources concernées :**
  - `01_Cadrage/Competences.md` et `03_Playbooks/catalogue.csv` : `S1` à `S10` (10 opérations d'agent v0.4).
  - `7F/Sources_Veille_7F.csv` : `S01` à `S17` (17 sources de veille AWS et entreprise).
  - `8D/Catalogue_Sources_8D.csv` : `S01` à `S15` (15 sources de preuves d'entreprise).
  - `15/Catalogue_Skills_15.csv` : `S01` à `S12` (12 compétences réutilisables).
- **Preuve :** Le chapitre 15 lui-même (`15/Agents_et_competences_15.md`, ligne 7) reconnaît la collision et demande d'écrire `15 · S07 · 0.1`.
- **Résolution proposée :** Introduire des espaces de noms d'identifiants non ambigus et en anglais dans le dépôt d'implémentation :
  - Compétences : `SKL-01`..`SKL-12` (et slugs kebab-case conformes Agent Skills : `frame-mandate`, etc.) ;
  - Sources de preuves d'entreprise : `SRC-01`..`SRC-15` ;
  - Sources de veille fournisseur : `WCH-01`..`WCH-17` ;
  - Ne plus réutiliser les anciens codes `S1`–`S10` de v0.4 (maintenir une simple table de correspondance historique).

### INC-06 · Collision d'identifiant `G10` (Gabarit Trajectoire vs Fiche de relève)

- **Sources concernées :**
  - `7E/Gabarits/G10_Trajectoire.md` et `7E/Selection_Livrables_7E.csv` : `G10` = *Feuille de route et conditions de passage* (`T08`, `T11`).
  - `13/SIM-12-01/R1/G10_Reprise.txt`, `17/Exercice_Reprise_17.zip`, `20/Revue_Conceptuelle_20.md` (ligne 13) et `23/Decision_Produit_23.md` (ligne 32) : `G10` = *Fiche de relève / reprise de séance*.
- **Impact :** Confusion directe entre un livrable projet (trajectoire de mise en service) et un artefact transversal de continuité de mandat (contrat de relève). En outre, aucun gabarit canonique de fiche de relève n'existe dans `7E/Gabarits/`.
- **Résolution proposée :** Créer un identifiant dédié **`H01`** (`H01_handover.md`, contrat de relève formel structuré selon `23B` et `I11`) et réserver **`G10`** exclusivement à *Trajectoire et conditions de passage* (`7E`). Maintenir un alias documentaire pour l'exercice historique `17/Exercice_Reprise_17.zip`.

### INC-07 · Divergence de découpage des 4 activités MVP entre `22B` et `23A`/`23B`

- **Sources concernées :**
  - `22/Strategie_Reutilisation_22.md` (`22B`, lignes 39–44) : `Cadrer` (`S01`, `S02`), `Comparer` (`S05`, `S07`, `S08`), `Contredire et présenter` (`S09`, `S11`), `Reprendre` (`S03`, `S12`).
  - `23/Decision_Produit_23.md` (`23A` ligne 9, `23B` ligne 25) : point d'entrée « Reprendre un mandat » mobilisant `cadrer`, `comparer`, `contredire` et `transmettre`.
- **Écart :** Le quatrième skill change de nom et de rôle (`Reprendre` vs `transmettre`), et 3 des 12 compétences du chapitre 15 (`S04` Reconstituer un flux, `S06` Borner une investigation, `S10` Préparer la reprise) ne sont mappées à aucune activité MVP — alors que `S10` traite précisément la reprise après interruption ou relève !
- **Résolution proposée :** Stabiliser un découpage canonique des 4 compétences MVP dans la stratégie (`06-agent-and-skill-implementation-strategy.md`) :
  1. `frame-mandate` (`SKL-01`, `SKL-02`) → produit `G01` + `evidence.csv` ;
  2. `compare-options` (`SKL-05`, `SKL-07`, `SKL-08`) → produit `G08` ;
  3. `challenge-and-recommend` (`SKL-09`, `SKL-11`) → produit contre-avis neutre `REX` + projet `G09` ;
  4. `handover-and-resume` (`SKL-03`, `SKL-10`, `SKL-12`) → contrôle les remises, prépare la reprise `H01` et gère les révisions `R1 → R2`.

### INC-08 · Dérive des numéros de version dans `16E` et absence de matrice de compatibilité

- **Sources concernées :** `16/Configuration_16E.csv` (ligne 2 : `0.60 comme base documentaire`, ligne 11 : `précisions 16D en édition 0.62`), `20/Revue_Conceptuelle_20.md` (`20D`, ligne 67), `14/Portabilite_14.md` (`14G`).
- **Description de l'écart :** L'édition documentaire a progressé de `0.60` à `0.68`, mais `16E` fige toujours `0.60` sans définir de politique de versionnement sémantique (SemVer) ni de compatibilité ascendante entre versions de la méthode, des schémas de mandat et des adaptateurs.
- **Résolution proposée :** Dissocier définitivement la version de l'archive de conception historique (`design v0.68`) des versions SemVer indépendantes de l'implémentation (`method_version`, `schema_version`, `kernel_version`, `adapter_version`), déclarées dans un manifeste machine-lisible (`framework/manifest.json`).

### INC-09 · Limites sécuritaires non résolues des hôtes (`allowed-tools` et contexte implicite)

- **Sources concernées :** `22/Strategie_Reutilisation_22.md` (`22B`, ligne 46), `14/Portabilite_14.md` (`14F`), documentation officielle Claude Code et GitHub Copilot CLI.
- **Description de l'écart :** La conception note justement qu'`allowed-tools` n'est pas une barrière fiable, mais ne précise pas encore les **mécanismes concrets par hôte** pour empêcher : (a) l'exécution non sollicitée de commandes shell ou d'accès réseau ; (b) la lecture accidentelle de corrigés ou d'un avis initial lors d'une contre-revue `REX` dans un même répertoire de travail ; (c) l'injection de prompt indirecte contenue dans une pièce du mandat.
- **Résolution proposée :** Définir des mesures concrètes dans `09-security-and-governance-strategy.md` : isolation physique par répertoire de travail temporaire expurgé pour `REX`, profils de permissions explicites par hôte (`.claude/settings.json` restrictif sans réseau ni écriture hors dossier mandat, flags CLI Copilot), et validation déterministe des sorties avant toute transition.

### INC-10 · Déconnexion entre tests d'acceptation (`16F`), perturbations agents (`15`) et protocoles humains (`23`)

- **Sources concernées :** `15/Evaluation_Agents_15.csv` (`E01`–`E14`), `16/Acceptation_16F.csv` (`AC01`–`AC22`), `23/Essai_Reprise_23.csv`, `7D/Criteres_Evaluation_7D.csv` (`M7D-01`–`M7D-24`).
- **Description de l'écart :** Trois référentiels d'évaluation coexistent sans lien automatisable ni séparation claire entre : (1) ce qui relève de tests unitaires/contrat déterministes (TDD) ; (2) ce qui relève d'évaluations stochastiques d'agents LLM (EDD, `pass@k` / `pass^k`, anti-régression de prompts) ; (3) ce qui relève d'essais humains à l'aveugle. De plus, aucun cas de test explicite ne couvre encore l'injection de prompt indirecte dans une pièce de `SIM-12-01` ou `MC-01` (bien qu'évoquée dans `21D` et `19E`/`MC05`).
- **Résolution proposée :** Unifier les trois référentiels dans une pyramide TDD + EDD explicite (`08-testing-and-agent-evaluation-strategy.md`) avec une table de traçabilité croisée complète et l'ajout de cas adversariaux d'injection de prompt.

---

## 4. Incohérences modérées et écarts résiduels du registre de gel (`17`)

### 4.1 Autres écarts documentaires repérés

| ID | Constat | Source | Résolution |
|---|---|---|---|
| **INC-11** | Les playbooks (`03_Playbooks/PB-01.md` §6) et guides d'options (`07_Options/Claude_Code_v0.24.md`, `Copilot_v0.25.md`) contiennent encore des commandes Python historiques (`atelier.py`, `claude_atelier.py`, `copilot_cli.py`) et un modèle obsolète de *14 skills = 14 playbooks* (`pb-01`..`pb-14`), en contradiction avec `15` (12 compétences `S01`–`S12`) et `23` (4 activités MVP). | `PB-01.md`, `Claude_Code_v0.24.md`, `Copilot_v0.25.md`, `14A` | Préserver `docs/design/conception/` en archive lecture seule ; extraire des fiches propres dans `framework/` sans aucune référence aux scripts historiques. |
| **INC-12** | Le budget de contexte de `6D` est calibré sur un exemple de 32 000 jetons (v0.39) sans traduire la divulgation progressive à 3 niveaux de la spécification Agent Skills (~100 jetons métadonnées / <5 000 jetons `SKILL.md` / ressources à la demande). | `6D/Gestion_du_contexte_6D.md` (§4) | Refondre le budget de contexte dans `07-context-management-strategy.md` autour de la hiérarchie Agent Skills et de garde-fous mesurables par niveau. |
| **INC-13** | Les exercices historiques de `13/SIM-12-01/R1/` contiennent un fichier `G09_Note_Comite.txt` (omis intentionnellement dans `17/Exercice_Reprise_17.zip`) **et** le fichier `G08_Comparatif.csv` (`R1` et `R2`) inclut directement une colonne **`Avis`** (*« Étude ciblée »*, *« Écart critique »*) ainsi qu'une colonne dérivée `CAD par succès net admissible`. Sans projection sur liste blanche et séparation physique stricte, un agent ou contre-expert reçoit la recommandation directement dans le CSV (`AC05`). | `13/SIM-12-01/`, `17/Exercice_Reprise_17.zip`, `20/G09_SIM_12_01_R1.txt` | Isoler `evals/fixtures/blind/` d'`evals/oracles/` (Couche C4) et imposer en `MVP-0B` une **projection sur liste blanche stricte** des 12 colonnes primaires de mesure (`prepare-blind-pack` excluant `Avis` + 4 tests négatifs `AC05`). |
| **INC-14** | Aucun exemple de profil d'entreprise (`23B` : `profil/contraintes.md` et `autorites.csv`) n'est formalisé sous schéma strict dans la conception ; la distinction `mandatory / approved / preferred / unknown / forbidden` (`14D`) varie légèrement face à `23B` (`obligatoire / autorisé / inconnu / interdit`, omettant `préféré`). | `14/Portabilite_14.md` (`14D`), `23/Decision_Produit_23.md` (`23B`) | Harmoniser le vocabulaire d'énumération à 5 valeurs (`mandatory`, `approved`, `preferred`, `unknown`, `forbidden`) dans le schéma du profil d'entreprise, avec la règle invariante : *une préférence ne lève jamais une interdiction ni un état inconnu*. |
| **INC-15** | Les licences tierces citées dans `22/Comparaison_22E.csv` comportent des nuances critiques à suivre (ex. transition MIT → Apache-2.0 du dépôt MCP, `NOASSERTION` GitHub API sur `BMAD-METHOD` malgré un fichier `LICENSE` MIT, statut d'exemple sans release d'`aws-samples/sample-architecture-review-agent`). | `22/Comparaison_22E.csv`, `22/Sources_22.csv` | Documenter les versions exactes, empreintes et obligations de licence vérifiées au 31 décembre 2026 dans `04-technology-selection-and-alternatives.md`. |

### 4.2 État consolidé des réserves du registre de gel (`17/Registre_Gel_17.csv`)

Toutes les réserves `F01` à `F10` restent **ouvertes** sur le plan de la preuve exécutable (les rejeux de `20C` étaient sur table avec accès au corrigé) :

| ID | Objet | État v0.68 | Traitement dans la trajectoire d'implémentation |
|---|---|---|---|
| `F01` | Transition atomique `TR26` (`AC01`) et conflit concurrent `R1 → R2` | À rejouer | Couvert en **`MVP-0B`** par instantanés immuables + pointeur atomique `HEAD.json` + tests concurrence/crash. |
| `F02` | Demande de source hors périmètre en cours de lot (`AC19`) | À rejouer | Couvert en **`MVP-1A`** (machine à états complète des lots `TR12`/`TR16`/`TR17`/`TR20`/`TR13`). |
| `F03` | Disponibilité des 12 compétences en lecture sans délégation technique | À confirmer | 4 compétences cœur en lecture seule dès **`MVP-0A`**, décomposition complète des 12 en **`MVP-1A`**. |
| `F04` | Portée et fenêtre temporelle explicites d'`EX-17` (`10 h` vs `12 h`/`13 h`, `AC13`/`AC20`) | À rejouer | Couvert en **`MVP-0B`** par le modèle de preuve à 5 dimensions (`temporal_validity` `[start, end)`) et tests à `09:30`, `10:00`, `12:00:00` exact et `13:00`. |
| `F05` | Retrait simulé de modèle sans repli implicite (`AC06`) | À rejouer | Couvert en **`MVP-1A`** (profils de routage de modèle et bascule vers mode manuel seul). |
| `F06` | Trois instants distincts (effet, restitution, notification) et dérivé introuvable (`AC22`) | À rejouer | Modèle de trace à 2 instants (`occurred_at`, `received_at`) posé dès **`MVP-0B`** ; scénario complet `AC22` validé en **`MVP-1A`**. |
| `F07` | Abandon d'un lot réservé avant départ (`AC21`) | À rejouer | Couvert en **`MVP-1A`** avec le module de réservation de capacité. |
| `F08` | Ratification formelle des 4 ADR `16-01` à `16-04` | Ouvert | Repris et enrichis dans `docs/architecture/adr/` (`ADR-001` à `ADR-007`) pour décision humaine avant `MVP-0A`. |
| `F09` | Confirmation métier de la couverture bancaire (`GP`, `MC`, offre 36706) | Ouvert | Hors périmètre technique ; prérequis organisationnel obligatoire avant **`MVP-1C`** (`enterprise-approved`, `L28`). |
| `F10` | Applicabilité effective des 458 pratiques AWS (`7C`/`7F`/`10C`) par charge | Avant extension | Références documentaires isolées dans `providers/aws/` dès **`MVP-0A`** ; qualification effective obligatoire avant **`MVP-1B`/`1C`** sur toute charge AWS réelle. |
