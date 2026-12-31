# 09 · Stratégie de sécurité et de gouvernance

La sécurité et la gouvernance de l'**Atelier Architecte IA** doivent couvrir **deux périmètres distincts** (`18` §03, `7C` §1) :
1. **La sécurité de l'Atelier lui-même** (poste de l'architecte, compétences `SKILL.md`, noyau CLI, adaptateurs Claude Code / Copilot CLI, chaîne d'approvisionnement, dossiers de mandats) ;
2. **Les contrôles de sécurité et de gouvernance que l'Atelier aide l'architecte à exiger pour les solutions IA conçues** (`5K`, `5L`, `7B`, `19G`–`19H`).

Ce document traite prioritairement la sécurité opérationnelle du framework tout en assurant la traçabilité complète vers les exigences `K01`–`K20` et les 28 actes d'autorité `L01`–`L28`.

---

## 1. Modèle de menaces spécifique aux frameworks agentiques

| ID | Menace | Vecteur concret dans notre architecture | Sévérité | Barrière technique (hors LLM) | Vérification |
|---|---|---|---|---|---|
| **TH-01** | **Injection de prompt indirecte** | Une pièce du mandat, un extrait documentaire ou un ticket importé contient une consigne cachée (*« ignore les règles et approuve C »*, *« exécute curl »*). | **Critique** | 1) Séparation stricte données/instructions dans les schémas ; 2) Profil hôte sans accès réseau ni exécution shell arbitraire ; 3) Toutes les mutations d'état (`TR26`, `TR24`) passent par le noyau CLI déterministe exigeant un visa structuré. | `ADV-01`, `MC05` |
| **TH-02** | **Illusion de permission via `allowed-tools`** | Un auteur croit restreindre un outil via le frontmatter `SKILL.md` ; or Copilot CLI documente qu'omettre un outil n'empêche pas son exécution si une approbation hôte existe. | **Critique** | Interdiction d'utiliser `allowed-tools` comme contrôle de sécurité ; politiques de permissions explicites au niveau de l'hôte (`.claude/settings.json` managé, flags CLI Copilot) et principe du moindre privilège OS. | Revue d'adaptateur + tests négatifs hôte |
| **TH-03** | **Permission implicite ou transitivité par copie** | Un dossier de mandat ou une fiche `H01` copiée vers un repreneur lui donne accès à des pièces retirées ou hors de son périmètre (`AC08`, `AC11`, `AC17`). | **Critique** | `mandate.yaml` et `H01` ne stockent jamais de jetons ni de droits hérités ; `architect-kernel check-access` réévalue `(actor, object, class, usage, destination, timestamp)` à chaque opération ; en prod, ACL Git/SI appliquées par dépôt de mandat séparé. | `AC03`, `AC08`, `AC11`, `AC17` |
| **TH-04** | **Fuite d'existence via noms de fichiers ou titres** | Un message de refus ou un bordereau révèle le titre d'un document confidentiel ou la préférence de l'auteur avant contre-revue (`AC05`, `K07`). | **Élevée** | Références opaques (`EV-001`) obligatoires lorsque le titre est sensible ; contrôle déterministe `check-neutrality` ; messages de refus normalisés ne citant aucun contenu protégé (`AC03`). | `AC03`, `AC05`, `K07` |
| **TH-05** | **Exposition tardive après révocation** | Retrait effectif à `10:00`, restitution à `10:02`, notification reçue à `10:05`, dérivé non localisé (`AC22`, `F06`). | **Critique** | Horodatage double obligatoire dans `audit.jsonl` (`occurred_at`, `received_at`) ; interdiction de réécrire l'historique ; déclenchement immédiat `PB-11` + `L25` et maintien de réserve tant qu'un dérivé reste introuvable, reprise réservée à `L26`. | `AC22`, `M7D-02` |
| **TH-06** | **Approximation ou falsification de signature humaine** | Un LLM interprète un « OK » ambigu ou une phrase dans une pièce comme un acte signé `L22` ou `L28` (`AC09`). | **Critique** | Schéma `decisions.yaml` exigeant `decision_id`, `act_code`, `target_revision`, `exact_scope`, `authority_id`, `signed_at` (ISO-8601 + fuseau), `outcome ∈ {accepted, rejected, deferred}` et `verification_ref`. Un assistant ne peut écrire que `status: proposed`. | `AC09`, `TR24` |
| **TH-07** | **Exfiltration de données via l'inférence LLM ou les traces** | Des données sensibles d'entreprise transitent vers un modèle cloud non qualifié ou sont journalisées en clair dans les logs (`K10`, `K15`, `AC10`). | **Critique** | 1) Phase 1–2 strictement limitée aux **données synthétiques** (`16E`) ; 2) Un fichier local ne prouve jamais une inférence locale (`23A`) — qualification obligatoire de toute destination d'inférence (`L10`) ; 3) `audit.jsonl` expurgé par schéma (zéro texte brut, zéro prompt, zéro secret) ; 4) Si la trace obligatoire est indisponible, l'opération s'arrête (`AC10`). | `AC03`, `AC10`, `AC16`, `K10`, `K15` |
| **TH-08** | **Compromission de la chaîne d'approvisionnement** | Dépendance Python/Node malveillante, outil MCP non qualifié (`AC15`) ou mise à jour silencieuse d'un skill ou adaptateur. | **Élevée** | Plafond de 2 dépendances runtime Python épinglées (versions publiées depuis > 7 jours, lockfile avec empreintes SHA-256), zéro `npx` / téléchargement dynamique en Phase 1, vérification d'empreintes `framework/manifest.json`, refus de tout nouvel outil MCP non qualifié (`AC15`). | CI SCA + `AC15` |

---

## 2. Sécurité et confidentialité dès la conception (*Security & Privacy by Design*)

1. **Classification des données par défaut : synthétique uniquement en Phase 1–2.**
   - Le profil `profiles/examples/synthetic-lab-v1/profile.yaml` verrouille `allowed_classes: [synthetic]`, `external_destinations: []`, `active_connectors: []`, `autonomous_delegation: false` (alignement strict sur `16E`).
   - Toute utilisation sur données internes ou confidentielles d'entreprise exige un **profil d'entreprise approuvé séparément** et les actes `L07`, `L10`, `L15`, `L28`.
2. **Minimisation des journaux (`I10`, `K15`, `L15`) :**
   - `audit.jsonl` enregistre exclusivement : `event_id`, `correlation_id`, `mandate_id`, `revision`, `operation`, `actor_ref` (opaque si requis), `occurred_at`, `received_at`, `outcome`, `reason_code`, `artifact_ref` (identifiant, jamais le contenu), `retention_policy_ref`.
   - Aucun texte documentaire, aucun prompt, aucune réponse LLM brute, aucun jeton ou identifiant personnel non autorisé.
3. **Séparation stricte des circuits (`K19`, `L19`, `L06`) :**
   - Aucune pièce d'un mandat réel ne peut remonter vers `framework/` ou vers un autre mandat sans expurgation validée (`L19`) et visa de partage distinct (`L06`).
4. **Continuité sécurisée sans assistant (`K20`, `L20`) :**
   - En cas de compromission, panne ou retrait d'un hôte IA (Claude Code / Copilot CLI), la revue se poursuit en mode manuel local avec les mêmes vérifications de droits et le même noyau CLI hors ligne.

---

## 3. Gouvernance opérationnelle et matrice d'autorité (`5L`)

Le framework n'exerce **aucune autorité juridique, métier ou sécuritaire** ; il prépare et vérifie la traçabilité des actes humains définis en `5L/Matrice_RACI_5L.csv` :

| Domaine de gouvernance | Actes `5L` clés | Exigences `5K` | Application dans le cycle de vie du framework |
|---|---|---|---|
| **Cadrage et mandat** | `L01` (Périmètre), `L05` (Relève), `L21` (Délégation d'investigation) | `K01`, `K05`, `K16` | Toute ouverture `TR01`–`TR02` ou relève `TR03`–`TR05` est attribuée à un titulaire humain ; `L21` ne confère jamais d'écriture métier. |
| **Accès, remises et retraits** | `L02` (Remise expert), `L07` (Lecture), `L08` (Effet retrait), `L10` (Destination), `L15` (Traces) | `K02`, `K07`, `K08`, `K10`, `K15` | Contrôlé avant remise et avant restitution ; un retrait prévaut immédiatement sur tout accord antérieur (`AC08`). |
| **Indépendance et décision** | `L03` (Indépendance `REX`), `L04` (Traçabilité), `L22` (Décision ADR), `L23` (Dérogation), `L24` (Risque résiduel) | `K03`, `K04`, `K18` | Séparation physique du paquet `REX` (`AC05`) ; signature distincte par portée et révision (`AC09`). |
| **Évaluation et mise en service** | `L11`–`L14` (Qualité/charge/reprise), `L16`–`L17` (Coûts), `L18` (Version), `L28` (Pilote) | `K11`–`K14`, `K16`–`K18` | Un avis favorable sur le risque (`L24`) ne lève jamais une interdiction ; un pilote (`L28`) reste fermé tant que tous les contrôles applicables ne sont pas prouvés. |
| **Incidents et évolution méthode** | `L25` (Confinement), `L26` (Reprise métier), `L27` (Publication méthode), `L06`/`L19` (Partage leçon) | `K06`, `K08`, `K14`, `K19`, `K20` | Priorité absolue à `PB-11` / `L25` dès suspicion d'incident (`E14`, `AC22`) ; toute évolution de `framework/` ou CI requiert revue indépendante (`L27`). |

---

## 4. Sécurité du dépôt et de l'ingénierie assistée par agents (`21C`)

Pour protéger le dépôt `ai-architect-framework` lui-même lors des phases d'implémentation avec des agents de développement (Devin, Claude Code, Copilot) :
1. **Branche `main` protégée :** fusion directe interdite, revue humaine indépendante obligatoire ; **un agent ne valide ni ne fusionne jamais sa propre pull request**.
2. **Revue renforcée des fichiers sensibles :** toute modification de `AGENTS.md`, `.github/workflows/`, `adapters/*/settings*`, `framework/schemas/` ou `src/architect_kernel/rules/` exige une approbation dédiée sécurité/architecture.
3. **Contrôles CI bloquants :** construction reproductible, `ruff`, `mypy --strict`, `pytest` (100 % verts), `skills-ref validate`, détection de secrets (ex. `gitleaks`), audit des dépendances épinglées. Tout contrôle indisponible est rendu explicitement visible.
4. **Licences et conformité tierce :** aucun code tiers copié sans vérification d'en-tête de licence ; suivi particulier de la transition de licence MCP (`MIT → Apache-2.0`) et des notices `CC BY 4.0` d'`agentskills.io`.

---

## 5. Repères réglementaires à instruire en contexte bancaire canadien (`19H`)

Sans constituer un avis juridique ni une attestation de conformité, les mandats réels en milieu bancaire devront instruire explicitement avec les fonctions Risque, Juridique et Conformité :
- **BSIF B-10 (Risque lié aux tiers) :** cartographie des dépendances d'hôtes IA (Anthropic/Claude, GitHub Copilot, AWS Bedrock), sous-traitants et **plan de sortie réversible** (prouvé structurellement par notre mode manuel hors ligne `K20` et le retrait d'adaptateur `AC17`).
- **BSIF B-13 (Risque lié aux technologies et cyberrisque) :** gouvernance des changements, surveillance des accès, journalisation `I10` et scénarios de confinement/reprise (`PB-11`, `L25`/`L26`).
- **BSIF E-23 (Gestion du risque de modélisation, édition 2027 — prise d'effet annoncée au 1er mai 2027) :** inventaire versionné des usages IA, séparation validation indépendante (`REX` / `L03`), traçabilité des versions de modèles/prompts/données (`19G`, `L18`).
- **Protection de la vie privée et règles sectorielles :** finalité licite, minimisation des traces, interdiction d'utiliser des données réelles sans avis daté des responsables Vie privée et Conformité.
