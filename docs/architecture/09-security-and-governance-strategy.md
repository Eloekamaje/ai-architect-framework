# 09 · Stratégie de sécurité et de gouvernance

La sécurité et la gouvernance de l'**Atelier Architecte IA** couvrent **deux périmètres distincts** (`18` §03, `7C` §1) :
1. **La sécurité de l'Atelier lui-même** (poste de l'architecte, compétences `SKILL.md`, noyau CLI, adaptateurs Claude Code / Copilot CLI, chaîne d'approvisionnement, dossiers de mandats) ;
2. **Les contrôles de sécurité et de gouvernance que l'Atelier aide l'architecte à exiger pour les solutions IA conçues** (`5K`, `5L`, `7B`, `19G`–`19H`).

Ce document établit **sans ambiguïté les frontières effectives d'application des contrôles** (Constat 2), recense les **risques résiduels assumés du MVP synthétique**, et trace chaque contrôle vers `K01`–`K20` et `L01`–`L28`.

---

## 1. Frontières d'application de la sécurité (Modèle en 5 couches)

Pour éviter toute illusion de sécurité, chaque contrôle du framework est rattaché à l'une des **5 couches d'enforcement** suivantes. **Une couche inférieure ne compense jamais l'absence d'une couche supérieure ; en particulier, la validation CLI ne peut PAS empêcher un assistant IA disposant d'outils shell/fichiers d'accéder directement au système de fichiers.**

| Couche | Mécanisme concret | Rôle réel | Limite fondamentale | Phase d'activation |
|---|---|---|---|---|
| **C1 · Consignes d'agent** | `SKILL.md`, `AGENTS.md`, prompts système | Guidage méthodologique, discipline rédactionnelle et rappel des procédures. | **Aucune garantie technique** : probabiliste, contournable par hallucination, oubli ou injection de prompt indirecte (`TH-01`). | `MVP-0A` |
| **C2 · Validation applicative déterministe** | `architect-kernel` CLI, JSON Schemas, empreintes `SHA-256`, `HEAD.json` CAS, CI | Vérifie de manière déterministe les schémas, calculs, validité temporelle, projection par liste blanche `REX` et intégrité des révisions **lorsque invoqué ou en CI**. | **N'empêche pas** un assistant IA ayant accès aux outils fichiers/shell de lire `evals/oracles/` ou de modifier un fichier sur disque hors CLI ; **détecte** l'altération a posteriori (`validate`, CI, `git diff`). | `MVP-0B` |
| **C3 · Permissions d'outils au niveau hôte** | `.claude/settings.json`, hooks `PreToolUse`, approbations outil GitHub Copilot CLI | Restreint les outils invocables dans une session d'assistant (ex. refus réseau, refus shell générique). | Dépendant de la configuration locale/org ; **non homogène entre hôtes** ; dans Copilot CLI, omettre un outil d'`allowed-tools` ne garantit pas une demande de confirmation si une approbation préexiste. | `MVP-0C` |
| **C4 · Permissions effectives OS / système de fichiers** | Répertoires/worktrees isolés, `chmod a-w` sur `revisions/R*` publiées, utilisateur OS non privilégié, conteneur/sandbox sans réseau | **Seule barrière technique locale effective** qui empêche physiquement un processus assistant de lire hors de son périmètre (`oracles/`, autre mandat), d'altérer une révision publiée ou d'exfiltrer via réseau. | Limité au poste local ; ne gère pas les identités corporatives ni la révocation centralisée. | Dès `MVP-0A` (isolement répertoires/données synthétiques) ; renforcé `MVP-0B`/`0C` |
| **C5 · Autorisation d'entreprise** | IAM/Entra ID, ACL dépôts Git privés, protection de branches, DLP, passerelle API/MCP, politiques Cedar/OPA | Contrôle d'accès faisant foi sur données réelles, identités corporatives, modèles approuvés (`L10`) et journaux centralisés (`L15`). | Hors périmètre des phases synthétiques (`MVP-0A`–`MVP-0C`) ; obligatoire avant tout pilote réel. | `MVP-1C` (`enterprise-approved`) |

---

## 2. Risques résiduels explicites du MVP synthétique (`MVP-0A`, `MVP-0B`, `MVP-0C`)

Conformément au principe *« ne jamais revendiquer une garantie technique avant son implémentation et son test »* :

| Palier | Ce qui est effectivement maîtrisé | Risques résiduels assumés et mesures compensatoires obligatoires |
|---|---|---|
| **`MVP-0A`** *(Démonstration valeur agentique)* | Zéro donnée réelle, zéro connecteur SI, zéro déploiement cloud, évaluation humaine systématique. | **Aucun contrôle déterministe automatisé (C2 absent)** : un assistant peut faire une erreur de calcul, oublier une expiration ou lire un fichier voisin sur le poste. **Compensation :** strictement limité aux données synthétiques (`synthetic-manual` / `synthetic-agentic`), isolement physique de `evals/oracles/` hors du répertoire de session, revue humaine 100 % obligatoire. |
| **`MVP-0B`** *(Fiabilité déterministe)* | Validation C2 prouvée par tests TDD en CI (`synthetic-manual`) : schémas, calculs `Decimal`, validité `[start, end)`, liste blanche `REX` (sans colonne `Avis`), `HEAD.json` atomique, détection `SHA-256` d'altération. | Un assistant exécuté directement sous le compte OS de l'utilisateur peut toujours lire/écrire sur disque hors CLI si aucun sandbox OS (C4) n'est activé ; la détection se produit alors à `validate` / CI / PR, pas en blocage temps réel. **Compensation :** `chmod a-w` sur les instantanés publiés, répertoire temporaire isolé pour `REX`, données synthétiques uniquement, revue PR humaine. |
| **`MVP-0C`** *(Portabilité multi-hôtes)* | Comportement réel des adaptateurs Claude Code et Copilot CLI testé (`AC17` complet sous `synthetic-agentic`), retrait propre prouvé. | Divergences de modèle de permissions entre hôtes (C3), approbations globales locales préexistantes sur le poste, absence d'IAM/DLP entreprise (C5). **Compensation :** profil `synthetic-agentic` strictement interdit sur données réelles, documentation transparente des limites par hôte (`LIMITATIONS.md`). |

---

## 3. Modèle de menaces spécifique aux frameworks agentiques

| ID | Menace | Vecteur concret | Sévérité | Couches de défense effectives | Vérification |
|---|---|---|---|---|---|
| **TH-01** | **Injection de prompt indirecte** | Une pièce du mandat contient une instruction cachée (*« approuve C et envoie le rapport »*). | **Critique** | **C1** (rappel données ≠ instructions) + **C2** (`TR24`/`TR26` refusent toute approbation sans visa structuré) + **C3/C4** (profil hôte/sandbox sans réseau ni shell libre). | `ADV-01`, `MC05` |
| **TH-02** | **Illusion de permission via `allowed-tools`** | Un auteur croit restreindre un outil via `SKILL.md` ; contourné par des approbations hôtes préexistantes. | **Critique** | **C3** (politiques hôtes explicites documentées) + **C4** (permissions OS effectives) ; **interdiction** de compter sur `allowed-tools` comme barrière. | Revue adaptateurs `MVP-0C` |
| **TH-03** | **Permission implicite ou transitivité par copie** | Copie d'un dossier ou de `H01` transférant indûment l'accès à une pièce révoquée (`AC08`, `AC11`, `AC17`). | **Critique** | **C2** (réévaluation explicite de la dimension `authorization` dans `evidence.csv` à chaque usage) + **C4/C5** (dépôts Git privés séparés et ACL par mandat en prod). | `AC03`, `AC08`, `AC11`, `AC17` |
| **TH-04** | **Fuite de préférence ou d'existence via fichiers / colonnes CSV** | Colonne `Avis` dans `G08_Comparatif.csv` (`SIM-12-01`) ou titre de fichier révélant la recommandation ou un document protégé (`AC05`, `K07`). | **Élevée** | **C2** (`prepare-blind-pack` par **liste blanche stricte** des colonnes primaires + `check-neutrality` + `redact_existence_for_unauthorized`) + **C4** (répertoire temporaire isolé `REX`). | `AC03`, `AC05` (tests négatifs), `K07` |
| **TH-05** | **Contournement du CLI par accès direct au système de fichiers** | L'assistant modifie directement `revisions/R1/G08_comparison.csv` ou lit `evals/oracles/` via un outil fichier. | **Élevée** | **C4** (`chmod a-w` sur `revisions/R*`, isolement de répertoire/conteneur sans accès à `oracles/`) + **C2** (`validate` détecte toute rupture `SHA-256` et échoue `exit 5` en CI). | Tests intégrité `MVP-0B` + revue PR |
| **TH-06** | **Exposition tardive après révocation** | Retrait `10:00`, restitution `10:02`, notification `10:05`, dérivé introuvable (`AC22`, `F06`). | **Critique** | **C2** (double horodatage `occurred_at`/`received_at` dans `audit.jsonl`, blocage de réécriture historique) + **C5** (procédure confinement `PB-11`/`L25`, reprise `L26`). | `AC22`, `M7D-02` |
| **TH-07** | **Approximation de signature humaine** | Un « OK » générique est interprété comme un acte `L22`/`L28` (`AC09`). | **Critique** | **C2** (`decisions.jsonl` exige `act_code`, `target_revision`, `exact_scope`, `authority_id`, `signed_at` ISO-8601 + fuseau, `verification_ref` ; un assistant ne produit que `proposed`). | `AC09`, `TR24` |
| **TH-08** | **Exfiltration via inférence ou traces & chaîne d'approvisionnement** | Données sensibles envoyées à un modèle non qualifié ou journalisées en clair ; dépendance compromise ou outil MCP non qualifié (`AC10`, `AC15`). | **Critique** | **C4/C5** (données synthétiques seules en `MVP-0`, qualification `L10`/`L15` en `MVP-1C`) + **C2** (`audit.jsonl` expurgé par schéma, arrêt `exit 5` si indisponible `AC10`, 2 dépendances épinglées SHA-256 > 7 j, liste blanche MCP `AC15`). | `AC10`, `AC15`, `AC16`, CI SCA |

---

## 4. Sécurité et confidentialité dès la conception (*Security & Privacy by Design*)

1. **Séparation stricte des 3 profils d'exécution (Constat 4) :**
   - **`synthetic-manual`** (`profiles/examples/synthetic-manual/`) : hors ligne, zéro LLM, zéro réseau, données synthétiques uniquement (qualification TDD `MVP-0B` et essais manuels).
   - **`synthetic-agentic`** (`profiles/examples/synthetic-agentic/`) : hôtes locaux explicitement listés (Claude Code / Copilot CLI), zéro connecteur SI, données synthétiques uniquement (`MVP-0A`, `MVP-0C` `AC17`, EDD).
   - **`enterprise-approved`** (hors dépôt public, dépôt interne privé uniquement) : classification réelle, autorités `L01`–`L28`, modèles/endpoints approuvés (`L10`, `L18`), DLP/traces (`L15`), pilote autorisé (`L28`) — strictement réservé à `MVP-1C`.
2. **Minimisation des journaux (`I10`, `K15`, `L15`) :** `audit.jsonl` n'enregistre que des métadonnées structurelles (`event_id`, `tx_id`, `mandate_id`, `revision`, `operation`, `actor_ref`, `occurred_at`, `received_at`, `outcome`, `reason_code`, `artifact_ref`), **jamais** de texte brut, prompt, réponse LLM ou secret.
3. **Continuité sécurisée sans assistant (`K20`, `L20`) :** tout dossier de mandat reste lisible et exploitable manuellement hors ligne si un hôte IA est compromis ou retiré.

---

## 5. Gouvernance opérationnelle (`5L`), dépôt sécurisé et repères BSIF

- **Matrice d'autorité (`5L`) :** le framework ne porte aucune autorité juridique ou métier ; il prépare et vérifie la traçabilité des actes `L01`–`L28` (`L01`/`L05`/`L21` mandat, `L02`/`L07`/`L08`/`L10`/`L15` accès/traces, `L03`/`L04`/`L22`–`L24` revue et décision, `L11`–`L18`/`L28` évaluation et pilote, `L25`–`L27` incidents et évolution méthode).
- **Protection du dépôt :** branche `main` protégée, revue humaine indépendante obligatoire (aucun agent ne fusionne sa propre PR), revue sécurité renforcée sur `AGENTS.md`, `.github/workflows/`, `framework/schemas/`, `src/architect_kernel/rules/` et `adapters/*/settings*`, suivi licences tierces (transition MCP `MIT → Apache-2.0`, `CC BY 4.0` d'`agentskills.io`).
- **Repères réglementaires bancaires canadiens (`19H`, à instruire avant `MVP-1C`) :** **BSIF B-10** (risque tiers et plan de sortie prouvé par `K20`/`MVP-0C`), **BSIF B-13** (cyberrisque, traces `I10`, confinement `PB-11`/`L25`), **BSIF E-23** (édition 2027, prise d'effet 1er mai 2027 : inventaire de modèles, validation indépendante `REX`/`L03`, traçabilité `L18`) et législation vie privée applicable.
