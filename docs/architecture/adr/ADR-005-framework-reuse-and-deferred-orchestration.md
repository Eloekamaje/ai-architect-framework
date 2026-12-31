# ADR-005 · Réutilisation sélective des frameworks et report des moteurs d'orchestration

- **Statut :** `Proposed`
- **Date :** 31 décembre 2026
- **Traçabilité conception v0.68 :** Opérationnalise `21A`, `22A`–`22E`, `23A`, `23C`, `23E`
- **Autorité requise :** Décideur d'architecture (`L22`)

---

## Contexte

Huit frameworks et spécifications de l'écosystème agentique ont été évalués sur leurs dépôts officiels au 31 décembre 2026 (`04-technology-selection-and-alternatives.md`). La tentation fréquente dans l'ingénierie agentique est d'empiler tôt un orchestrateur de workflows (AI-DLC ou LangGraph), un gestionnaire de modules (BMAD), un SDK d'agents (Strands) et des serveurs MCP avant d'avoir vérifié quel problème réel ils résolvent.

## Décision

Appliquer une stratégie stricte **« Adopt Core Standards · Borrow Patterns · Defer Runtimes Until Proven »** :

1. **Adopter immédiatement (Phase 1) :**
   - **Agent Skills (`agentskills.io`)** comme format de compétence canonique (`Apache-2.0` / `CC BY 4.0`).
   - **JSON Schema (Draft 2020-12)** et **Git** pour les contrats de données et le versionnement.
2. **Emprunter les patrons sans dépendance logicielle (Phase 1) :**
   - **GitHub Spec Kit (`v1.5.1`, MIT)** : discipline *Spécification → Plan → Tâches → Vérification* pour l'ingénierie interne du dépôt (source de vérité unique maintenue dans `16D`/`16F`).
   - **AWS Sample Architecture Review Agent (MIT-0)** : séparation en 3 couches (*règles déterministes → analyse sémantique → enrichissement sourcé*) et principe de refus d'écriture appliqué hors LLM.
   - **AWS AI-DLC (`v2.12.0`, MIT-0)** : séparation données/code, liaison asymétrique étape → rôle et CLI stateless de validation.
   - **BMAD Method (`v7.3.0`, MIT)** : contrat de désinstallation avec aperçu `dry-run` préservant les données utilisateur.
3. **Différer avec déclencheurs objectifs et mesurables :**
   - **Model Context Protocol (`2026-07-28`, transition MIT → Apache-2.0) :** différé en Phase 1 ; réévalué en Phase 2/3 uniquement lorsque **≥ 2 consommateurs distincts** nécessitent le même outil de consultation en lecture seule ou qu'un connecteur SI en lecture seule est formellement qualifié (`AC15`), après audit juridique de la licence du SDK retenu.
   - **AWS AI-DLC Workflows (Option B) :** différé en Phase 3 ; réévalué uniquement si le protocole comparatif `23A`/`23E` mesure un défaut de coordination reproductible sur **≥ 2 répétitions sur 3** en Option A+, résolu sur **3/3** par AI-DLC, sans créer de double source de vérité (`aidlc-state.md` subordonné au dossier de mandat) et avec un seuil de rentabilité horaire positif (`22E`).
   - **BMAD Method (Option C) :** différé en Phase 3+ ; proposé uniquement comme **adaptateur de packaging facultatif** pour des équipes déjà standardisées sur BMAD, sous condition de désinstallation prouvée sans perte du dossier.
   - **Strands Agents (`harness-sdk`, Apache-2.0) :** différé en Phase 3/4 ; déclenché uniquement si un spécialiste *headless* multi-outils hors Claude Code / Copilot CLI requiert une interception programmatique d'appels d'outils.
   - **LangGraph (`1.3.6`, MIT) :** différé en Phase 4 ; déclenché uniquement si des investigations asynchrones durables multi-jours traversant plusieurs sessions serveur sont prouvées nécessaires et que l'idempotence des effets externes est démontrée.

## Alternatives envisagées

| Alternative | Avantages | Inconvénients | Motif de rejet |
|---|---|---|---|
| **Adopter AI-DLC v2.12.0 dès Phase 1** | Moteur de graphe d'étapes et règles prêts à l'emploi. | Conçu pour le SDLC (34 étapes de livraison logicielle), dépendance TypeScript/Node, risque de double état avec le dossier de mandat. | Coût d'intégration non justifié avant mesure d'un défaut en Option A+. |
| **Construire le framework comme module BMAD v7 natif** | Cycle d'installation/mise à jour géré par `npx skills`. | Couplage fort à BMAD et à son agent `bmad`, dépendance Node/`npx`, aucun gain de sécurité sur les contrats `I01`–`I12`. | Limite la portabilité pour les entreprises n'utilisant pas BMAD. |
| **Exposer le noyau via un serveur MCP dès Phase 1** | Interface JSON-RPC standardisée. | Plomberie inutile en mono-poste local, surface d'attaque supplémentaire, licence MCP en transition à auditer. | Un CLI local simple suffit en Phase 1 et reste enveloppable en serveur MCP ultérieurement. |

## Conséquences

### Positives
- Surface de dépendances tierces quasi nulle en Phase 1, réduisant les risques de chaîne d'approvisionnement et d'obsolescence rapide.
- Chaque extension future est soumise à une **preuve empirique de valeur** plutôt qu'à un effet de mode technologique.
- Préserve un seul propriétaire de l'avancement métier : le dossier de mandat + l'architecte humain.

### Négatives et mitigations
- *Absence d'orchestration graphique multi-étapes automatique en Phase 1 :* compensée par les points d'entrée guidés des 4 skills, la fiche de relève `H01` et le validateur CLI.

## Conditions de réexamen et réversibilité

- Chaque framework différé possède un **critère d'activation mesurable** documenté ci-dessus et dans `10-incremental-implementation-roadmap.md`.
- **Réversibilité :** maximale — adopter les standards ouverts en Phase 1 garantit qu'AI-DLC, BMAD ou MCP pourront ultérieurement *envelopper* nos skills et notre noyau CLI sans modifier les dossiers existants.
